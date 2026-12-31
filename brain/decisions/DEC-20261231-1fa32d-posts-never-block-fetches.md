# DEC-20261231-1fa32d Posts never keep fetches waiting

**Kind** Rule

**Status** active

**Who** The agent chose this while connecting the store.

**When** 2026-12-31

**What** Four tasks post messages and eight others fetch and delete. They get steps through two queues and report through a third, and only the task that serves the client touches the store. A task waits as long as the chat asks for and tries again. A client that leaves takes its unanswered requests with it. One that says goodbye as NBD asks for gets its answers first.

**Why** A post can wait for seconds because of the sending limits. A guest that waits for a page stands still, so its fetch must not queue behind that. One owner of the store means no locks around it. The next client can use the same numbers for its requests, so old answers would look like its own, and an old write could undo a new one.

**Where** `src/serve/crew.blood`, `src/serve/serve.blood#visit`, `src/store/store.blood#Store.leave`

**Tests** `src/serve/crew_tests.blood` has a chat that is busy, then broken, then fine. `src/serve/serve_tests.blood` and `src/store/store_tests.blood` check what the next client gets.

**Evidence** On 2026-12-31, nbdcopy sent 40 MB and got the same back, and qemu-io read a page in 52 ms, with the usual delays. A review found the late write of a client that was gone.

**Revisit** When the real Telegram shows how many calls at a time are useful.
