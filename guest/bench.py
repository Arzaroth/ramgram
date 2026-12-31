import errno
import json
import os
import subprocess
import time
from pathlib import Path

CGROUP = Path("/sys/fs/cgroup/victim")
SWAP = "/dev/vdb"
MIB = 1 << 20


def option(name: str, default: int) -> int:
    for word in Path("/proc/cmdline").read_text().split():
        if word.startswith(f"ramgram.{name}="):
            return int(word.partition("=")[2])
    return default


def vmstat(name: str) -> int:
    for line in Path("/proc/vmstat").read_text().splitlines():
        key, value = line.split()
        if key == name:
            return int(value)
    raise KeyError(name)


def number(name: str) -> int:
    return int((CGROUP / name).read_text())


class Victim:
    def __init__(self):
        CGROUP.mkdir(exist_ok=True)
        self.process = subprocess.Popen(
            ["python3", "/ramgram/victim.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            preexec_fn=lambda: (CGROUP / "cgroup.procs").write_text(str(os.getpid())),
        )

    def ask(self, expression: str):
        faults, start = vmstat("pswpin"), time.perf_counter()
        self.process.stdin.write(expression + "\n")
        self.process.stdin.flush()
        answer = json.loads(self.process.stdout.readline())
        return answer, time.perf_counter() - start, vmstat("pswpin") - faults

    def banish(self) -> float:
        start, idle = time.perf_counter(), 0
        while idle < 5:
            before = number("memory.current")
            try:
                (CGROUP / "memory.reclaim").write_text(f"{max(before, 4096)} swappiness=200")
            except OSError as error:
                if error.errno != errno.EAGAIN:
                    raise
            idle = idle + 1 if number("memory.current") >= before - 64 * 1024 else 0
            time.sleep(0.1)
        device = os.open(SWAP, os.O_RDONLY)
        os.fsync(device)
        os.close(device)
        return time.perf_counter() - start


def say(text: str) -> None:
    print(text, flush=True)


def main() -> None:
    megabytes, samples = max(1, option("mb", 64)), max(1, option("samples", 50))
    results = {}
    victim = Victim()
    victim.ask("2+2")
    _, warm, _ = victim.ask("2+2")
    say(f"python, in RAM:       2+2 = 4 in {warm * 1e6:.0f} us")

    took = victim.banish()
    left, gone = number("memory.current"), number("memory.swap.current")
    say(
        f"python sent away:     {gone / MIB:.1f} MiB in {took:.1f} s, "
        f"{left / MIB:.1f} MiB left in RAM"
    )
    answer, cold, faults = victim.ask("2+2")
    say(f"python, in Telegram:  2+2 = {answer} in {cold:.2f} s ({faults} pages downloaded)")
    if not faults:
        raise SystemExit("nothing was swapped out")
    results |= {"warm": warm, "cold": cold, "cold_pages": faults, "python_away": gone}

    victim.ask(f"fill({megabytes * 256})")
    before = vmstat("pswpout")
    took = victim.banish()
    gone = (vmstat("pswpout") - before) * 4096
    say(
        f"{f'{megabytes} MiB of data:':<21} {gone / MIB:.1f} MiB in {took:.1f} s, "
        f"{gone / MIB / took:.2f} MiB/s"
    )
    results |= {"out_seconds": took, "out_bytes": gone}
    for order, count in (("random", samples), ("sequential", 40 * samples)):
        check, _, faults = victim.ask(f"verify('{order}', {count})")
        speed = check["pages"] * 4096 / MIB / check["seconds"]
        say(
            f"{order + ' read:':<21} {check['pages']} pages in {check['seconds']:.1f} s, "
            f"{speed:.3f} MiB/s, worst page {check['worst'] * 1e3:.0f} ms, {check['bad']} corrupt"
        )
        results[order] = check | {"swapped_in": faults}
        if order == "random":
            victim.banish()
    victim.process.kill()
    victim.process.wait()
    if results["random"]["bad"] or results["sequential"]["bad"]:
        raise SystemExit("some pages came back wrong")
    say("RESULTS " + json.dumps(results))


main()
