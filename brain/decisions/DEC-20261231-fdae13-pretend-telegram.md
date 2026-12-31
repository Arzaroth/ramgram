# DEC-20261231-fdae13 The pretend Telegram is slow on purpose

**Kind** Rule

**Status** active

**Who** The agent chose this. The maintainer agreed to a pretend Telegram during planning.

**When** 2026-12-31

**What** What keeps the messages is a service with three calls: post, fetch and delete. Unless someone asks for [the real one](DEC-20261231-d5ceb3-real-telegram-chat.md), it is a pretend Telegram that keeps them in the memory of ramgram. An answer takes 48 ms, everything shares a line of 23 MB/s, and after 40 posts in a row only one a second is let through. Tests about something else turn all that off. The program says that it is pretending.

**Why** Without the delays, a benchmark would measure the memory of the host. Trying things out must not cost anyone their account.

**Where** `src/chat/chat.blood`, `src/chat/pretend.blood`

**Tests** `src/chat/pretend_tests.blood` checks each delay and the limit with a clock of its own.

**Evidence** Measured with `bench/telegram.blood` on one real account on 2026-12-31. 40 packs went up in 3.6 seconds without a wait, and a window came back in about 50 ms. What happens after 40 posts was not tried, so the pace is still a guess.

**Revisit** When an account runs into the sending limit, or gets very different speeds.
