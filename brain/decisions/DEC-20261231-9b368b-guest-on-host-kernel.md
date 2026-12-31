# DEC-20261231-9b368b The guest is Alpine with the kernel of the host

**Kind** Rule

**Status** active

**Who** The maintainer agreed to a small Alpine guest during planning. The agent chose the rest.

**When** 2026-12-31

**What** `guest/boot` builds a read-only disk from a pinned Alpine image with Docker and starts it in QEMU with the kernel of the host. The guest swaps on ramgram and runs a benchmark, or a shell. zswap and huge pages are off, and there is no network. It is run by hand and not in CI.

**Why** Only a guest shows what swapping feels like, and it cannot take the host down with it. The host's kernel saves building one. zswap would keep pages in memory and hide the delays.

**Where** `guest/boot`, `guest/Dockerfile`, `guest/init`, `guest/bench.py`, `guest/victim.py`

**Tests** `guest/bench.py` compares every page it reads with what it wrote, and fails if nothing was swapped out.

**Evidence** On 2026-12-31 with Linux 7.3, no page came back wrong. An empty swap space took 24 MiB of the guest's memory for 1 TiB and 196 MiB for 8 TiB. A guest with 320 MB could have 8 TiB, one with 256 MB could not.

**Revisit** When someone needs it on a host whose kernel has no built-in virtio and ext4.
