# Tracing Historical Design Evidence

When answering *why* code is shaped a certain way:
1. Run `git log -S '<symbol>' -p -n 5`, `git log -L <start>,<end>:<file>`, or `git blame` to find the introducing commit.
2. Check adjacent `ADR`, `DESIGN.md`, test names, and issue/bug references in commit messages.
3. Separate **verified historical intent** (explicitly stated in commit/ADR/test) from **inferred constraints** (labelled clearly as inference).
