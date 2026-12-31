# Changelog

## Unreleased

- Hold the server's side of an NBD conversation, as `nbdinfo` and QEMU speak it.
- `ramgram serve` offers a disk on a Unix socket. Its pages are packed into encrypted messages
  of 2 MiB, and messages that hold mostly old pages are cleaned up.
- Without an account, the messages go to a pretend Telegram with the delays and the sending limits of
  the real one. It keeps them in the memory of ramgram, so nothing is gained.
- Pages are fetched 32 at a time with their neighbours, and the last ones stay in memory.
- `guest/boot` starts a small virtual machine that swaps on ramgram and measures it.
- Requests have to be whole pages. QEMU takes care of smaller ones by itself.
- `ramgram serve --telegram` keeps the pages in a private channel of your Telegram account. `ramgram
  login` signs in and makes the channel, and `ramgram logout` deletes it and signs out.
