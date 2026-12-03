# Aftertext

Aftertext brings back teletext as a community bulletin. Every notice has a three-digit page number, the whole bulletin is one small file, and a saved copy opens offline in a browser.

It is for volunteers who put out notices for a community hall, a reading room or a neighbourhood group, and for readers who want to keep a timetable or an event notice with them. Telling someone "the reading-room hours are on 301" is enough for them to find it.

- **Try it:** https://hyunsikparker.github.io/aftertext/
- **Demo video (2 min 16 s):** https://youtu.be/0LwlUx1FWf4 ([transcript](media/TRANSCRIPT.md))
- **Kiroween 2026, Resurrection category.** [How Kiro was used](#how-kiro-was-used) says which parts Kiro wrote, and the [`.kiro`](.kiro/) folder holds the specs, steering, agents, hook and records.

![Page 301, a fictional reading-room timetable, in the 40-column Teletext view beside the contents and keypad](media/screens/teletext-301.png)

## What it does

- **Numbered pages.** Open a notice from the contents, with the on-screen keypad or by typing its number. Long notices continue across subpages.
- **Reading view.** The same notice as ordinary wrapped text, and the default on a narrow phone. It works from the keyboard alone: it moves focus to the heading of each notice it opens and reports the page, title and position in a status line.
- **An editor with a live preview.** Authors see each 40-column subpage as they type, with the size of the file an export would produce.
- **One file.** Export downloads the bulletin as JSON. Another person opens that file in Aftertext. The app sends it nowhere.
- **Offline.** After the first successful load, a service worker keeps the app available without a connection. Every copy shows its issue date and age.

A bulletin holds up to 32 notices and 256,000 bytes. There are no accounts, no server-side publishing, no analytics and no runtime AI.

| Reading view after keyboard navigation | Editing, with the subpage preview |
|---|---|
| ![Reading view on page 202 with keyboard focus on the heading and the status line reporting notice 3 of 5](media/screens/reading-view-202.png) | ![An unsaved title edit on page 401 shown in the live preview of subpage 1 of 2](media/screens/editor-preview.png) |

At a width of 375 CSS pixels the app opens in Reading view: [screenshot](media/screens/phone-375.png).

The example bulletin is fictional. Its places, events and opening times are made up. Replace it with information you have checked and are entitled to share.

## Try the complete flow

1. Open a numbered notice from the contents, or type `201` outside a form field.
2. Press **Tab** to reach **Skip to bulletin**, then **Enter**. Press **Shift+Tab** to reach **Reading view**, then **Enter**. Use the arrow keys and **Home**; the focus outline and the status line follow.
3. Open **Edit bulletin**, change a notice and choose **Save bulletin**.
4. Choose **Export file**. The JSON file contains the bulletin's original text and issue date.
5. Open that file in another Aftertext browser session with **Open file**. To try an import without exporting first, use [`media/demo-bulletin.json`](media/demo-bulletin.json).
6. Wait for **App available offline on this device** before disconnecting. Reload the app and browse the saved bulletin.

## Run locally

Serve this directory with Python 3 (`npm start` runs the same command):

```sh
python3 -m http.server 4179 --bind 127.0.0.1
```

Open `http://127.0.0.1:4179/`. No package installation or build step is needed. A public deployment needs HTTPS for the service worker; localhost also supports it.

To run the pure-module tests, use Node.js 22 or later:

```sh
npm test
```

The browser checks use Python Playwright and Chrome. With those installed and the local server running:

```sh
python3 tests/browser_check.py
```

Set `CHROME_PATH` to the Chrome executable on your machine. Set `AFTERTEXT_URL` to test another deployment. Screenshots and results go into the ignored `artifacts/browser/` directory. The offline check clears Chrome's ordinary HTTP cache before reloading; the app must load from the service-worker cache.

## How Kiro was used

Kiro CLI, run headless, is the only Kiro product used here.

| Kiro feature | Where | What it did |
|---|---|---|
| Custom agents | [`.kiro/agents/`](.kiro/agents/) | [`spec`](.kiro/agents/spec.json) has no tools and wrote the first specification. [`spec-build`](.kiro/agents/spec-build.json) has file read and write only, with writes limited to listed paths, and no shell, so its headless sessions ran without trusting every tool. It did the Reading view work. |
| Spec-driven development | [`.kiro/specs/reading-view/`](.kiro/specs/reading-view/) | From a one-page [brief](.kiro/specs/reading-view/brief.md), `spec-build` wrote the [requirements](.kiro/specs/reading-view/requirements.md) (seven, with 31 acceptance criteria in EARS form), the [design](.kiro/specs/reading-view/design.md) and the [tasks](.kiro/specs/reading-view/tasks.md), then carried out six tasks and a review fix, one session each. |
| Steering | [`.kiro/steering/`](.kiro/steering/) | [`product.md`](.kiro/steering/product.md) says what the product is and what it must never claim. [`tech.md`](.kiro/steering/tech.md) fixes the stack, the limits, the accessibility rules and the test command, and bars the agent from reporting a check it cannot run. Both load through the agent's `resources`. |
| Agent hook | [`spec-build.json`](.kiro/agents/spec-build.json), [script](.kiro/scripts/test-after-write.sh) | A `postToolUse` hook on `fs_write` runs `npm test` after every write and saves the result to a file the agent reads. The [run record](.kiro/specs/reading-view/run-record.md#hook-runs) lists all 35 runs of November 16. |

Not used: the Kiro IDE, the interactive spec mode of the CLI, standalone hook files in `.kiro/hooks/`, MCP, property-based testing, Crew and powers.

### What Kiro wrote

- The [first specification](.kiro/specs/aftertext/kiro-spec.md), kept as Kiro returned it. The corrections adopted before any code was written are in [`decisions.md`](.kiro/specs/aftertext/decisions.md).
- The first input validator, which `src/validate.js` started from.
- For Reading view: the three spec files, `src/reading.js`, `tests/reading.test.js`, `tests/syntax.test.js`, and the changes to `src/ui.js` and `sw.js`.

The prompts and the outputs are in [`.kiro/records/`](.kiro/records/). To count how much of `src/` still matches them:

```sh
python3 tools/kiro_share.py
```

It reports 321 of 758 non-blank lines (42.35%), or 12,155 of 39,738 bytes on those lines (30.59%): 244 lines in `src/validate.js`, 52 in `src/reading.js` and 25 in `src/ui.js`. The count is of exact text still in the source. It does not measure effort, and specs, tests, hooks and the service worker are outside it.

### What we learned

- **Model choice.** On the first day, two requests through the CLI's automatic model choice returned nothing, one of them after eight minutes. The validator request with a model named on the command line came back in about a minute, so every later session named its model.
- **Task order.** The spec prompt asked for tasks ordered so that `npm test` passes after each one. Each task then took one session, and the longest ran two minutes.
- **Steering.** With `tech.md` loaded, the agent answered a smoke-test question about the test command and the notice limit without opening a file. Its rules held in what Kiro wrote: no dependency, no `innerHTML`, and a new cache name when a cached file was added.
- **Hook and tests.** The hook helped only once the tests covered the defects. The agent had no shell, so the hook's result file was its only view of the suite. Through the spec and the first six tasks the hook passed all 20 runs, and a review afterwards still found three defects: focus sent to a heading that could not take it, a wrong notice position when notices were stored out of page order, and a Teletext status line that had lost its subpage. Once eight failing tests described them, the hook showed Kiro a failing suite after each write, seven times, until all 24 tests passed. The [run record](.kiro/specs/reading-view/run-record.md) has the sessions and the fixes.

### Other tools

AI assistance is part of how Aftertext was built, documentation included, and Kiro did not write all of it.

- Codex reviewed the first specification, corrected syntax defects in the validator's URL helper and a whitespace-only input check, and wrote the first compiler, reader, editor and tests.
- Claude Code wrote the Reading view brief, `tech.md`, the `spec-build` agent file and the hook script. It reviewed Kiro's output and wrote the eight review tests and the run record.

Concept notes existed before the event opened. No code did. The first build and the first Kiro specification were made on November 2, 2026 (KST), and Reading view on November 16, both during the submission period.

## What stays on the device

The app stores the current bulletin and the reader's choice of Teletext or Reading view in local storage and caches its static files with a service worker. It has no accounts, analytics, runtime model calls or third-party network requests. Optional source links open only when the reader chooses them. Exporting creates a downloadable JSON file; Aftertext does not send it to anyone.

Offline access needs a successful first load. Clearing browser data removes the saved bulletin and app cache. If storage is unavailable, the app keeps the current session usable and asks the reader to export a copy. The file contains the full bulletin, including any personal information its author puts there.

## Text contract

Bulletins contain up to 32 notices and occupy at most 256,000 UTF-8 bytes. A notice has a unique page number from 101 to 899; page 100 is the index. Imported fields, dates, source URLs and text limits are validated before the existing bulletin is replaced.

The compiler preserves original strings, whitespace and Unicode. Source records reconstruct each title and body independently of layout padding. Grapheme clusters are kept intact. The grid uses a documented approximation for wide characters and emoji; font shaping can differ. Reading view retains the original text without a fixed column width. The app relies on current browser support for `Intl.Segmenter`, ES modules and service workers.

## Validation scope

The 24 Node tests cover validation, source reconstruction, 150 deterministic mixed-text cases, the status line, the focus rules and a syntax check of every source file. The six browser flows cover navigation, editing, an actual file download, import into a fresh browser context, a rejected import that leaves the saved copy alone, an offline reload with the ordinary HTTP cache cleared, and the 375-pixel layout. Chrome 156 on macOS was used for the first browser checks, Chrome 157 for the rerun on November 16, 2026 and Chrome 158 for the rerun on December 2, 2026.

Reading view was also checked from the keyboard alone in Chromium 156: the skip link, the focus target after each move, the visible focus outline, the text written to the status region, the accessibility tree, widths of 320 and 375 CSS pixels, and a reload with the local server stopped. No screen reader was run, so speech output is unverified. Other browser engines and physical devices have not been tested. These checks do not establish full accessibility conformance.

The app has not been tested with a community group. There are no claims of user adoption or competitive results.

## Repository layout

| Path | Contents |
|---|---|
| `index.html`, `styles.css`, `sw.js` | The app shell and the service worker |
| `src/` | `validate.js` (limits and file format), `core.js` (40-column compiler), `reading.js`, `ui.js`, `sample.js` (the fictional example) |
| `tests/` | 24 Node tests, and `browser_check.py` for the six browser flows |
| `.kiro/` | Agents, steering, specs, the hook script and the Kiro records |
| `tools/kiro_share.py` | The source measurement |
| `media/` | Screenshots, a sample export and the demo transcript |
| `submission/` | The text of the Devpost entry |

The source and fictional sample notices are available under the [MIT license](LICENSE). There are no runtime dependencies or third-party image, font or audio assets.
