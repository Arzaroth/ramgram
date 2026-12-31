# DEC-20261231-5fc327 Delivery

**Kind** Rule

**Status** active

**Who** The maintainer requires a PR for every hosted change and limits automated review. The agent applied the shared policy.

**When** 2026-12-31

**What** Deliver every change after the first publication through a topic branch and a ready PR. Allow one local OCR review and one delta per PR, over at most 30 files. Keep fixing verified defects after that. Merge with a merge commit. The private OCR publisher does not cover this repository, so nobody waits for it.

**Why** Direct pushes bypass review. Repeated model reviews cost more than they find, while a confirmed defect still has to be fixed. A squash would lose the layers a reviewer reads.

**Where** `AGENTS.md`, `.repo/reviewers.json`

**Tests** `mise-tasks/gate` applies the file limit to a branch. The delivering agent checks the review history.

**Evidence** The global delivery rules of the maintainer. telegore, set up the same way, got no hosted review on its first nine PRs.

**Revisit** When a hosted reviewer covers this repository.
