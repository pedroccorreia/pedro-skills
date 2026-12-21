# Module & API Boundary Design
- **Single invariant owner**: Every state invariant belongs to exactly one module. If two modules must coordinate to keep data valid, merge the seam or move the check inside the owner.
- **One adapter = premature seam**: Do not invent abstract interfaces with a single implementation unless crossing an external I/O boundary (network, clock, payment rail) needed for deterministic testing.
- **Make illegal states unrepresentable**: Replace boolean flag combinations and stringly-typed status pairs with discriminated unions / sum types / explicit state structs.
