# DEC-20261231-3d9360 The NBD conversation does no I/O

**Kind** Rule

**Status** active

**Who** The agent carried over the rule that telegore has for its protocol.

**When** 2026-12-31

**What** `Talk` takes the bytes that arrived and gives back requests, and bytes to send. It refuses by itself what makes no sense or lies outside the device, so a `Request` can be served without checks. A client that breaks the protocol is dropped, and sizes are checked before memory is taken: 64 KiB for an option and 32 MiB for a write. It offers simple replies, flush, writes that wait, trim and write zeroes, and takes any export name.

**Why** Tests can cut the bytes anywhere without a socket. The protocol tells clients to stay at 32 MiB unless a server offers more.

**Where** `src/nbd/talk.blood#Talk`, `src/nbd/option.blood`, `src/nbd/request.blood`

**Tests** `src/nbd/talk_tests.blood` replays what nbdinfo and qemu-io sent, in pieces of several sizes.

**Evidence** On 2026-12-31 nbdinfo, qemu-io and libnbd worked with a throwaway server around `Talk`, and 1 MiB came back the same.

**Revisit** When a client needs structured replies or several connections.
