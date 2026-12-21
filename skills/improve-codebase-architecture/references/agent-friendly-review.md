# Deep Modules & AI-Navigable Architecture Vocabulary
Use precise design terms:
- **Depth**: Ratio of hidden implementation complexity to interface simplicity (Ousterhout). Deep modules reduce both human cognitive load and agent token/file-hop cost.
- **Locality**: Whether all code that must change together when one domain rule changes lives in one place.
- **The Interface Is the Test Surface**: When a module is deep, stable black-box tests at its public boundary survive internal refactors untouched.
