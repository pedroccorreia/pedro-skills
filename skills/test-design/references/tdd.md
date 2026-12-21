# Red-Green Discipline & Catching "Test Lies"
A **test lie** passes while proving nothing. Watch for and eliminate four classic test lies:
1. **Mocking the subject**: Mocking the class/method under test and asserting the mock returned what you configured.
2. **Mirror oracle**: Duplicating the production calculation inside `expected = ...` so off-by-one bugs pass both sides.
3. **Permissive assertion**: Checking `assert result is not None` or `status == 200` when the payload is empty or silently errored.
4. **Dead branch**: Catching exceptions in the test or skipping assertions inside `if` blocks that evaluate to `False`.
