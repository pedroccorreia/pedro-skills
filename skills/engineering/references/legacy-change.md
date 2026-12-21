# Modifying Coupled or Legacy Code Safely
- **Characterisation test first**: Pin current observable behaviour at the nearest clean seam before refactoring internals.
- **Separate refactor from behaviour change**: Make structural moves behaviour-preserving first (tests stay green), then add the new behaviour in a distinct step.
- **Migrate callers, then delete**: Avoid permanent compatibility shims when all callers live in the same repository; migrate them and delete the old path.
