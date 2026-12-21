---
name: improve-test-suite
description: >-
  Audits an existing test suite for tautological test lies, over-mocked
  internals, flaky sleeps, slow redundant fixtures, and fragmented test sprawl,
  proposing high-leverage consolidations. Use when asked to audit, speed up,
  de-flake, or clean up a test suite. Don't use for writing a single feature's
  TDD tests (use test-design).
---

# Test Suite Quality & Anti-Fragility Audit (`improve-test-suite`)

Read [references/test-suite-review.md](references/test-suite-review.md) and print `refs: test-suite-review.md`.

## Workflow
1. **Measure & scan (read-only)**: Inspect test structure, slowest durations (`pytest --durations=15` / `go test -v`), mock density, and recent flaky failures.
2. **Classify defects**: Group findings into `(1)` **Test Lies** (mocking the unit under test, mirror assertions, swallowed errors), `(2)` **Brittle Coupling** (tests breaking on behaviour-preserving refactors), `(3)` **Flake Hazards** (`sleep`, wall-clock/order dependence), and `(4)` **Redundant Sprawl** (10 files testing one function).
3. **Propose surgical upgrades**: Present ranked consolidation/repair candidates with exact `path:line` citations before editing tests.
