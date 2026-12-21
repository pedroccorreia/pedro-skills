# High-Leverage Test Suite Refactoring Rules
- **Consolidate per behaviour/module, not per bug ticket**: Fold `test_bug_42.py` one-off files into parameterized table tests inside the owning module's test file.
- **Delete zero-signal tests**: A test that only checks mocks were called in exact internal order adds maintenance tax with zero regression protection; replace five brittle mock tests with one boundary test.
