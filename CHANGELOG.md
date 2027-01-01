# Changelog

## Unreleased

## 0.2.0 - 2027-01-01

- Choose TCP, obfuscated TCP, WebSocket, secure WebSocket or MTProxy with
  `RAMGRAM_TRANSPORT`. MTProxy reads its secret from a file. Secure WebSocket
  uses Blood's experimental, unaudited TLS provider.
- Set `RAMGRAM_TEMPORARY_KEYS=1` to bind temporary keys for Telegram API calls.
  The saved account identity still needs protection.
- Update the server and benchmark to telegore 0.2.0. Both default to direct TCP
  and long-lived keys. The simulator ignores the new settings.

## 0.1.0 - 2026-12-31

A joke that works. Use a disposable virtual machine and keep important data out of
it. Never use ramgram for host swap. The encryption key disappears when the server
stops. Telegram accepted 40 consecutive posts in one trial. Its sending limit is
still unknown.

- Hold the server's side of an NBD conversation, as `nbdinfo` and QEMU speak it.
- `ramgram serve` offers a disk on a Unix socket. Its pages are packed into encrypted messages
  of 2 MiB, and messages that hold mostly old pages are cleaned up.
- Without an account, the messages go to a pretend Telegram with delays based on that trial and
  a simulated sending limit. It keeps them in the memory of ramgram, so nothing is gained.
- Pages are fetched 32 at a time with their neighbours, and the last ones stay in memory.
- `guest/boot` starts a small virtual machine that swaps on ramgram and measures it.
- Requests have to be whole pages. QEMU takes care of smaller ones by itself.
- `ramgram serve --telegram` keeps the pages in a private channel through telegore 0.1.0.
  `ramgram login` signs in and makes the channel. `ramgram logout` deletes it and signs out.
