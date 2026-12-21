---
name: debugging
description: >-
  Reproduces unexplained, intermittent, or regressions failures first and traces
  backward to the root cause before editing production code. Use when diagnosing
  test failures, stack traces, runtime bugs, regressions, or flaky tests where
  the exact cause is not yet proven. Don't use when the root cause is already
  known (use engineering).
---

# Root-Cause Debugging (`debugging`)

Print `refs: <loaded files>` before running diagnostics:
- Always load [references/root-cause-tracing.md](references/root-cause-tracing.md).
- Race conditions, timeouts, ordering bugs, or intermittent flakes -> also load [references/async-and-flakes.md](references/async-and-flakes.md).

## Workflow
1. **Reproduce before editing**: Run the minimal failing test, command, or request to capture the exact error/symptom. Never guess-and-patch unverified hypotheses.
2. **Trace backward to origin**: Follow the bad value or unexpected state upstream across callers until you find the exact `path:line` where a valid input turned into an invalid state.
3. **Lock in a failing regression test**: Write or tighten a test (`test-design`) that fails deterministically for this exact root cause.
4. **Fix at the origin, not the crash site**: Fix the root invariant violation (avoid masking symptoms with defensive `if x is None` guards unless explicitly requested as a mitigation), verify the regression test turns green, and run surrounding suite checks.
