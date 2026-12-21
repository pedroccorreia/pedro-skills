# Partitioning & Replication
- Inspect partition/shard keys for monotonic timestamp or celebrity-tenant hotspotting; salt or prefix high-skew keys where range scans permit.
- Account for **read-after-write** and **monotonic read** anomalies when routing reads to async replicas.
