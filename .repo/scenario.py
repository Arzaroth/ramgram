import hashlib
import os
import platform
import re
import shutil
import subprocess
import tarfile
import tempfile
import tomllib
import urllib.request
from functools import cache
from pathlib import Path

PATHS = ("src/nbd/", "bench/", "package.blood", ".mise.toml")
NODE = False
WORKLOAD = "An NBD conversation of 200,000 reads and 2,000 writes of 64 KiB, including process startup"
SCENE = None


@cache
def download(version):
    machine = {"x86_64": "x86_64", "aarch64": "arm64"}[platform.machine()]
    name = f"blood-{version}-linux-{machine}.tar.gz"
    url = f"https://github.com/anomalyco/blood/releases/download/v{version}"
    with urllib.request.urlopen(f"{url}/SHA256SUMS.txt", timeout=60) as answer:
        sums = answer.read().decode().splitlines()
    tools = Path(os.environ["RUNNER_TEMP"], f"blood-{version}")
    with tempfile.TemporaryFile() as archive:
        with urllib.request.urlopen(f"{url}/{name}", timeout=60) as answer:
            shutil.copyfileobj(answer, archive)
        archive.seek(0)
        digest = hashlib.file_digest(archive, "sha256").hexdigest()
        if f"{digest}  {name}" not in sums:
            raise ValueError(f"Checksum mismatch for {name}")
        archive.seek(0)
        with tarfile.open(fileobj=archive, mode="r|gz") as tar:
            tar.extractall(tools, filter="data")
    (program,) = tools.glob("**/blood")
    return program


def install(root=Path(".")):
    version = tomllib.loads((root / ".mise.toml").read_text())["tools"]["github:anomalyco/blood"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError(f"Expected a numeric Blood pin in {root}/.mise.toml")
    if os.getenv("GITHUB_ACTIONS") == "true":
        return download(version)
    tool = f"github:anomalyco/blood@{version}"
    subprocess.run(["mise", "install", tool], check=True)
    return subprocess.check_output(["mise", "which", "blood", "--tool", tool], text=True).strip()


def prepare(root):
    """Both sides run the measured bench of the head, since the base may have another one or none.
    The other benches stay behind, for they may need code that the base does not have."""
    bench = root / "bench"
    manifest = bench / "package.blood"
    if not manifest.exists():
        bench.mkdir(exist_ok=True)
        for file in ("bench/package.blood", "workspace.blood", "package.lock"):
            shutil.copy(file, root / file)
    for source in bench.rglob("*.blood"):
        if source != manifest:
            source.unlink()
    shutil.copy("bench/talk.blood", bench)
    blood = install(root)
    subprocess.run([blood, "build", "bench.talk.main", "-o", "target/bench"], cwd=root, check=True)
    return [f"{root}/target/bench"]
