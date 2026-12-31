# NBD

NBD is the protocol QEMU and the Linux kernel use for a disk that is somewhere else.
`Talk` holds the server's side of one connection and
[does no I/O](../decisions/DEC-20261231-3d9360-nbd-without-io.md).

1. `Talk.new(size)` has a greeting ready in `take()`.
2. `hear(bytes)` takes what arrived, in pieces of any size.
3. `next()` gives the next request, or nothing until more arrives. It answers the
   client's options by itself.
4. `answer(cookie, data)` or `refuse(cookie, why)` replies, in any order.
5. `take()` has the bytes to send. When `is_over()` is true, send them and close.

| Refused with | When |
| --- | --- |
| `EINVAL` | an unknown command or flag, a read of more than 32 MiB, [part of a page](../decisions/DEC-20261231-6ffe4f-whole-pages.md), a read or trim outside the device |
| `ENOSPC` | a write or zeroes outside the device |
| `EIO` | the store failed |

Bytes that are not NBD, an option of more than 64 KiB and a write of more than 32 MiB
end the conversation with `TalkError.Garbled`.

## The server

`ramgram serve <socket> --size <size>` offers one disk to
[one client at a time](../decisions/DEC-20261231-c92da2-one-private-socket.md). Only the user who started it can connect. A
client that misbehaves is dropped and the next one is served. What happens to its requests is
[decided here](../decisions/DEC-20261231-1fa32d-posts-never-block-fetches.md).

## Sources

- [src/nbd/talk.blood](../../src/nbd/talk.blood), the phases and the replies
- [src/nbd/option.blood](../../src/nbd/option.blood), what comes before the first request
- [src/nbd/request.blood](../../src/nbd/request.blood), the requests and their limits
- [src/serve/serve.blood](../../src/serve/serve.blood), the socket and its clients
- [src/nbd/talk_tests.blood](../../src/nbd/talk_tests.blood), with the bytes of real clients
- [bench/talk.blood](../../bench/talk.blood), the conversation that PRs are timed with
- [The protocol](https://github.com/NetworkBlockDevice/nbd/blob/master/doc/proto.md)
