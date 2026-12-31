# DEC-20261231-f2bbea Account file

**Kind** Rule

**Status** active

**Who** The agent chose this.

**When** 2026-12-31

**What** `ramgram login` signs in, makes the channel and keeps the sign-in, the `api_id` and the channel in one file, in the user's data folder. Only the user can read it. What is typed stays off the screen, and the `api_hash`, the code and the password are not kept. A login that fails halfway deletes its channel and signs out again, and none starts in a folder that others can write to. `ramgram logout` deletes the channel, signs out and deletes the file. If the session was over already, it says that the channel is still there. Each command holds a lock next to the file for as long as it runs, and a second one stops. `serve` pretends unless `--telegram` is given.

**Why** Whoever has the sign-in has the account. The channel belongs with it, so that ramgram never empties one it did not make. Two servers on one channel would delete each other's messages. The folders above are not checked: whoever can write to the user's data folder can already plant programs there, and on many systems it is writable by a group that only holds the user.

**Where** `src/account/account.blood`, `src/account/login.blood`, `src/main.blood`

**Tests** `src/main_tests.blood` signs in, serves, and signs out against the pretend server, with a failure at each step, and checks who can read the file. `src/account/account_tests.blood` damages the file.

**Evidence** https://core.telegram.org/api/auth

**Revisit** When a keyring can be used from Blood.
