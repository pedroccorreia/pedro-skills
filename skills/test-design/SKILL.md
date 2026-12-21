---
name: test-design
description: >-
  Designs vertical red-green TDD tests with independent oracles, real boundary
  execution, and zero tautological mocks. Use when writing tests for new
  features or bug fixes, deciding between unit, integration, contract, or E2E
  tests, or replacing brittle mock-heavy tests. Don't use for repo-wide suite
  audits without new test authoring (use improve-test-suite).
---

# Vertical TDD & Independent-Oracle Test Design (`test-design`)

Print `refs: <loaded files>` before writing tests:
- Choosing the right test level & boundary -> [references/test-selection.md](references/test-selection.md)
- Red-green loop & banning tautological "test lies" -> [references/tdd.md](references/tdd.md)
- Browser / DOM / full-stack UI flows -> [references/browser-e2e.md](references/browser-e2e.md)

## Core Rules
1. **Test through the public interface**: Drive the module's real entrypoints with realistic inputs; never test private helpers directly or assert internal call sequences unless an external contract requires exact wire calls.
2. **Independent oracle**: Compute expected outputs from domain rules or concrete hand-checked examples - never copy-paste production formulas into the test assertion.
3. **Mock only true external boundaries**: Use real in-memory/local data structures, SQLite/testcontainers, and real parsers; mock only third-party network rails, clocks, or paid external APIs.
4. **Prove Red -> Green**: See the test fail for the expected reason before (or by briefly inverting) the implementation change.
