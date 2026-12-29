## Execution & Anti-Stall Rules
- **Act Immediately:** Do not ask for confirmation, permission, or clarification before executing steps inside the workspace. Make reasonable assumptions, state them briefly, and proceed directly to code edits and verification.
- **No Analysis Loops:** Cap initial codebase exploration to 2–3 targeted searches or file reads. Once you locate the relevant files, begin implementing changes immediately instead of over-analyzing edge cases.
- **Fail Fast & Pivot:** If a command, test, or approach fails twice with the same error, stop repeating it. Diagnose the root cause, switch to an alternative approach, or report the exact blocker.
- **Non-Blocking Commands Only:** Never run indefinite foreground processes (such as dev servers, file watchers, or interactive prompts). Always pass non-interactive flags (e.g., `-y`, `--no-pager`, `--ci`) and strict timeouts to shell commands.
- **Keep Context Lean:** Do not dump entire large files into output. Read targeted line ranges and keep tool outputs concise to prevent context bloat and compaction stalls.
- **Complete the Objective:** Do not stop midway to summarize partial progress. Continue working until the full task is implemented and verified against the completion criteria.
