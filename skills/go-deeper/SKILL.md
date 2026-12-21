---
name: go-deeper
description: >-
  Stress-tests a concrete draft plan, architecture, or prompt across three axes
  - altitude (right problem and leverage), depth (hidden invariants, races, and
  failure modes), and range (adjacent systems, operators, and adversaries). Use
  when the user asks to 'go deeper' on a draft plan or when a first-pass design
  skips failure modes and edge cases. Don't use to execute an approved plan (use
  engineering) or interview open product preferences (use grill-me).
---

# Three-Axis Plan & Design Stress-Test (`go-deeper`)

Check which axes apply and print `refs: <axes loaded>` before writing your critique:
- Larger organisational/system leverage or repeated cycle work -> [references/altitude.md](references/altitude.md)
- Invariants, concurrency, failure recovery, and boundary rigour -> [references/depth.md](references/depth.md)
- Cross-system blast radius, operators, and adversarial abuse -> [references/range.md](references/range.md)

## Workflow
1. **Stay read-only**: Read the draft plan and inspect the real code boundaries it touches directly.
2. **Evaluate across the active axes**: Discard generic advice; keep only findings grounded in this codebase or spec.
3. **Output ranked upgrades**: Group findings under **Altitude**, **Depth**, and **Range**, naming for each: the blind spot, the concrete failure or missed leverage, and the exact plan edit that closes it.
