# DEC-20261231-6ffe4f Requests are whole pages

**Kind** Rule

**Status** active

**Who** The agent chose this before writing the store.

**When** 2026-12-31

**What** The server says that its smallest block is 4096 bytes and refuses requests that start or end inside a page. A client that wants to go on without asking for the block size is told to ask.

**Why** The store keeps pages in messages. To change part of a page, it would have to fetch the page first and hold back every request for it until then. A kernel swaps whole pages anyway, and QEMU reads and writes around smaller requests by itself once it knows the block size.

**Where** `src/nbd/talk.blood#BLOCK`, `src/nbd/request.blood#Talk.request`, `src/nbd/option.blood`

**Tests** `src/nbd/talk_tests.blood` refuses pieces of a page, and holds what qemu-io sent once it knew the block size. `src/serve/serve_tests.blood` uses whole pages as well.

**Evidence** With this server, qemu-io 11.1 wrote and read back 16 bytes at offset 512 on 2026-12-31, using requests for the whole page.

**Revisit** When a client that matters ignores the block size.
