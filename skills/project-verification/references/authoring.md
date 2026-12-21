# Authoring a Cold-Runnable Verification Recipe
Write for an agent reading cold mid-task with zero prior context:
- **Ready != Listening**: Verify migrations/seed state finished, not just TCP port open.
- **Isolation**: Document custom `PORT` / temp data-dir flags so verification never clobbers a developer's running dev server.
- **Cleanup safety**: Record child PIDs in a temp pidfile and `kill` only those PIDs — never `pkill -f node` or `killall python`.
