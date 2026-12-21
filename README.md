# pedro-skills

Portable [Agent Skills](https://agentskills.io) for software engineering, AI agent security, HTML design artifacts, and self-contained presentation decks.

Every skill follows the flat `skills/<name>/SKILL.md` open standard so the same repository works natively with **Google Antigravity**, **Claude Code**, and **Gemini CLI**.

## Quickstart Installation

### Universal Cross-Tool CLI (`npx skills`)

```bash
# Install interactively for detected agents
npx skills add pedroccorreia/pedro-skills

# Install non-interactively for both Antigravity and Claude Code
npx skills add pedroccorreia/pedro-skills -a antigravity -a claude-code
```

### Claude Code Plugin Marketplace

```text
/plugin marketplace add pedroccorreia/pedro-skills
/plugin install swe-engineering@pedro-skills
/plugin install ai-security@pedro-skills
/plugin install design-and-presentations@pedro-skills
```

### Gemini CLI

```bash
gemini skills install https://github.com/pedroccorreia/pedro-skills.git --path skills/<skill-name> --scope workspace
```

### Local Clone Installer (Copy or Symlink Mode)

```bash
git clone https://github.com/pedroccorreia/pedro-skills.git
cd pedro-skills

# Copy all skills into ./.agents/skills, ./.claude/skills, and ./.gemini/skills
./scripts/install.sh --agent all --scope project

# Or symlink globally into ~/.gemini/antigravity/skills and ~/.claude/skills
./scripts/install.sh --agent antigravity,claude --scope global --link
```

## Skill Catalog (19 Skills)

### Software Engineering (`swe-engineering`)

| Skill | Description |
| :--- | :--- |
| [codebase-investigation](skills/codebase-investigation/SKILL.md) | Strictly read-only subsystem investigation with `path:line` citations and boundary maps |
| [debugging](skills/debugging/SKILL.md) | Reproduces failures first and traces backward to root cause before editing production code |
| [describe-pr](skills/describe-pr/SKILL.md) | Drafts concise, evidence-backed PR descriptions with a Merge Danger blast-radius footer |
| [designing-data-intensive-systems](skills/designing-data-intensive-systems/SKILL.md) | Applies DDIA checks to schemas, storage engines, transactions, partitioning, and streams |
| [engineering](skills/engineering/SKILL.md) | Grill, Shape, and Verify implementation loop with Slice 0 tracer bullets and Pass 2 review |
| [finishing-a-development-branch](skills/finishing-a-development-branch/SKILL.md) | Final branch wrap-up, approval-gated merge/push, and temporary worktree cleanup |
| [go-deeper](skills/go-deeper/SKILL.md) | Three-axis stress test (altitude, depth, range) for draft plans and designs |
| [grill-me](skills/grill-me/SKILL.md) | Dependency-frontier design interview with recommended defaults before coding |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Audits git hotspots for shallow wrappers, leaking seams, and scattered invariants |
| [improve-test-suite](skills/improve-test-suite/SKILL.md) | Audits existing test suites for tautological mocks, flaky sleeps, and slow fixtures |
| [project-verification](skills/project-verification/SKILL.md) | Creates repeatable end-to-end verification runbooks (`proof.md`) |
| [receiving-code-review](skills/receiving-code-review/SKILL.md) | Verifies incoming PR review comments against code and tests before acting |
| [review-and-simplify-changes](skills/review-and-simplify-changes/SKILL.md) | Two-axis Pass 2 diff review (Spec conformance and Simplification) capped at 2 rounds |
| [test-design](skills/test-design/SKILL.md) | Designs vertical red-green TDD tests with independent oracles and real boundaries |
| [using-git-worktrees](skills/using-git-worktrees/SKILL.md) | Creates isolated Git branches and worktrees and verifies a clean test baseline |
| [writing-skills](skills/writing-skills/SKILL.md) | Authors and refines `SKILL.md` descriptions, progressive-disclosure splits, and checks |

### AI Agent Security (`ai-security`)

| Skill | Description |
| :--- | :--- |
| [agent-baseline](skills/agent-baseline/SKILL.md) | Audits AI agents, MCP servers, and local harnesses against the 35-control Agent Baseline |

### Design & Presentations (`design-and-presentations`)

| Skill | Description |
| :--- | :--- |
| [design-studio](skills/design-studio/SKILL.md) | High-fidelity HTML design artefacts (landing pages, decks, prototypes, animations, posters) |
| [customer-preso](skills/customer-preso/SKILL.md) | Self-contained 1920x1080 HTML presentation engine with external sanitiser and 16:9 PDF export |

## Recommended Upstream Community Skills

These companion open-source skills are maintained upstream and pair well with this collection:

- [google/skills](https://github.com/google/skills) and [google/agents-cli](https://github.com/google/agents-cli) - Google Cloud and ADK skills
- `frontend-design` - [Anthropic Skills](https://github.com/anthropics/skills)
- `show-me` - [humanlayer/skills](https://github.com/humanlayer/skills)
- `writing-for-agents`, `prototype`, `to-questionnaire` - [mattpocock/skills](https://github.com/mattpocock/skills)
- `architect`, `blast-radius`, `correct`, `interrogate`, `statechart` - [cursor/plugins](https://github.com/cursor/plugins)
- `humanizer` - Wikipedia-based AI prose editor

## Validation

Run the built-in validator locally before committing:

```bash
python3 scripts/validate_skills.py
```

## Licence & Attribution

- Repository root: [Apache License 2.0](LICENSE)
- `skills/design-studio`: adapted from [jiji262/claude-design-skill](https://github.com/jiji262/claude-design-skill) under the [MIT Licence](skills/design-studio/LICENSE)
- `skills/agent-baseline/assets`: incorporates schemas from [agentbaseline.org](https://agentbaseline.org) under [Apache License 2.0](skills/agent-baseline/assets/LICENSE-schemas)
