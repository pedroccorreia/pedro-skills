# Streams, CDC & Idempotent Batch Processing
- Avoid dual writes (writing to DB + publishing to Pub/Sub/Kafka separately without a transactional outbox or CDC log).
- Design batch backfills as chunked, watermark-checkpointed, idempotent jobs (`f(f(X)) == f(X)`) safe to restart mid-run.
