# Shape

| Part | Does | Touches the outside |
| --- | --- | --- |
| `src/nbd/` | understands an NBD client and phrases the answers | no |
| `src/serve/` | reads and writes the socket, and passes steps between the store and the chat | yes |
| `src/store/` | packs pages into messages and finds them again | no |
| `src/chat/` | posts, fetches and deletes messages, in [a channel](../features/telegram.md) or [only for show](../decisions/DEC-20261231-fdae13-pretend-telegram.md) | yes |
| `src/account/` | signs in to Telegram and keeps the account in a file | yes |

The guest swaps on a disk that QEMU gives it. QEMU gets that disk from ramgram over a
Unix socket. ramgram runs on the host and [never provides swap to the host
itself](../decisions/DEC-20261231-39192a-swap-in-a-channel.md).

The server and the Telegram benchmark use [telegore 0.2.0](https://github.com/Arzaroth/telegore/releases/tag/v0.2.0).
Both read the same [connection settings](../features/telegram.md#connection-settings).
Direct TCP remains the default. Only secure WebSocket uses the system trust
store and the [TLS provider](../../src/wss/provider.blood).

## One request

1. The task that serves the client reads the request and asks the store.
2. The store answers at once if it can. Otherwise it gives a step.
3. The step goes to the crew. [Posts and fetches have their own queues](../decisions/DEC-20261231-1fa32d-posts-never-block-fetches.md).
4. The crew does it and reports back, which gives the next steps and the answer.

## Sources

- [src/nbd/talk.blood](../../src/nbd/talk.blood), the conversation with a client
- [src/store/store.blood](../../src/store/store.blood), the pages and their messages
- [src/serve/serve.blood](../../src/serve/serve.blood), the socket
- [src/serve/crew.blood](../../src/serve/crew.blood), the tasks that talk to the chat
- [src/chat/chat.blood](../../src/chat/chat.blood), what a chat can do
- [src/chat/pretend.blood](../../src/chat/pretend.blood), the pretend Telegram
- [src/chat/telegram.blood](../../src/chat/telegram.blood), the real one
- [src/account/account.blood](../../src/account/account.blood), the account
- [src/main.blood](../../src/main.blood), the command line
- [package.blood](../../package.blood), what the program may touch
