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
your account.

`serve --telegram` first deletes what an earlier run left in the channel, since nobody has the key
to it any more. Only one ramgram at a time can use the account.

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
parts of them and deletes them. Run it by hand and not often, for it uses up what your account may
send. Nothing in the tests or in CI talks to Telegram.

## Sources

- [src/chat/telegram.blood](../../src/chat/telegram.blood), the channel
- [src/account/login.blood](../../src/account/login.blood), signing in and out
- [src/account/account.blood](../../src/account/account.blood), the file
- [src/chat/server_tests.blood](../../src/chat/server_tests.blood), the pretend server of the tests
- [bench/telegram.blood](../../bench/telegram.blood), the measurement
