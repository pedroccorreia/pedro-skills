# Maintaining Verification Recipes Against Drift
1. Diff commits touching routes, CLI flags, env vars, or startup scripts since the recipe was last updated.
2. Re-run `Doctor` and affected feature journeys; classify each failure explicitly as **recipe drift** (update the recipe) vs **real product regression** (report/fix the bug, never weaken assertions).
