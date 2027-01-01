<img src="icon.svg" alt="" width="112">

# ramgram

Download more RAM. ramgram gives a virtual machine swap space that lives in a
Telegram channel, so its memory pages leave as messages and come back when they are
needed.

**Status** Early. It works with a pretend Telegram and with a real account, which is as slow as
it sounds. What comes next is in the [roadmap](ROADMAP.md).

## How it works

```
guest kernel -> disk -> QEMU -> NBD socket -> ramgram -> Telegram
```

- The guest sees a plain disk and swaps on it. ramgram runs outside, so a guest that is
  out of memory can still swap.
- Changed pages are packed together into messages of about 2 MB. Pages the guest no
  longer needs are deleted.
- Messages are encrypted with a key that is never stored. Once ramgram stops, they are
  noise.
- It comes with a pretend Telegram that is as slow as the real one, so you can try it
  without an account.

The Telegram side is [telegore](https://github.com/Arzaroth/telegore), a client library
written for this.

## Try it

```sh
mise x -- blood build ramgram.main -o ramgram
./ramgram serve /tmp/disk.sock --size 512M
nbdinfo 'nbd+unix:///?socket=/tmp/disk.sock'
```

With QEMU, KVM and Docker, watch a virtual machine swap on it:

```sh
guest/boot --ram 512 --swap 8T
```

That only pretends to use Telegram. For the real thing, sign in first:

```sh
./ramgram login
guest/boot --telegram
./ramgram logout
```

`login` makes a private channel and keeps your sign-in in `~/.local/share/ramgram/account`. Treat
that file like a password. `logout` deletes the channel and signs out. [More about
it](brain/features/telegram.md).

By default ramgram uses direct TCP and long-lived keys. To use obfuscated TCP and
temporary keys, set these in the shell that runs the commands above.

```sh
export RAMGRAM_TRANSPORT=obfuscated
export RAMGRAM_TEMPORARY_KEYS=1
```

[Telegram connection settings](brain/features/telegram.md#connection-settings) also
cover WebSocket, experimental secure WebSocket and MTProxy. The simulator ignores them.

On a real account, the guest's Python was swapped out completely, came back and answered 2+2 in 1.5
seconds. [All the numbers](brain/features/telegram.md), and [more about the
guest](brain/features/guest.md).

## Should I use it?

No. It is a joke that is meant to work. Your account has sending limits, the channel can
disappear, and a page takes far longer to come back than from the worst disk you own.

## Work on it

[mise](https://mise.jdx.dev) installs Blood and its linker. Clang comes from your system.

```sh
mise install
mise x -- .repo/test
```

Coverage needs kcov from your system and is skipped without it. PRs are timed with `mise x -- blood
run bench.talk.main`. [AGENTS.md](AGENTS.md) has the rules and [the brain](brain/BRAIN.md) explains
the design.

## Licence

[MIT](LICENSE-MIT) or [WTFPL](LICENSE-WTFPL), whichever you prefer.

ramgram is not made or endorsed by Telegram.
