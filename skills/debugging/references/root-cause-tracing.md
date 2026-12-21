# Backward Root-Cause Tracing
1. **Observe exact state**: Log or inspect the actual runtime values at the failure line rather than assuming what they hold.
2. **Walk the call chain**: For each frame from crash -> ingress, ask: *"Was the value already wrong on entry to this function?"* Keep walking upward until the answer is *"No - it went wrong right here."*
3. **Recent delta check**: If this worked previously, run `git log -p -n 10 -- <paths>` or `git bisect` to isolate the introducing diff.
4. **3-strike rule**: If two instrumentation/fix hypotheses fail in a row, stop patching, re-read the full execution flow end-to-end, and state the falsified hypotheses before forming a third.
