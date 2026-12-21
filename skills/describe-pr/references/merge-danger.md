# Merge Danger Classification Rubric

Classify from the **actual diff**, never optimism:
- **Door**:
  - `Two-way (reversible)`: Pure git revert restores prior behaviour cleanly with zero data repair.
  - `One-way (irreversible / stateful)`: Drops/mutates persistent data, publishes external SDK/wire tokens, or triggers external side effects.
- **Blast Radius**:
  - `Localized`: Touches leaf module/UI/tests with no cross-package signature or schema changes.
  - `Cross-module`: Alters shared internal interfaces or background job contracts.
  - `API / Schema / Data`: Modifies public HTTP/gRPC/MCP schemas, database DDL, auth policies, or financial calculations.
