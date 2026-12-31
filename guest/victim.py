import hashlib
import json
import mmap
import random
import sys
import time

PAGE = 4096
buffer = mmap.mmap(-1, PAGE)
PRIVATE = mmap.MAP_PRIVATE | mmap.MAP_ANONYMOUS


def pattern(number: int) -> bytes:
    return hashlib.shake_128(number.to_bytes(8, "big")).digest(PAGE)


def fill(count: int) -> int:
    global buffer
    buffer = mmap.mmap(-1, count * PAGE, flags=PRIVATE)
    for number in range(count):
        buffer[number * PAGE : (number + 1) * PAGE] = pattern(number)
    return count


def verify(order: str, count: int) -> dict:
    total = len(buffer) // PAGE
    numbers = range(total)[:count] if order == "sequential" else random.sample(range(total), min(total, count))
    bad, waited, worst = 0, 0.0, 0.0
    for number in numbers:
        start = time.perf_counter()
        page = bytes(buffer[number * PAGE : (number + 1) * PAGE])
        took = time.perf_counter() - start
        waited += took
        worst = max(worst, took)
        bad += page != pattern(number)
    return {"pages": len(numbers), "bad": bad, "seconds": waited, "worst": worst}


for line in sys.stdin:
    print(json.dumps(eval(line)), flush=True)
