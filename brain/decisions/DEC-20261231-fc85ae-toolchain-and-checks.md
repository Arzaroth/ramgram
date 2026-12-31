# DEC-20261231-fc85ae Toolchain and checks

**Kind** Rule

**Status** active

**Who** The maintainer set the 98% line coverage floor, the shared baseline and the licence for every project. The agent took the tool versions and checks from telegore.

**When** 2026-12-31

**What** Pin Blood and, on Linux, LLD in mise. Clang comes from the system and is told where the pinned LLD is. `blood check` has to pass, while `blood lint` only advises. Hold line coverage at 98%. The shared scripts use the Python of the machine. Tell OCR to read `.blood` files, which it skips otherwise. The skills in `.agents/skills` are links to the real ones. A PR that touches the measured code is timed against its base, and both run the benchmark of the PR.

**Why** The same versions locally and in CI make a failure reproducible. Clang looks beside itself before the `PATH`, so on Ubuntu a pin alone loses to the system LLD and nothing says so. A function that no test reaches is missing from the report of kcov, so the coverage script counts its lines as missed. The two lines of `main` cannot be called by a test. telegore has no symbolic links because Blood refuses to fetch a dependency with one, but nobody depends on ramgram. The base may have another benchmark or none, which would leave nothing to compare. Both sides run the PR’s NBD benchmark alone, since the others may need code that the base lacks. Each revision keeps its own manifests and lock file together. Blood rejects a tag in the lock file when the manifest pins a commit. Only a revision without a benchmark package borrows the PR’s package setup.

**Where** `.mise.toml`, `workspace.blood`, `.gitignore`, `LICENSE`, `LICENSE-MIT`, `LICENSE-WTFPL`, `.agents/skills/**`, `.claude/skills/brain/SKILL.md`, `.github/workflows/*`, `mise-tasks/*`, `.repo/*`, `.opencodereview/rule.json`, `bench/*.blood`

**Tests** `.repo/linker` fails when a program is not linked with the pinned LLD. `.repo/test` runs the tests and `.repo/coverage` holds the floor. `.repo/scenario.py` builds the compared workload.

**Evidence** The checks of telegore, where each of these was needed.

**Revisit** When a tool version or a check gets in the way.
