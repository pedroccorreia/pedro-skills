# Diagnosing Async, Ordering & Flaky Failures
- **Never `sleep()` a flake away**: Wall-clock sleeps hide races and slow CI. Replace with deterministic event barriers, fake clocks, or explicit state readiness polls.
- **Repeat under stress**: Reproduce intermittent failures with `--count=50` / `-n auto` / shuffled test order (`pytest-randomly`, `go test -race -count=20`) so you can prove the fix actually eliminated the flake (`50/50` green).
- **Check shared state leaks**: Inspect module-level singletons, temp files, shared DB rows, env vars, and unclosed background tasks bleeding across test cases.
