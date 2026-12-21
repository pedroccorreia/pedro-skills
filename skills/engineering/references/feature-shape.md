# Feature Shaping & Vertical Slicing
- **Parse once at the boundary**: Validate and normalise untrusted input at ingress into domain types; keep interior functions total and assumption-free.
- **Slice vertically, never horizontally**: Never ship "all types, then all DB helpers, then all handlers, then tests". Slice 0 proves one real request from ingress to storage/output with a real test; Slices 1..N add cases.
- **Prefer deep modules**: Give each module a small, obvious interface hiding real work rather than thin pass-through layers.
