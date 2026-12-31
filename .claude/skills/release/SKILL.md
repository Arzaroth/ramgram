---
name: release
description: Cut a ramgram release, from the changelog to the tag.
---

There is nothing to release before phase 2 of the [roadmap](../../../ROADMAP.md), when a
guest can swap.

1. Land the work through PRs. Run `mise run audit` and `mise x -- .repo/test`.
2. On a topic branch, move Unreleased in CHANGELOG.md under the version and date.
   Bump `version` in package.blood and in src/main.blood.
3. End the commit with `Decision: DEC-20261231-7d60ba` and
   `Brain-unchanged: brain/architecture/shape.md | Version bump`.
4. Merge the PR once it is green.
5. Tag the merged commit `vX.Y.Z`, push the tag to GitHub and create the GitHub
   release with that part of the changelog.
