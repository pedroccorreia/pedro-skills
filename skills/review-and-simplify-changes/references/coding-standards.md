# Pass-2 Review Checklist: Correctness, Test Honesty & Simplification

## Axis A: Spec, Invariants & Failure Modes (Hard Blockers)
1. **Missing or Extra Behaviour**: Every requested requirement is implemented; zero unrequested endpoints, flags, or scope creep.
2. **Boundary & Error Paths**: Null/empty inputs, partial failures, timeouts, auth checks, and numeric precision (`int64`/`Decimal` on money) handled at the origin.
3. **Test Honesty (Zero Test Lies)**: New/updated tests exercise real interfaces with independent oracles and fail if the production change is reverted.
4. **AI Agent & MCP Boundaries (when diff touches agents/MCP/sandboxes)**: Verify `AUT-04` (zero credentials in prompt/env), `AUT-06` (fail-closed auth), `CON-02` (no lethal trifecta), and `RES-05` (pinned tool/skill schemas via `agent-baseline`).

## Axis B: Subtraction & Structural Clarity (Judgement Calls - Repo Overrides Win)
1. **Deletion Check**: Delete unused parameters, single-caller pass-through helpers, speculative config knobs, and dead imports added during Pass 1 exploration.
2. **Fowler Smell Baseline**: Flag *Middle Man* wrappers, *Shotgun Surgery*, *Data Clumps*, *Primitive Obsession* on domain IDs/units, *Divergent Change*, and *Mysterious Names* — only where repo conventions do not endorse them and linters do not already check them.
