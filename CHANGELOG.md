# Changelog

## Unreleased

- Hold the server's side of an NBD conversation, as `nbdinfo` and QEMU speak it.
- `ramgram serve` offers a disk on a Unix socket. It keeps the disk in its own memory for
  now, so nothing is gained yet.
