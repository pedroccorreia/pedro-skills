# Delegated `reviewer` Subagent Brief Template

Pass a self-contained brief to an independent review subagent:
- **Diff target**: Exact `git diff` command or list of modified absolute file paths.
- **Originating contract**: Bullet summary of what the user/spec asked for.
- **Required output**: Separate `## Spec & Correctness` and `## Simplification & Standards` sections. Every finding MUST include `[severity: high|med|low] path:line` + quoted snippet + concrete fix. Under 450 words.
