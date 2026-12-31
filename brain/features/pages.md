# Pages in messages (Planned)

Phase 1 of the [roadmap](../../ROADMAP.md). The reasons are in
[the design](../decisions/DEC-20261231-39192a-swap-in-a-channel.md).

- A message cannot change in place. Changed pages are collected and leave together in a
  new message of about 2 MB.
- An index in memory says which message holds the current copy of a page, and where.
- A message whose pages are mostly old is fetched, and what still counts is packed again.
- A message with no current page is deleted.
- A page the guest never wrote is zeroes and costs nothing.

## Sources

- [src/nbd/request.blood](../../src/nbd/request.blood), the requests the store will serve
