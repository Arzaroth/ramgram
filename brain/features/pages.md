# Pages in messages

The store turns a disk into messages. It
[does no I/O](../decisions/DEC-20261231-60864d-packs-and-old-pages.md): it takes requests, gives
steps, and is told how they went.

1. `Store.new(size, key)` starts empty. The key is random and never saved.
2. `ask(request)` takes a request from the [NBD conversation](nbd.md).
3. `next()` gives the next step, or nothing until something happens.
4. `sent`, `unsent`, `fetched`, `unfetched` and `deleted` report on a step.
5. Look at `is_full()` before every request, and take no more while it is true.
6. When the client is gone, call `leave()`. While `owes()` is true, answers are still to come.

| Step | What to do |
| --- | --- |
| `Answer`, `Refuse` | tell the client |
| `Send` | post the bytes as a message |
| `Fetch` | get a part of a message |
| `Delete` | delete up to 100 messages |

Requests for the same page that are not answered yet can be carried out in any order, as NBD
allows.

## Packs

A pack is 510 pages, in the order they were written. Encrypted, that is just under 2 MiB, and it
becomes one message. A page that is written again goes into the current pack, and its old slot
is dead. A page of zeroes, or one the guest trims, takes no slot at all.

Pages are [encrypted one by one](../decisions/DEC-20261231-4406bf-sealed-pages.md), so a read does not need the whole message. It fetches
[32 neighbours at a time](../decisions/DEC-20261231-83f4e1-windows-of-pages.md) and keeps the last 64 of these windows.

The index takes 8 bytes for each page of a 16 MiB part of the disk, once something in that part
is written. Each message takes another 4 KiB of memory for the list of its pages.

## Sources

- [src/store/store.blood](../../src/store/store.blood), the requests, the steps and the limits
- [src/store/pack.blood](../../src/store/pack.blood), the slots and their encryption
- [src/store/index.blood](../../src/store/index.blood), which page is where
- [src/store/store_tests.blood](../../src/store/store_tests.blood), with a pretend channel
