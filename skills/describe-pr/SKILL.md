---
name: describe-pr
description: >-
  Drafts a concise, evidence-backed Pull Request description from the
  verified diff and test output, ending with a Merge Danger blast-radius footer.
  Use when drafting or updating a GitHub PR description after
  implementation and Pass 2 review finish. Don't use before implementation and
  verification are complete.
---

# Evidence-Backed PR Description (`describe-pr`)

Read [references/merge-danger.md](references/merge-danger.md) on every run to classify Door and Blast Radius accurately. Print `refs: merge-danger.md`.

## Output Structure
Ground every line in `git diff <base>...HEAD` and real command outputs (never invent test runs):
1. **Summary (Why & What)**: 2-4 sentences stating the problem/invariant and the structural change made.
2. **Key Changes**: Scannable bullets grouped by logical capability (not a raw file-by-file changelog).
3. **Verification**: Exact test/build/proof commands executed and their pass counts (plus any explicit local test gaps).
4. **Merge Danger Footer**: Door (`Two-way` vs `One-way`), Blast Radius (`Localized` | `Cross-module` | `API/Contract` | `Persistent Data`), and Rollback path.
