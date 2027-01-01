# The real Telegram

`ramgram serve` pretends unless it is told to use an account. That takes three commands:

```sh
ramgram login                                       # once
ramgram serve /tmp/disk.sock --size 8G --telegram
ramgram logout                                      # deletes the channel and signs out
```

`login` asks for an `api_id` and `api_hash` from <https://my.telegram.org>, your phone number, the
code that Telegram sends you, and your password if you have one. Then it makes a private channel
called ramgram. [One file](../decisions/DEC-20261231-f2bbea-account-file.md) holds the sign-in and
the channel:
`$XDG_DATA_HOME/ramgram/account`, usually `~/.local/share/ramgram/account`. Whoever can read it has
your account, so `login` refuses a folder that others can write to.

If the session was ended elsewhere, `logout` can only delete the file. It tells you to delete the
channel yourself.

`serve --telegram` first deletes what an earlier run left in the channel, since nobody has the key
to it any more. Only one ramgram at a time can use the account.

## Connection settings

Set these variables in the shell that runs `ramgram login`, `ramgram serve --telegram`,
`guest/boot --telegram`, `ramgram logout` or the Telegram benchmark. Every process
reads its own environment. The account file does not store these settings.
The simulator ignores them.

| `RAMGRAM_TRANSPORT` | Connection |
| --- | --- |
| `tcp` (default) | Direct TCP |
| `obfuscated` | Obfuscated TCP |
| `ws` | WebSocket on port 80. The HTTP upgrade is visible. |
| `wss` | Secure WebSocket on port 443. Uses the system trust store and Blood's experimental, unaudited TLS provider. |
| `mtproxy` | Connect through the configured MTProxy for every data centre. |

Set `RAMGRAM_TEMPORARY_KEYS=1` with any transport to bind fresh in-memory keys for
API calls. Leave it unset or use `0` for long-lived keys. The saved identity still
grants account access. A failed binding stops the connection. A request in flight
when a key expires may already have completed. Check the channel before repeating
an account operation. A retried pack may leave a duplicate until the next cleanup.

For MTProxy, replace this example address with the proxy's numeric IP address and
port. Enclose IPv6 addresses in square brackets.

```sh
export RAMGRAM_TRANSPORT=mtproxy
export RAMGRAM_MTPROXY_ADDRESS=192.0.2.1:443
export RAMGRAM_MTPROXY_SECRET_FILE="$HOME/.config/ramgram/proxy-secret"
```

Keep the secret in a private regular file (mode `0600`, at most 64 bytes).
Use 32 hex digits for intermediate framing or prepend `dd` for padded intermediate.
A trailing newline is fine. Fake TLS secrets are unsupported. The proxy can see
your address and traffic patterns. Unset both proxy variables before switching
to another transport. Invalid settings exit with status 2. A failed proxy or WSS
connection never falls back to direct TCP or plain WebSocket.

## In the channel

Each [pack](pages.md) is a file in a message of its own. Up to twelve
[connections](../decisions/DEC-20261231-d5ceb3-real-telegram-chat.md) work at once, four for posts
and eight for the rest. A fetch asks only for the bytes it needs.

| Telegram says | ramgram |
| --- | --- |
| wait up to 20 seconds | waits, then asks again on the same connection |
| wait longer | waits, then starts over |
| it has trouble, or nothing at all | tries again every second, and the guest waits |
| the name of a file has expired | asks for the new one |
| no | tells the guest that the page cannot be read, or posts the pack again |

There is one account and no way around its limits.

## How fast is it?

`mise x -- blood run bench.telegram.main` posts 40 packs of random bytes to the channel, fetches
parts of them and deletes them. One account got this on 2026-12-31:

| What | Result |
| --- | --- |
| 40 posts of 2 MB, 4 at a time | 3.6 s, 23 MB/s |
| one window of 129 KiB | 52 ms |
| 48 windows, 8 at a time | 0.36 s, 17.5 MB/s |
| deleting 40 messages | 0.13 s |
| waits that Telegram asked for | none |

Nobody knows yet what happens after 40 posts in a row. Run it by hand and not often, for it uses up
what your account may send.

`guest/boot --telegram` ran on the same account. The guest had 256 MB of RAM and 4 GB of swap:

| What | Real | Pretend |
| --- | --- | --- |
| Python answers 2+2 after being swapped out | 1.47 s | 1.47 s |
| 64 MiB pushed out | 27.6 MiB/s | 28.1 MiB/s |
| 50 random pages | 4.1 s, worst 209 ms | 2.5 s, worst 54 ms |
| 2000 pages in order | 4.8 s | 3.4 s |
| damaged pages | 0 | 0 |

The real one is less even, so its worst page is slower. Nothing in the tests or in CI talks to Telegram.

## Sources

- [src/chat/connection.blood](../../src/chat/connection.blood), settings and trust roots
- [Connection decision](../decisions/DEC-20270101-12c350-telegram-connection.md), provider and defaults

- [src/chat/telegram.blood](../../src/chat/telegram.blood), the channel
- [src/account/login.blood](../../src/account/login.blood), signing in and out
- [src/account/account.blood](../../src/account/account.blood), the file
- [src/chat/server_tests.blood](../../src/chat/server_tests.blood), the pretend server of the tests
- [bench/telegram.blood](../../bench/telegram.blood), the measurement
