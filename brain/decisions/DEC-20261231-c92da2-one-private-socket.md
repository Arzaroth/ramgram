# DEC-20261231-c92da2 One client on a private socket

**Kind** Rule

**Status** active

**Who** The agent chose this while writing the server.

**When** 2026-12-31

**What** `ramgram serve` listens on a Unix socket that only its user can open, never on the network. It serves one client after the other and goes on when one misbehaves or leaves early. At the start, a socket is replaced only if connecting to it is refused, which means that its server is gone. Anything else at that path is left alone and ends the program. A lock file next to the socket lets one server at a time do this. Replies are sent as soon as 1 MiB of them waits. Sizes are whole pages.

**Why** Whoever reaches the socket reads the memory of the guest. QEMU opens one connection. A killed server cannot clean up, and connecting to a plain file is refused just like a dead socket, so the kind of the file is checked first. Without the lock, two servers that start together can both see the dead socket, and the slower one deletes the new socket of the other. A client can ask for far more than it sends, so replies kept until the end of its requests could fill the memory of the host.

**Where** `src/serve/serve.blood#open`, `src/nbd/talk.blood#Talk.waiting`, `src/serve/memory.blood`, `src/main.blood#Command`, `src/size.blood#Size.parse`, `package.blood`, `bench/package.blood`

**Tests** `src/serve/serve_tests.blood` checks the mode of the socket, bad clients, what is replaced, two servers at the start and a client that asks for a lot. `src/main_tests.blood` checks sizes and the command line.

**Evidence** nbdinfo, qemu-io, qemu-img bench and nbdcopy worked with the program on 2026-12-31, and 64 MiB came back the same.

**Revisit** When a guest gets several connections.
