# DEC-20261231-83f4e1 Pages are fetched with their neighbours

**Kind** Rule

**Status** active

**Who** The agent chose this after measuring with a guest.

**When** 2026-12-31

**What** A read of a page fetches the 32 pages around it in the same message. Reads that want a window that is on its way wait for that one. The 64 windows used last stay in memory, 8 MiB in all. A window with a page that fails its check is refused as a whole.

**Why** The answer takes about 50 ms however little is asked for, and 128 KiB add little to that. Pages that left together tend to come back together, but not in order, so the kernel's own read-ahead does not find them.

**Where** `src/store/store.blood#Store.want`, `src/store/store.blood#Store.close_window`, `src/store/pack.blood#WINDOW`

**Tests** `src/store/store_tests.blood` counts the fetches and checks which window goes first. The random test catches a window that outlives its pack.

**Evidence** Measured on 2026-12-31 with the pretend Telegram, in a guest with 256 MB. Python that was swapped out answered in 7.5 s with single fetches, 2.4 s with windows of 32 pages and 1.9 s with 64. 800 pages in order took 6.5, 1.7 and 1.2 s. 20 random pages took 1.3, 1.5 and 1.9 s, so single pages pay a little for it. A larger `vm.page-cluster` in the guest left Python at 7.2 to 7.6 s. The pretend Telegram was slower then than it is now. On a real account the same day, a window took 52 ms and Python answered in 1.47 s.

**Revisit** When fetching a window takes much longer than fetching a page.
