## Inspiration

Aftertext is for volunteers who put out notices for community halls, reading rooms and neighbourhood groups. It is also for readers who want to keep a timetable or an event notice with them, including people whose connection is unreliable. A notice with a page number is easy to point to: “The reading-room hours are on 301.”

For the Resurrection category, we brought back teletext's 40-column grid, numbered pages and subpages in a browser. Broadcast teletext was written by the broadcaster. Here anyone can write a bulletin, and it travels as one small file. The bulletin bundled with the app is fictional.

## What it does

Open a notice from the contents, with the keypad, or by typing its three-digit page number. Long notices continue across subpages. Reading view shows the whole notice as wrapped text and opens by default on a narrow phone. The app remembers which view you choose. When you move between notices in Reading view, focus moves to the new heading and the status line gives the page, title and position.

The editor lets you see each subpage as you write. Save the bulletin on your device, or export it as a JSON file for someone else to open in Aftertext. After a successful first load, a service worker keeps the app available offline. Each copy shows its issue date. An author can send an updated file when a notice changes.

A bulletin can hold up to 32 notices and 256,000 bytes. The app needs no account, server-side publishing service or runtime AI.

## How we used Kiro

Kiro CLI, run headless, is the only Kiro product we used. Everything named here is in the repository's `.kiro` folder.

- **Custom agents.** `spec` has no tools. It wrote the first specification, which we kept as returned in `.kiro/specs/aftertext/`. `spec-build` has file read and write only, with writes limited to listed paths, and no shell, so its headless sessions ran without trusting every tool.
- **Spec-driven development.** On November 16, from a one-page brief, `spec-build` wrote the Reading view requirements (seven, with 31 acceptance criteria in EARS form), the design and the tasks. It then carried out six tasks and a review fix, one session each, and wrote `src/reading.js`, its first tests and the changes to the reader UI and service worker.
- **Steering.** `product.md` and `tech.md` load through the agent's resources. They set what the product must never claim, the 32-notice and 256,000-byte limits, the accessibility rules and the test command. They also bar the agent from reporting a check it cannot run; its tasks file ends with the browser, keyboard and screen-reader checks left for a person.
- **Agent hook.** A `postToolUse` hook on the write tool ran `npm test` after every write and saved the result for the agent to read. It ran 35 times on November 16. The original log is `.kiro/specs/reading-view/hook-runs.log`.

Kiro also generated the first input validator. In the current `src/`, 321 of 758 non-blank lines (42.35%) match recorded Kiro output; by size, that is 12,155 of the 39,738 bytes on non-blank lines (30.59%). That covers 244 lines of `validate.js`, all 52 non-blank lines of `reading.js` and 25 lines of `ui.js`. The count compares exact text with the validator output and the Reading view patch; patch context, tests, specs, hooks and the service worker are excluded. The prompts, session logs and outputs are in `.kiro/records/`, and `python3 tools/kiro_share.py` repeats the count from a clone.

### What we learned

On the first day, two requests through the CLI's automatic model choice returned nothing, one of them after eight minutes. The validator request with a model named on the command line came back in about a minute, so every later session named its model.

The hook helped only once the tests covered the defects. The agent had no shell, so the hook's result file was its only view of the suite. Through the spec and the first six tasks the hook passed all 20 runs, and a review afterwards still found three defects: the heading could not take focus, the position could be wrong when notices were stored out of order, and the Teletext status line dropped the subpage. Once eight review tests described them, the hook showed Kiro a failing suite after each write, seven times, before the suite reached 24 of 24.

The spec gave that review something to check against. Each defect broke a numbered requirement, and the fix became task 7 in the same tasks file. In the first build Kiro answered in single replies, and we had only the reply to review.

### Other tools

Codex reviewed the first specification, revised the validator and built the first compiler, reader, editor and tests. That review added an app-shell cache and separated the original text from the padding used to draw the grid. Claude Code wrote the Reading view brief, the engineering steering file, the agent configuration and the hook script, reviewed Kiro's output and added the eight review tests. We did not use the Kiro IDE, interactive spec mode, MCP, property-based testing, Crew or powers.

The concept notes predate the event. The application and both Kiro specifications were made during the submission period, and no earlier code was used.

## Challenges and checks

The 40-column grid keeps grapheme clusters intact and records the source text separately so padding does not change the original. Character widths in the grid are an approximation. Reading view lets the browser wrap the original text.

The 24 Node tests cover validation, source reconstruction, 150 deterministic mixed-text cases, status text, focus rules and JavaScript syntax. Six browser checks cover navigation, editing, actual file export and import, a rejected import, offline reload with the ordinary HTTP cache cleared, and the 375-pixel layout. In Chromium we also checked the Reading view keyboard path, focus, status text, the accessibility tree and 320- and 375-pixel layouts. Chromium is the only engine checked. We have not run a screen reader or tested the app with a community group.

The demo video was recorded on November 24 with synthetic narration. It shows actual browser interactions, including the Reading view keyboard path and a reload with the network switched off, followed by the Kiro spec and hook records from the repository.

## Testing instructions

1. Open the app in a fresh desktop browser session. Press **Tab** to reach **Skip to bulletin** and **Enter** to move focus into the reader. Press **Shift+Tab** to reach **Reading view**, then **Enter**. The heading of the current page takes focus.
2. Press **Right Arrow** and **Left Arrow**. Check that the focus outline moves to the new heading and the status text changes. Press **Home** to return to page 100, or type **201** outside a form field to open the book-swap notice.
3. Choose **Edit bulletin**, change a notice and choose **Save bulletin**. Select **Export file**. In a fresh browser session, choose **Open file** and select the exported JSON.
4. Once the app says **App available offline on this device**, disconnect and reload. Open a notice from the imported bulletin.

## What comes next

We would like to try the file handoff with bulletin editors and readers, and check the reader with screen readers and in other browser engines.
