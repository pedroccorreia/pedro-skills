# Autonomy Levels 1-3 Control Progression

Each level inherits the prior level's controls and shifts supervision from the human developer to deterministic infrastructure:

| Autonomy Tier | Who Picks Next Step | Mandatory Agent Baseline Controls |
| :--- | :--- | :--- |
| **Level 1: Human-Orchestrated**<br>*(Local AI Coding Harness)* | Developer chooses steps & reviews output | `AUT-01` (action attribution), `AUT-02` (task-bound authority), `AUT-04` (JIT creds outside prompt), `CON-03` (isolated tool/test execution), `VAL-03` (artifact testing). |
| **Level 2: Workflow-Orchestrated**<br>*(Cloud Workflows + GEAP CI)* | Predefined state machine / workflow | All of L1 + `CON-01` (admission gate), `CON-04` (capability profiles), `AUT-03` (hop attenuation), `AUT-05/07` (independent/step-up approval), `AUT-06` (fail-closed auth), `DIS-01/04/05` (agent/component registries & run BOM), `OBS-01/02/06` (correlated tamper-evident telemetry), `VAL-02` (1P MCP/component tests), `RES-01/02/05` (kill switch, quarantine & rug-pull block). |
| **Level 3: Agent-Orchestrated**<br>*(Autonomous Coordinator / Loops)* | Orchestrator agent divides work | All of L2 + `OBS-03/04` (behaviour drift & permitted-but-unintended action detection), `VAL-01` (adversarial prompt-injection/escape testing), `VAL-04` (pre/post outcome validation), `RES-03` (impact scoping), `DIS-07` (automated discovery & drift reconciliation). |
