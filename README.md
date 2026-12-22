# pedro-skills

A working toolkit of 19 portable [Agent Skills](https://agentskills.io) built on the open `SKILL.md` standard.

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

Before writing code or drawing slides, I use these skills to read unfamiliar codebases, surface hidden user decisions, and pressure-test data and system invariants. I also pair them with the upstream [`show-me`](https://github.com/humanlayer/skills) skill to sketch diagrams and code shapes visually while exploring.

**Typical chain:** `` `codebase-investigation` -> `grill-me` -> `go-deeper` -> `designing-data-intensive-systems` ``

| Skill | What it does | When I reach for it |
| :--- | :--- | :--- |
| [codebase-investigation](skills/codebase-investigation/SKILL.md) | Runs a strictly read-only investigation of call paths, state ownership, and git history with `path:line` citations | Stepping into an unfamiliar repo before proposing changes or drawing an architecture diagram |
| [grill-me](skills/grill-me/SKILL.md) | Walks through user-owned product, design, and architectural choices in dependency order with recommended defaults | Starting a greenfield PoC where open decisions would otherwise force rework |
| [go-deeper](skills/go-deeper/SKILL.md) | Stress-tests a draft plan across three axes: altitude (right problem), depth (races/invariants), and range (adversaries/operators) | Reviewing a first-pass design before committing to an implementation |
| [designing-data-intensive-systems](skills/designing-data-intensive-systems/SKILL.md) | Applies DDIA engineering checks to storage engines, schemas, transactions, partitioning, and stream/batch pipelines | Designing stateful demos, backfills, ledgers, or distributed data flows |

### <img src="docs/images/avatars/pip.png" width="32" align="absmiddle" alt="Pip"> 2. Hands-On PoC and Engineering Delivery - Pip (5 skills)

When a concept needs real code to prove it works, these skills keep iteration tight: isolated branches, thin end-to-end tracer bullets, honest tests, and root-cause fixes. For simpler PoCs with a very specific scope, I skip the heavier ceremony - I create a clear planning artifact and let a fleet of agents implement it in parallel. With stronger models, this has become the simplest and fastest path.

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

Once an architecture or PoC works, it still needs to land clearly in a 30-minute customer conversation. These two skills bridge raw technical proof and visual communication, and I pair them with `humanizer` to keep copy natural and free of AI-sounding phrasing.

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

## Companion Open-Source Skills

I keep third-party skills out of this repository to avoid drift. These companion open-source collections pair well alongside `pedro-skills`:

- `show-me` - [humanlayer/skills](https://github.com/humanlayer/skills)
- `writing-for-agents`, `prototype`, `to-questionnaire` - [mattpocock/skills](https://github.com/mattpocock/skills)
- `architect`, `blast-radius`, `correct`, `interrogate`, `statechart` - [cursor/plugins](https://github.com/cursor/plugins)
- `humanizer` - Wikipedia-based AI prose editor

---

## How to Install

Every skill lives one level deep under `skills/<name>/SKILL.md` using the open `agentskills.io` format, alongside standard bundle manifests and a local installer. Any compatible agent harness can load the exact same repository without copying or converting files.

![One canonical skills tree deploying across any compatible agent harness](docs/images/cross-tool-architecture.png)

### Universal CLI (`npx skills`)

```bash
# Install into the current workspace
npx skills add pedroccorreia/pedro-skills

# Install globally across all local workspaces
npx skills add pedroccorreia/pedro-skills -g
```

### Local Clone Installer (Copy or Symlink Mode)

```bash
git clone https://github.com/pedroccorreia/pedro-skills.git
cd pedro-skills

# Copy all 19 skills into the current project
./scripts/install.sh --scope project

# Or symlink globally so git pull updates every workspace
./scripts/install.sh --scope global --link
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
