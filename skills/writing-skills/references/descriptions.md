# Writing High-Precision Skill Descriptions
Agent harnesses inject **only** `name` and `description` at rest. Every word in `description` must earn its standing tokens:
- Lead with concrete verbs + artefacts (`"Audits PostgreSQL DDL for..."`, not `"Helps with databases"`).
- Include `"Use when..."` with user phrasings and `"Don't use for..."` naming adjacent skills when domain terms overlap.
