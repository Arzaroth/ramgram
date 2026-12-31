# DEC-20261231-d5ceb3 Real telegram chat

**Kind** Rule

**Status** active

**Who** The agent chose this. The maintainer asked for the real Telegram and agreed to try it on their account.

**When** 2026-12-31

**What** `Chat.Telegram` keeps each pack as a document in a private channel. Every task that is busy has its own connection, all with the same sign-in, and idle ones are used again. A fetch asks for the exact bytes, rounded to 1 KiB and split at each 1 MiB. Telegram's waits of up to 20 seconds are waited out on the connection, longer ones go back to the crew. Trouble on the way is tried again without end, and only a refusal is an error for the guest. The channel is emptied at the start. What Telegram refuses is said on the terminal, without the content of any message.

**Why** A client of telegore serves one caller at a time, so one connection would put fetches behind uploads. Blocks of the usual sizes would fetch up to four times what a window needs. A guest gets over a slow page but not over a lost one. After an upload, a short wait costs less than sending two megabytes again.

**Where** `src/chat/telegram.blood`, `src/chat/server_tests.blood`, `bench/telegram.blood`, `package.lock`, `bench/package.blood`, `guest/boot`, `.repo/coverage`, `src/serve/serve_tests.blood`

**Tests** `src/chat/telegram_tests.blood` talks to a server on this machine that speaks MTProto and holds calls to Telegram's rules for ranges. It covers expired file references, waits, trouble and refusals.

**Evidence** https://core.telegram.org/api/files describes exact ranges and file references. https://core.telegram.org/api/errors describes the waits.

**Revisit** When the measurements say that another number of connections or another patience is faster.
