# pedro-skills

A working toolkit of 19 portable [Agent Skills](https://agentskills.io) built for **Gemini Antigravity**, **Claude Code**, and **Gemini CLI**.

## How I Work

I work as a Customer Engineer across two connected halves of the same job:

- **Architecture and storytelling:** clarifying ambiguous customer problems, mapping system trade-offs, stress-testing weak assumptions, and turning complex technical findings into clear executive decks.
- **Hands-on PoC engineering:** proving novel concepts with real running code, isolated vertical slices, root-cause debugging, and security boundary checks before putting any claim on a slide.

Most AI coding tools treat those two halves as separate worlds. This repository packages the 19 reusable skills I rely on to move smoothly from a messy customer ask to a tested prototype, a hardened architecture, and a customer-ready presentation.

![Builder-Architect workflow across 19 Agent Skills with the Aussie Tactile Clay crew](docs/images/workflow-loop.png)

## Meet the Crew

| <img src="docs/images/avatars/aerie.png" width="84" alt="Aerie the Wedge-Tailed Eagle"> | <img src="docs/images/avatars/pip.png" width="84" alt="Pip the Platypus"> | <img src="docs/images/avatars/mags.png" width="84" alt="Mags the Magpie"> | <img src="docs/images/avatars/quill.png" width="84" alt="Quill the Echidna"> | <img src="docs/images/avatars/lyra.png" width="84" alt="Lyra the Lyrebird"> | <img src="docs/images/avatars/bower.png" width="84" alt="Bower the Bowerbird"> |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Aerie** | **Pip** | **Mags** | **Quill** | **Lyra** | **Bower** |
| Wedge-Tailed Eagle | Platypus | Magpie | Echidna | Lyrebird | Bowerbird |
| Shape & Stress-Test | Build & Prove PoC | Harden & Ship | AI Security | Visualise & Present | Evolve Toolkit |

---

## The Skill Groups I Rely On

Each group maps to a real phase in my week, from shaping an architecture to shipping a working proof of concept and putting it in front of a room.

### <img src="docs/images/avatars/aerie.png" width="32" align="absmiddle" alt="Aerie"> 1. Architecture, Discovery and Stress-Testing - Aerie (4 skills)

Before writing code or drawing slides, I use these skills to read unfamiliar codebases, surface hidden user decisions, and pressure-test data and system invariants.

**Typical chain:** `` `codebase-investigation` -> `grill-me` -> `go-deeper` -> `designing-data-intensive-systems` ``

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [codebase-investigation](skills/codebase-investigation/SKILL.md) | Runs a strictly read-only investigation of call paths, state ownership, and git history with `path:line` citations | Stepping into an unfamiliar repo before proposing changes or drawing an architecture diagram |
| [grill-me](skills/grill-me/SKILL.md) | Walks through user-owned product, design, and architectural choices in dependency order with recommended defaults | Starting a greenfield PoC where open decisions would otherwise force rework |
| [go-deeper](skills/go-deeper/SKILL.md) | Stress-tests a draft plan across three axes: altitude (right problem), depth (races/invariants), and range (adversaries/operators) | Reviewing a first-pass design before committing to an implementation |
| [designing-data-intensive-systems](skills/designing-data-intensive-systems/SKILL.md) | Applies DDIA engineering checks to storage engines, schemas, transactions, partitioning, and stream/batch pipelines | Designing stateful demos, backfills, ledgers, or distributed data flows |

### <img src="docs/images/avatars/pip.png" width="32" align="absmiddle" alt="Pip"> 2. Hands-On PoC and Engineering Delivery - Pip (5 skills)

When a concept needs real code to prove it works, these skills keep iteration tight: isolated branches, thin end-to-end tracer bullets, honest tests, and root-cause fixes.

**Typical chain:** `` `using-git-worktrees` -> `engineering` + `test-design` -> `debugging` -> `project-verification` ``

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [engineering](skills/engineering/SKILL.md) | Grill, Shape, and Verify implementation loop with Slice 0 tracer bullets and vertical red-green slices | Building new PoC capabilities or refactoring code where the goal is clear |
| [test-design](skills/test-design/SKILL.md) | Designs vertical TDD tests against real boundaries with independent oracles and zero tautological mocks | Writing tests that genuinely fail when production behaviour breaks |
| [debugging](skills/debugging/SKILL.md) | Reproduces unexplained failures first and traces backward to the origin before touching production code | Diagnosing regressions, flaky async behaviour, or broken PoC runs |
| [project-verification](skills/project-verification/SKILL.md) | Creates repeatable end-to-end verification runbooks (`proof.md`) covering startup, flows, and cleanup | Making sure a demo or prototype works end-to-end right before a customer session |
| [using-git-worktrees](skills/using-git-worktrees/SKILL.md) | Creates isolated Git branches and worktrees with verified clean test baselines | Exploring two competing PoC approaches without tangling a dirty working tree |

### <img src="docs/images/avatars/mags.png" width="32" align="absmiddle" alt="Mags"> 3. Code Quality, Review and Shipping - Mags (6 skills)

PoCs turn into reference implementations quickly. These skills catch spec drift, delete accidental complexity, respond to review comments with evidence, and wrap up branches cleanly.

**Typical chain:** `` `review-and-simplify-changes` -> `describe-pr` -> `finishing-a-development-branch` ``

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [review-and-simplify-changes](skills/review-and-simplify-changes/SKILL.md) | Independent two-axis Pass 2 diff review (Spec conformance and Simplification) capped at 2 rounds | Auditing my own diff before calling a feature or prototype complete |
| [receiving-code-review](skills/receiving-code-review/SKILL.md) | Checks incoming human or bot review comments against real code and tests before acting | Addressing PR feedback without blindly accepting false positives |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Audits git hotspots for shallow pass-through wrappers, leaking seams, and scattered invariants | Turning a fast prototype into a cleaner, deeper module layout |
| [improve-test-suite](skills/improve-test-suite/SKILL.md) | Audits test suites for tautological assertions, over-mocked internals, flaky sleeps, and slow fixtures | Speeding up and hardening a noisy test suite |
| [describe-pr](skills/describe-pr/SKILL.md) | Drafts concise, evidence-backed PR descriptions ending with a Merge Danger blast-radius footer | Opening a clear PR grounded in real diff and test output |
| [finishing-a-development-branch](skills/finishing-a-development-branch/SKILL.md) | Runs final branch wrap-up, approval-gated merge or push, and temporary worktree cleanup | Landing verified changes and tidying up temporary branches |

### <img src="docs/images/avatars/quill.png" width="32" align="absmiddle" alt="Quill"> 4. AI Agent Security and Trust Boundaries - Quill (1 skill)

This skill stands on its own because every customer AI prototype eventually meets a security architect. I rely on it to verify sandboxes, egress boundaries, supply-chain lockfiles, and prompt-injection exposure before an agent leaves my laptop.

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [agent-baseline](skills/agent-baseline/SKILL.md) | Audits AI agents, MCP servers, and local harnesses against the 35-control Agent Baseline (`agentbaseline.org`), four Software Factory boundaries, and `CON-02` lethal-trifecta risks | Reviewing agent architectures, tool permissions, or MCP egress boundaries |

### <img src="docs/images/avatars/lyra.png" width="32" align="absmiddle" alt="Lyra"> 5. Visual Prototyping and Executive Storytelling - Lyra (2 skills)

Once an architecture or PoC works, it still needs to land clearly in a 30-minute customer conversation. These two skills bridge raw technical proof and visual communication.

**Typical chain:** `` `design-studio` (visual exploration or interactive prototype) -> `customer-preso` (1920x1080 deck, external sanitiser, 16:9 PDF) ``

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [design-studio](skills/design-studio/SKILL.md) | Produces high-fidelity HTML design artefacts (landing pages, prototypes with Tweaks, animations, posters, design canvases) with fact verification and brand asset checks | Mocking up interactive product concepts, UI explorations, or visual storyboards |
| [customer-preso](skills/customer-preso/SKILL.md) | Builds self-contained 1920x1080 HTML presentation decks with configurable co-brand lockups, presenter intro, click-to-reveal pacing, external sanitiser, and 16:9 PDF verification | Turning technical work into a clean customer presentation and exporting a leak-free external copy |

### <img src="docs/images/avatars/bower.png" width="32" align="absmiddle" alt="Bower"> 6. Meta-Craft - Evolving the Toolkit - Bower (1 skill)

Skills only stay useful when their descriptions trigger accurately and their token footprint stays small.

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [writing-skills](skills/writing-skills/SKILL.md) | Authors and refines `SKILL.md` triggers, progressive-disclosure `references/` splits, and checks | Turning a repeated personal workflow into a clean, portable skill |

---

## How Skills Chain Together in Practice

<details>
<summary><strong>Scenario A: Driving a novel PoC from blank slate to customer readout</strong></summary>

1. **Clarify open choices:** Run `grill-me` to settle product semantics and architecture doors before writing code.
2. **Stress-test the plan:** Run `go-deeper` to catch race conditions, missing failure modes, and blast-radius gaps.
3. **Build the PoC in slices:** Spin up a branch with `using-git-worktrees`, build Slice 0 with `engineering` + `test-design`, and verify end-to-end with `project-verification`.
4. **Verify security boundaries:** Run `agent-baseline` if the PoC uses agents, tools, or MCP servers.
5. **Clean up and present:** Run `review-and-simplify-changes`, explore UI concepts with `design-studio`, and package the customer story with `customer-preso` (plus its external sanitiser and PDF export).

</details>

<details>
<summary><strong>Scenario B: Stepping into an unfamiliar codebase for an architecture review</strong></summary>

1. **Trace reality first:** Use `codebase-investigation` to map entrypoints, state owners, and git rationale with `path:line` citations.
2. **Check data and module seams:** Pair `designing-data-intensive-systems` (for storage, consistency, and pipelines) with `improve-codebase-architecture` and `improve-test-suite`.
3. **Deliver the findings:** Visualise options in `design-studio` or present the readout and next steps using `customer-preso`.

</details>

---

## Companion Upstream Community Skills

I intentionally keep third-party and vendor-maintained skills out of this repository to avoid drift. These companion open-source skills pair well alongside `pedro-skills`:

- [google/skills](https://github.com/google/skills) and [google/agents-cli](https://github.com/google/agents-cli) - official Google Cloud and ADK skills
- `frontend-design` - [Anthropic Skills](https://github.com/anthropics/skills)
- `show-me` - [humanlayer/skills](https://github.com/humanlayer/skills)
- `writing-for-agents`, `prototype`, `to-questionnaire` - [mattpocock/skills](https://github.com/mattpocock/skills)
- `architect`, `blast-radius`, `correct`, `interrogate`, `statechart` - [cursor/plugins](https://github.com/cursor/plugins)
- `humanizer` - Wikipedia-based AI prose editor

---

## How to Install

Every skill lives one level deep under `skills/<name>/SKILL.md` using the open `agentskills.io` format, alongside `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`. That lets the exact same repository install cleanly into **Gemini Antigravity**, **Claude Code**, and **Gemini CLI**.

![Single canonical skills tree deploying to Gemini Antigravity, Claude Code, and Gemini CLI](docs/images/cross-tool-architecture.png)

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

# Copy all 19 skills into ./.agents/skills, ./.claude/skills, and ./.gemini/skills
./scripts/install.sh --agent all --scope project

# Or symlink globally into ~/.gemini/antigravity/skills and ~/.claude/skills
./scripts/install.sh --agent antigravity,claude --scope global --link
```

---

## Validation and Licence

Run the built-in validator locally before committing:

```bash
python3 scripts/validate_skills.py
```

- Repository root: [Apache License 2.0](LICENSE)
- `skills/design-studio`: adapted from [jiji262/claude-design-skill](https://github.com/jiji262/claude-design-skill) under the [MIT Licence](skills/design-studio/LICENSE)
- `skills/agent-baseline/assets`: incorporates schemas from [agentbaseline.org](https://agentbaseline.org) under [Apache License 2.0](skills/agent-baseline/assets/LICENSE-schemas)
