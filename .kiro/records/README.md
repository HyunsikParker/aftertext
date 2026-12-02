# Kiro records

The prompts sent to Kiro CLI, what it returned and the session logs. Every file is a copy of the original. The one edit is noted under `sessions/`.

To recount how much of `src/` still matches these outputs, run `python3 tools/kiro_share.py` from the repository root.

## first-build/

Kiro CLI, headless, no tools. Times are UTC on 2026-11-01 (November 2 in Korea, where the project was built).

| File | What it is |
|---|---|
| `spec-prompt.md` | The request for the first specification, sent to the agent [`spec`](../agents/spec.json). The reply, finished at 15:27, is [`kiro-spec.md`](../specs/aftertext/kiro-spec.md), byte for byte. |
| `core-prompt.md` | A request for the compiler and its tests in one reply. With the CLI's automatic model choice it returned nothing in eight minutes, so no code came from it. |
| `validator-prompt.md` | A smaller request for the input validator alone. With the automatic model choice it also timed out. With a free-tier model named on the command line it returned in about a minute. |
| `validator-stdout.txt` | That reply, finished at 15:44. `src/validate.js` started from it. |

The corrections made to the specification before any code was written are in [`decisions.md`](../specs/aftertext/decisions.md).

## reading-view/

Kiro CLI 2.37.0, headless, agent [`spec-build`](../agents/spec-build.json), 2026-11-16 UTC. The [run record](../specs/reading-view/run-record.md) has the command line, the session times, the hook runs and who wrote what.

| File | What it is |
|---|---|
| `prompts/01-spec.md` | Asks for `requirements.md`, `design.md` and `tasks.md` from [`brief.md`](../specs/reading-view/brief.md). |
| `prompts/02-task.md` | Sent once for each of tasks 1 to 6, with `{N}` replaced by the task number. |
| `prompts/03-fix-review.md` | The review fix that became task 7. |
| `sessions/*.log` | One log per session: the command line, the prompt, then Kiro's output with its tool calls. The command line held local directory paths. They are replaced by `<repository root>` and `kiro-cli`; nothing else is changed. |
| `smoke/` | The check made on 2026-11-15 before the run. The prompt, which was not kept, asked for a two-line file with the test command and the notice limit, then for the first line of the hook's result. `session.log` shows two tool calls, creating `note.md` and reading the result, so `npm test` and `32` came from the steering files. `hook-failpath-test.log` is the hook's entry of 2026-11-16 for a deliberately failing test in a scratch copy of the repository. |
| `patches/after-00-setup.patch` | The working tree before Kiro wrote anything, as a diff against the commit before the run. Kiro wrote none of these files. |
| `patches/after-03-fix-review-try1.patch` | The working tree after task 7, against the same commit. Besides Kiro's output it contains the setup files and the two review test files, `tests/focus.test.js` and `tests/announce.test.js`. |

The prompts and logs name `.kiro/test-status.txt`. That is where the hook wrote its result on November 16. Since November 24 the hook writes to `artifacts/kiro-hook/`, which git ignores, so that no path under `.kiro/` is ignored.
