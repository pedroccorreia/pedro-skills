# Transactions, Isolation & Consistency
- Check explicitly for **lost updates** (read-modify-write without `SELECT FOR UPDATE` / CAS / serializable isolation) and **write skew** (two concurrent txns reading overlapping invariants and writing disjoint rows).
- Remember distributed queues + RPCs give **at-least-once** delivery: pair deterministic idempotency keys with atomic state transitions.
