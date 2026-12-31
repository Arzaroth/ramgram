# DEC-20261231-7d60ba Release bump files

**Kind** Rule

**Status** active

**Who** The agent applied the shared release convention.

**When** 2026-12-31

**What** A version bump edits the version in `package.blood` and in `Command`. The release commit cites this record.

**Why** A bump changes no rule, yet the branch check asks for a reason for each file.

**Where** `package.blood`, `src/main.blood#Command`, `.claude/skills/release/SKILL.md`

**Tests** `.repo/decisions.py` rejects a release commit whose files no record explains.

**Evidence** The release section of the shared decision guide.

**Revisit** When another file carries the version.
