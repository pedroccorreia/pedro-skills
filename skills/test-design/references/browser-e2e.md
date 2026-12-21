# Browser & DOM Verification
- Prefer stable user-facing locators (`role`, `aria-label`, visible text, `data-testid`) over brittle CSS class chains.
- Assert zero uncaught `pageerror` / `console.error` events alongside visible DOM state and backend side effects.
