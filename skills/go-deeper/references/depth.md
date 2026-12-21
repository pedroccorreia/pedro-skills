# Axis 2: Depth (Invariants, Failure Modes & State)
- State the core invariant in one sentence: what must *never* be true at rest or across a crash?
- Check partial failure: network timeout mid-flight, duplicate retry delivery, out-of-order events, clock skew, and cold-start empty state.
- Check data precision & types: can invalid states be made unrepresentable at compile/parse time instead of checked in five callers?
