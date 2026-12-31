# Shape

| Part | Does | Touches the outside |
| --- | --- | --- |
| `src/nbd/` | understands an NBD client and phrases the answers | no |
| `src/serve/` | reads and writes the socket, and keeps the disk in memory until the store is connected | yes |
| `src/store/` | packs pages into messages and finds them again | no |
| the backend (planned) | sends, fetches and deletes messages, for real or pretending | yes |

The guest swaps on a disk that QEMU gives it. QEMU gets that disk from ramgram over a
Unix socket. ramgram runs on the host and [never provides swap to the host
itself](../decisions/DEC-20261231-39192a-swap-in-a-channel.md).

The Telegram part comes from [telegore](https://github.com/Arzaroth/telegore).

## Sources

- [src/nbd/talk.blood](../../src/nbd/talk.blood), the conversation with a client
- [src/store/store.blood](../../src/store/store.blood), the pages and their messages
- [src/serve/serve.blood](../../src/serve/serve.blood), the socket
- [src/main.blood](../../src/main.blood), the command line
- [package.blood](../../package.blood), what the program may touch
