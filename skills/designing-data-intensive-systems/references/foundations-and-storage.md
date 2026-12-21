# Storage, Indexing & Schema Evolution
- Match index structures to query predicates (composite B-tree prefix order, covering indexes vs write amplification, append-only immutable ledgers for auditability).
- Ensure forward + backward schema compatibility across rolling deployments (never drop or rename active columns in one step).
