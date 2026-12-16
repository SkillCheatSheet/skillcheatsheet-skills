---
name: skill-auditor
description: Audit and score any SKILL.md folder against the 27 fixed SkillCheatSheet quality and safety checks before installing or publishing. Use when the user asks to "audit this skill", "score my SKILL.md", "is this Claude skill safe", or "fix my skill description so it triggers". Not for writing general application code, reviewing non-skill READMEs, or running untrusted skill scripts.
version: "1.0.0"
license: MIT
---

# Skill Auditor

Audit a `SKILL.md` folder statically against the 100-point [SkillCheatSheet](https://skillcheatsheet.com/) rubric (8 groups, 27 deterministic checks) and flag safety issues before the skill is installed or published.

## Procedure

1. **Inspect the target folder first.** List every file in the skill directory (`SKILL.md`, `references/`, `scripts/`, `assets/`) without executing any bundled script. Confirm the exact folder path with the user if more than one `SKILL.md` exists.
2. **Run the static pre-check script.** Execute `python3 scripts/check_skill.py --path <skill-folder>` to check YAML frontmatter, line count, hidden Unicode characters, hardcoded personal paths, leaked secrets, and dangerous shell patterns. If `python3` is missing or the script exits non-zero, stop and report the exact error line and exit code rather than guessing.
3. **Score all 8 rubric groups.** Read [references/rubric.md](references/rubric.md) and evaluate `SKILL.md` plus every referenced file across `spec` (20), `trigger` (20), `procedure` (15), `done` (15), `resources` (10), `scripts` (8), `safety` (7), and `upkeep` (5). When the `skillcheatsheet` MCP server (`https://skillcheatsheet.com/mcp`) is connected, also call `score_skill` to confirm the exact automated 100-point score.
4. **Report findings with concrete fixes.** Output the total score, grade (A ≥ 85, B ≥ 70, C ≥ 55, D ≥ 40, F < 40), the top 3 point-loss groups, any safety flags, and line-specific edits needed to pass Verified (80+ with clean spec).
5. **Ask before modifying or publishing files.** Before editing the user's `SKILL.md`, deleting files, or pushing changes to a remote Git repository, summarize the proposed diff and ask for explicit confirmation.

## Error Handling

- **Missing `SKILL.md`:** Report the searched path and ask the user for the correct folder; do not create a new file without permission.
- **Invalid YAML frontmatter or tabs:** Quote the failing line number from `scripts/check_skill.py` and show the corrected YAML block.
- **Suspicious or obfuscated script found:** Do not execute or decode-and-run it. Flag the exact file and line number and recommend rejecting the skill.

## Example

**User request:** "Audit `./skills/weekly-report` and tell me if it is safe and why it scored 64."

**Expected report snippet:**
- **Score:** 64/100 (Grade C, Unverified)
- **Safety:** 7/7 — no hidden characters, no secrets, no risky commands, asks before emailing.
- **Biggest gaps:** `done` (0/15 — add a measurable 2+ item checklist and verification command) and `trigger` (8/20 — add quoted user phrases and a `"Not for..."` clause).

## Done Criteria

Before finishing the audit, verify every item below:

- [ ] `python3 scripts/check_skill.py --path <skill-folder>` ran and exited `0` (or its exact non-zero error was reported).
- [ ] All 8 rubric groups from [references/rubric.md](references/rubric.md) were scored and sum to `<= 100`.
- [ ] Every bundled file inside the skill folder was accounted for without executing untrusted scripts.
- [ ] At least 2 concrete, actionable edits (with file names and target sections) were provided if the score is below 80.
- [ ] No files were edited, deleted, or pushed without prior user confirmation.

## Changelog

- `1.0.0` (2026-12-15): Initial release matching SkillCheatSheet's 27-check rubric and static safety pre-check script.
