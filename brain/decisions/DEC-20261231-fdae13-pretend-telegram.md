# DEC-20261231-fdae13 The pretend Telegram is slow on purpose

**Kind** Rule

**Status** active

**Who** The agent chose this. The maintainer agreed to a pretend Telegram during planning.

**When** 2026-12-31

**What** What keeps the messages is a service with three calls: post, fetch and delete. Unless someone asks for [the real one](DEC-20261231-d5ceb3-real-telegram-chat.md), it is a pretend Telegram that keeps them in the memory of ramgram. An answer takes 52 ms, everything shares a line of 5 MB/s, and after 20 posts in a row only one a second is let through. Tests about something else turn all that off. The program says that it is pretending.

**Why** Without the delays, a benchmark would measure the memory of the host. Trying things out must not cost anyone their account.

**Where** `src/chat/chat.blood`, `src/chat/pretend.blood`

**Tests** `src/chat/pretend_tests.blood` checks each delay and the limit with a clock of its own.

**Evidence** 22 ms of the 52 were measured as the round trip to a Telegram data centre, the rest is a guess at the work done there. The speed and the sending limit are guesses.

**Revisit** When the real Telegram was tried and the guesses can be replaced.
