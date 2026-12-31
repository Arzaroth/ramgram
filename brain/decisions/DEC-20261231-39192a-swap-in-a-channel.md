# DEC-20261231-39192a Swap in a Telegram channel, for a virtual machine

**Kind** ADR

**Status** active

**Who** The maintainer wanted swap on Telegram, a Telegram library in a repository of its own, and Blood. The agent proposed the rest during planning, and the maintainer did not object.

**When** 2026-12-31

**What** ramgram serves a disk over NBD to a QEMU guest, which swaps on it. Changed 4 KiB pages are packed together into messages of about 2 MB, with an index in memory, and messages that hold mostly old pages are packed again. Everything is encrypted with AES under a key that is never stored. One user account keeps the messages in a private channel used for nothing else, which is emptied at the start. A pretend Telegram with realistic delays is the default, and the real one has to be asked for.

**Why** A host that swaps to its own network client can stop dead, since the client may need the memory it is freeing. A guest cannot do that to its host. Messages cannot change in place, so a fixed block would be sent whole again for each page in it.

**Alternatives** Swap on the host is what the joke asks for and what the deadlock forbids. FUSE and S3 were considered for files, but swap needs neither. Several accounts would get around the sending limits, which Telegram bans.

**Consequences** The key dies with the server, so nothing in the channel can be read afterwards. The index takes memory for each page that is swapped out. Speed is bound to the limits of one account.

**Where** `package.blood`, `src/nbd/*.blood`

**Tests** `src/nbd/talk_tests.blood` covers the disk, `src/store/store_tests.blood` the packs and `src/chat/telegram_tests.blood` the channel.

**Evidence** A Python prototype with blocks of a fixed size ran Python in a guest that had to swap.

**Revisit** When the benchmark says that packing costs more than it saves.
