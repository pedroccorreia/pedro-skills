# The Four Software Factory Boundaries & Lethal Trifecta (`CON-02`)

Core rule from [../assets/software-factory.md](../assets/software-factory.md): **The agent proposes, policy authorises, and infrastructure enforces.**

## 1. Four External Enforcement Boundaries
1. **Sandbox (`CON-03, CON-04`)** - *Where agent code/tools run*:
   - Use risk-matched isolation (`gVisor` / microVM for untrusted code), unprivileged UID, read-only system/test mounts, zero host Docker socket access, and bounded CPU/memory/duration. Destroy disposable sandboxes on task exit.
2. **Network (`CON-03, AUT-06`)** - *Which systems & operations it can reach*:
   - Enforce default-deny egress outside the sandbox via an L7 proxy/gateway (`GEAP Agent Gateway` / UDS sidecar), blocking RFC1918 private ranges, cloud metadata endpoints, raw sockets, and unapproved MCP servers.
3. **Supply Chain (`DIS-04, DIS-05, CON-01, RES-05`)** - *Which components & sources it can use*:
   - Pin SHA-256 digests of skills (`external-skills-lock.json` / `skills-lock.json`), MCP `toolspec.json` schemas, and dependencies (`uv.lock`). Fail closed on unapproved rug-pull diffs (`RES-05`) and emit a per-run composition BOM (`DIS-05`).
4. **Identity & Access (`AUT-01..09`)** - *Who the agent acts for & what it may do*:
   - Bind distinct workload identity (`SPIFFE` / WIF), attach short-lived credentials at the proxy **outside model context, memory, and `/proc/self/environ`** (`AUT-04`), attenuate authority across A2A hops (`AUT-03`), and gate high-impact actions on independent human/deterministic approval (`AUT-05`).

## 2. Toxic Capability Combinations (`CON-02` - "The Lethal Trifecta")
Flag and break up any single agent or subagent that combines all three:
1. **Exposure to untrusted input** (external tickets, web pages, PR comments, third-party repo files, unvetted tool outputs),
2. **Access to private data or privileged mutating tools** (customer DBs, secrets, source write, production APIs), AND
3. **Unrestricted external communication / egress** (arbitrary HTTP/S, public Git push, outbound email/chat/webhooks).

**Fix**: Split into isolated stages/subagents across deterministic Plane-1 gates, strip ambient MCP inheritance (`inheritMcp: false`), or enforce L7 egress allowlists + inline `Model Armor` inspection.
