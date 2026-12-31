# DEC-20261231-60864d Writes are answered from memory, and old pages are cleaned up late

**Kind** Rule

**Status** active

**Who** The agent chose the limits while writing the store.

**When** 2026-12-31

**What** The store does no I/O. It gives steps to carry out and is told how they went. A write is answered as soon as its pages are in a pack in memory, and a flush at once. At most 16 packs are in memory and 4 are being sent, and writes wait after that. The client waits too once 64 MiB of its writes and unanswered reads are held. A message is deleted when none of its pages is current. The one with the fewest current pages is fetched and packed again only when more than half of the slots in the channel are old, not counting 16 messages. That message has to be mostly old itself, nothing may be waiting to be sent, and what no longer fits in memory when it arrives stays where it is.

**Why** The disk is gone with the program anyway, because the key is, so waiting for a message would protect nothing. Sending is what Telegram limits most, and storage is what it does not limit, so packing again has to be rare. Taking the emptiest message, and only if most of it is old, frees at least half of one each time, so it comes to an end.

**Where** `src/store/store.blood`, `src/store/index.blood`

**Tests** `src/store/store_tests.blood` compares 12,000 random operations with a plain disk while steps end in random order and some fail. It also checks each limit.

**Evidence** A review found that packing again could go on forever when messages cannot be read, and that slow reads could fill the memory. Three mistakes put in on purpose were each caught by the random test on 2026-12-31: bringing back old pages, deleting a message that is being read, and joining pages that are not next to each other.

**Revisit** When the benchmark with a guest shows that a limit is wrong.
