---
name: writing-skills
description: >-
  Authors and refines SKILL.md files with sharp Use-when and Don't-use-for
  routing descriptions, progressive-disclosure references/ splits, and
  behavioural checks. Use when creating a new agent skill, fixing skill routing
  overlap, splitting bloated SKILL.md files into references/, or turning /retro
  lessons into skills. Don't use for repo-specific rules (put those in project
  AGENTS.md).
---

# Progressive-Disclosure Skill Authoring (`writing-skills`)

Pair with `writing-for-agents` and load matching reference(s) into `refs:`:
- Writing crisp frontmatter `description` triggers & exclusions -> [references/descriptions.md](references/descriptions.md)
- Testing whether a skill measurably improves behaviour -> [references/evaluating-skills.md](references/evaluating-skills.md)
- Deciding whether a lesson belongs in code, lint, `AGENTS.md`, or `SKILL.md` -> [references/session-lessons.md](references/session-lessons.md)

## Authoring Contract
1. **Keep `SKILL.md` under ~70 lines**: Put only the routing frontmatter, reference table, and core 3-5 step workflow in `SKILL.md`. Move detailed checklists, schemas, and edge cases into `references/*.md`.
2. **Third-person `description` with both positive & negative boundaries**: State *what* it does, *Use when...*, and *Don't use for...* (naming the sibling skill that owns adjacent tasks).
3. **Executable over prose**: Move brittle shell recipes or parsers into `scripts/` and link them via relative markdown links.
