# The guest

`guest/boot` starts a small Linux in QEMU that swaps on ramgram, and measures it. It needs KVM,
Docker, `mke2fs` and a [kernel like the host's](../decisions/DEC-20261231-9b368b-guest-on-host-kernel.md).

```sh
guest/boot                                  # the benchmark, with 256 MB of RAM and 4 GB of swap
guest/boot --ram 512 --swap 8T              # the same with far too much swap
guest/boot --telegram                       # on a real account, see the page about Telegram
guest/boot --shell                          # look around, leave with `exit`
guest/boot ramgram.swaponly                 # only how much RAM the swap space takes
guest/boot ramgram.mb=64 ramgram.samples=50 # more pages
```

The benchmark puts Python in a group of its own, pushes all of it out of memory, and asks it for
2+2. Then it does the same with random data and checks each page it reads. The times are for those
pages only. Python also has to fetch its own code back, which makes a run take longer than they add up to.

## How much RAM do you need to have more RAM?

The kernel keeps a table for the swap space, and that table cannot be swapped out. A small first
swap space therefore does not make room for a huge second one. With Linux 7.3, an empty space takes:

| Swap | RAM |
| --- | --- |
| 256 GiB | 8 MiB |
| 1 TiB | 24 MiB |
| 8 TiB | 196 MiB |

A guest with 320 MB can have 8 TiB, one with 256 MB cannot. The table grows as pages leave, which was
not measured, and so do ramgram's own [index and lists](pages.md) on the host.

## Sources

- [guest/boot](../../guest/boot), the disk, the server and QEMU
- [guest/init](../../guest/init), what the guest does when it starts
- [guest/bench.py](../../guest/bench.py), the measurements
- [guest/victim.py](../../guest/victim.py), the program that is swapped out
