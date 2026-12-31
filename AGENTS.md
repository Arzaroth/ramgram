# ramgram

Swap space for a virtual machine, kept in a Telegram channel, in Blood. Start at
[the brain](brain/BRAIN.md). Use `mise run why -- <path-or-symbol>` before
changing a rule and record new ones in the
[decision register](brain/decisions/README.md) with `mise run decision new <slug>`.

## Rules

- The NBD conversation neither sends nor waits. It takes bytes and returns
  requests and bytes, and everything a client sends is hostile until checked.
- Never swap on the host. ramgram serves a virtual machine.
- Tests and benchmarks use a pretend Telegram on this machine. The real one is
  tried by hand, with the agreement of whoever owns the account, and never in CI.
- One account. Never add several to get around Telegram's limits.
- An `Identity`, an `api_hash`, a login code and the key of a running server stay
  out of logs, fixtures, docs and commits.

## Work

- Tests need Blood and LLD from mise, and Clang from the system. kcov, also from
  the system, measures coverage and is skipped where it is missing, except in CI.
- `mise run check` while editing, `mise x -- .repo/test` for the tests and the
  98% line coverage floor, `mise x -- .repo/coverage --summary` for the numbers,
  `BASE_REF=origin/master mise run gate` on committed work,
  `mise run audit` for the full history.
- GitHub `Arzaroth/ramgram` is the source of truth. Forgejo pulls a read-only
  copy. Use the shared babysit-pr skill for each topic branch and merge its
  verified PR through GitHub with a merge commit, which keeps the layers. Never
  push directly to master. Keep branches
  within the [reviewer limits](.repo/reviewers.json).
- No hosted reviewer covers this repository, so silence on a PR is no review. Run
  one local OCR review and at most one delta per PR. Keep fixing verified defects
  after that, especially High and Critical ones.
- Layer commits with the branch name in brackets and no attribution trailers.
- Update the brain pages in [impact.json](brain/impact.json) and
  [Unreleased](CHANGELOG.md) with the behaviour they describe.
- Releases follow the [release skill](.claude/skills/release/SKILL.md).
