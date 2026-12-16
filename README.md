# SkillCheatSheet — Verified AI Skills & MCP Server

Official public repository for **[SkillCheatSheet](https://skillcheatsheet.com/)**: a registry of 11,800+ public AI agent skills (`SKILL.md` folders) graded out of 100 by 27 fixed, rule-based code checks (no AI judges, no GitHub star bias), plus a free remote **MCP server** and step-by-step **Skill Builder**.

Works with **Claude**, **Claude Code**, **Cursor**, **OpenAI Codex**, **VS Code**, **ChatGPT**, and **Gemini CLI**.

---

## 1. Connect the Remote MCP Server (Recommended)

Remote MCP URL (Streamable HTTP, OAuth 2.1 — no API key required):

```text
https://skillcheatsheet.com/mcp
```

### Claude Code
```bash
claude mcp add --transport http --scope user skillcheatsheet https://skillcheatsheet.com/mcp
claude mcp login skillcheatsheet
```

### Cursor (`~/.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "skillcheatsheet": {
      "url": "https://skillcheatsheet.com/mcp"
    }
  }
}
```

### Gemini CLI (`~/.gemini/settings.json`)
```json
{
  "mcpServers": {
    "skillcheatsheet": {
      "httpUrl": "https://skillcheatsheet.com/mcp"
    }
  }
}
```

Full setup steps for **Claude Web/Desktop, ChatGPT, and VS Code**: [skillcheatsheet.com/connect](https://skillcheatsheet.com/connect).

### Available MCP Tools & Prompts

| Tool / Prompt | What it does |
| --- | --- |
| `find_skills` | Search 11,800+ public skills by keyword, occupation, field, Verified status, or minimum code score. |
| `skill_card` | Inspect a skill's 8-group code score, builder score, file list, pinned commit, and install command. |
| `read_skill` | Read a skill's `SKILL.md` (and optionally scripts) at its scored commit, wrapped with safety flags. |
| `score_skill` | Score your own `SKILL.md` out of 100 (code) and 10 (builder) with exact failing checks. |
| `starter_pack` | Get a curated starter pack of high-scoring skills for any of 11 fields and 59 occupations. |
| `starter_pack_for_my_job` | Interactive prompt to pick and install a starter pack for your role. |
| `build_or_fix_skill` | Guided prompt that drafts or repairs a skill until it passes the Verified bar (80+). |

---

## 2. Install the Official `skill-auditor` Skill

Use `skill-auditor` to check any local or third-party `SKILL.md` folder for format compliance, trigger clarity, done criteria, and static safety hazards before installing or publishing.

```bash
npx skills add SkillCheatSheet/skillcheatsheet-skills --skill skill-auditor
```

Or in Claude Code:

```text
/plugin marketplace add SkillCheatSheet/skillcheatsheet-skills
/plugin install skill-auditor@skillcheatsheet-skills
```

---

## 3. Useful Links

- **Verified AI Skills (80+ score, clean spec):** [skillcheatsheet.com/verified](https://skillcheatsheet.com/verified)
- **Browse Skills by Tool (PDF, Excel, MCP, SEO, Figma, GitHub…):** [skillcheatsheet.com/skills/topics](https://skillcheatsheet.com/skills/topics)
- **Curated Claude Code Workflows:** [skillcheatsheet.com/workflows](https://skillcheatsheet.com/workflows)
- **Free Skill Builder & Scorer:** [skillcheatsheet.com/builder/draft-with-existing](https://skillcheatsheet.com/builder/draft-with-existing)
- **How We Score AI Skills (all 27 checks):** [skillcheatsheet.com/blog/how-we-score-ai-skills](https://skillcheatsheet.com/blog/how-we-score-ai-skills)
- **Safety Checklist (10 checks before installing):** [skillcheatsheet.com/blog/is-this-ai-skill-safe](https://skillcheatsheet.com/blog/is-this-ai-skill-safe)
- **State of AI Skills 2026 Report:** [skillcheatsheet.com/blog/state-of-ai-skills-2026](https://skillcheatsheet.com/blog/state-of-ai-skills-2026)

---

## License

MIT — see [LICENSE](./LICENSE).
