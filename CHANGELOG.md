# Changelog

## Unreleased

- Hold the server's side of an NBD conversation, as `nbdinfo` and QEMU speak it.
- `ramgram serve` offers a disk on a Unix socket. It keeps the disk in its own memory for
  now, so nothing is gained yet.
- A store packs pages into encrypted messages of 2 MiB, finds them again and cleans up what is
  old. `serve` does not use it yet.
- Requests have to be whole pages. QEMU takes care of smaller ones by itself.
