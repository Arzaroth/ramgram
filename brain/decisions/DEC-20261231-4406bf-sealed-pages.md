# DEC-20261231-4406bf Each page is sealed on its own

**Kind** Rule

**Status** active

**Who** The agent chose this while writing the store.

**When** 2026-12-31

**What** Every page is encrypted by itself with AES-256-GCM. The nonce is the number of its pack and its slot. Pack numbers are never used again, and the key is new for every store. A page that fails its check is refused as an I/O error.

**Why** Swap has passwords and keys in it. One seal for a whole message would mean fetching 2 MB to check 4 KiB. Using a nonce twice breaks AES-GCM. Counting packs rules that out, and sending a pack again after a failure seals the same bytes the same way.

**Where** `src/store/pack.blood#nonce`, `src/store/pack.blood#Pack.seal`, `src/store/pack.blood#Pack.open`, `src/store/store.blood#Store.new`

**Tests** `src/store/store_tests.blood` checks that equal pages look different, and that a changed or shortened message is refused.

**Evidence** The std documents both the nonce rule and the check before any plain text is given.

**Revisit** If a store ever outlives its key.
