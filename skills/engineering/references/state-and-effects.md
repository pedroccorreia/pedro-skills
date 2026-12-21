# Durable State, Money, Concurrency & Side Effects
- **Idempotency**: Every retryable mutation, webhook consumer, or background job must take an idempotency key or satisfy `f(f(x)) == f(x)`.
- **Monetary precision**: Represent currency in integer minor units (`int64` cents) or explicit fixed-point `Decimal` with explicit rounding; never IEEE-754 floats.
- **Separate state commits from external effects**: Use transactional outbox or write-ahead state transitions before calling external APIs so crashes cannot orphan side effects.
- **Race/state-machine escalation**: When concurrent retries, locks, or multi-step protocols carry high blast radius, model-check with `create-formal-verification-skill` or `statechart` (see [external-skills.md](external-skills.md)).
