# Roadmap

The agreed backlog in delivery order, with the decisions taken on each item. Words
follow the [glossary](brain/glossary.md), and the reasons are in the
[decision register](brain/decisions/README.md).

## 0 - A disk over NBD

- [x] The conversation with a client: options, reads, writes, flush, trim, zeroes.
      _Decided: [it does no I/O](brain/decisions/DEC-20261231-3d9360-nbd-without-io.md)._
- [x] A server on a Unix socket, checked with `nbdinfo` and `qemu-io`.
      _Decided: [one client, on a private socket](brain/decisions/DEC-20261231-c92da2-one-private-socket.md)._

## 1 - Pages in messages

- [x] Pack changed pages into messages of about 2 MB, with an index in memory.
      _Decided: [packed, not in fixed blocks](brain/decisions/DEC-20261231-39192a-swap-in-a-channel.md)._
- [x] Pack again what is left of messages that hold mostly old pages.
      _Decided: [rarely, since sending is what is limited](brain/decisions/DEC-20261231-60864d-packs-and-old-pages.md)._
- [x] Encrypt with a key that exists only in memory.
      _Decided: [each page on its own](brain/decisions/DEC-20261231-4406bf-sealed-pages.md)._
- [x] A pretend Telegram with the delays and sending limits of the real one.
      _Decided: [slow on purpose](brain/decisions/DEC-20261231-fdae13-pretend-telegram.md)._

## 2 - A guest that swaps

- [x] A small Alpine guest for QEMU, built with Docker.
      _Decided: [with the kernel of the host](brain/decisions/DEC-20261231-9b368b-guest-on-host-kernel.md)._
- [x] A benchmark: fill the guest's memory, swap it out, ask for an answer.
- [x] Measure how much RAM the guest needs to have more RAM. Its kernel keeps a table for
      the swap space, so a first small one may have to make room for a huge one.
      _Found: 196 MiB for 8 TiB, and a first one does not help. See
      [the guest](brain/features/guest.md)._

## 3 - The real Telegram

- [x] Messages in a private channel, through telegore.
      _Decided: [one user account, and a channel used for nothing else](brain/decisions/DEC-20261231-d5ceb3-real-telegram-chat.md)._
- [x] Sign in once and keep the account.
      _Decided: [in a file that only you can read](brain/decisions/DEC-20261231-f2bbea-account-file.md)._
- [x] Empty the channel at the start, and delete messages whose pages are gone.
- [x] Wait out the flood waits, and read a page without fetching its whole message.
- [x] Measure a real account, and make the pretend one behave like it.
      _Found: faster than guessed. See [the numbers](brain/features/telegram.md)._
- [ ] Find out what happens after 40 messages in a row.

## Later

- [ ] Hibernate to Telegram, if the key can be kept somewhere sensible.

## Not planned

- Swapping on the host. The program that frees the memory would need memory.
- Using several accounts to get around Telegram's limits.
