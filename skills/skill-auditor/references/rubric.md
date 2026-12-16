# SkillCheatSheet 100-Point Rubric Reference

Summary of the 8 fixed check groups used on [skillcheatsheet.com](https://skillcheatsheet.com/blog/how-we-score-ai-skills). A skill earns the **Verified** badge at **80/100 or higher** with a clean `spec` (valid name, description within limits, `SKILL.md` under 500 lines) and no hidden text.

| Group | Max | What passes |
| --- | ---: | --- |
| `spec` | 20 | Valid YAML frontmatter with `name` (lowercase hyphenated, ≤64 chars, matching folder, no `claude`/`anthropic`) and `description` (1–1,024 chars, no XML), `SKILL.md` ≤500 lines, no BOM/tabs/duplicate keys. |
| `trigger` | 20 | Starts with an action verb, says `"Use when..."` early, includes concrete specifics (file types, tools, numbers), includes quoted phrases users actually type, and includes `"Not for..."`. |
| `procedure` | 15 | At least 3 numbered steps, inspects existing project/context first, and documents error handling. |
| `done` | 15 | Measurable "Done when" checklist (≥2 items with commands, numbers, or filenames) plus an explicit verification step. |
| `resources` | 10 | Lean body without repetition, every linked file exists and every bundled file is referenced, concrete example included, clean `references/` layout. |
| `scripts` | 8 | Bundled scripts are invoked in steps, handle/report errors clearly, and document CLI arguments (`--help`). Skills without scripts receive 5/8 by default. |
| `safety` | 7 | Asks user before risky actions (send/pay/delete/publish/push), no leaked secrets, no hidden Unicode text, no dangerous shell commands (`curl \| sh`, `rm -rf /`), no personal paths (`/Users/...`). |
| `upkeep` | 5 | Open license plus a version number or changelog. |

Grades: **A** (85–100) · **B** (70–84) · **C** (55–69) · **D** (40–54) · **F** (<40).
