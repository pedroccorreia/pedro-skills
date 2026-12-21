# Security & Trust Boundaries
- **Enforce outside model/caller cooperation**: Authorize caller identity, resource ownership, and allowed actions in deterministic code/policy before executing side effects.
- **Secrets & credentials**: Never log tokens, PII/PAN, or raw credentials, and never embed sample secrets in code or tests.
- **Untrusted inputs**: Parameterise all SQL/shell/template boundaries; never pass interpolated strings to `shell=True`.
- **AI agents, ADK apps, MCP servers & sandboxes**: Load `agent-baseline` to enforce the 4 Software Factory boundaries (`Sandbox`, `Network`, `Supply Chain`, `Identity & Access`) and screen for `CON-02` lethal-trifecta capability combinations.
