# Verification Proof Bar
- Exercise the **real entrypoint or public interface** with realistic inputs, asserting both return values and durable side effects.
- Confirm new tests **fail when the production fix/branch is inverted or stubbed** (catches tautological tests).
- State plainly any environment gap that could not be executed locally (e.g., prod IAM or external webhook).
