# Performance & Capacity Checks
- **Bound every collection & wait**: Every network call needs an explicit timeout; every query/list endpoint needs pagination or a hard limit; every queue/retry loop needs bounded backoff and max attempts.
- **Eliminate N+1 I/O**: Batch RPCs and queries outside loops. Measure baseline latency/allocations before micro-optimising.
