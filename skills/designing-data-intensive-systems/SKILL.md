---
name: designing-data-intensive-systems
description: >-
  Applies Designing Data-Intensive Applications (DDIA) engineering checks to
  storage engines, schemas, transactions, partitioning, replication, and stream
  or batch pipelines. Use when designing or reviewing database schemas, state
  stores, event pipelines, distributed consistency guarantees, or backfills.
  Don't use for stateless UI styling or pure in-memory formatting helpers.
---

# Data-Intensive Systems Design Checks (`designing-data-intensive-systems`)

Load only the matching reference(s) and list them in `refs:`:
- Storage layout, indexing, OLTP vs OLAP, and encoding evolution -> [references/foundations-and-storage.md](references/foundations-and-storage.md)
- Isolation anomalies, locks, idempotency, and distributed sagas -> [references/transactions-and-consistency.md](references/transactions-and-consistency.md)
- Sharding keys, hot spots, replication lag, and failover -> [references/partitioning-and-replication.md](references/partitioning-and-replication.md)
- Event logs, outbox, CDC, watermarks, and restartable batch jobs -> [references/streams-and-batch.md](references/streams-and-batch.md)

## Review Output
State `(1)` access patterns & read/write amplification, `(2)` exact consistency/isolation requirement (and what anomaly happens below it), `(3)` hot-partition or lag hazards, and `(4)` crash/replay recovery proof.
