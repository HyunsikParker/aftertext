# Demo video transcript

The demo is at https://youtu.be/0LwlUx1FWf4 and runs 2 minutes 16 seconds. It was recorded on November 24, 2026 from actual browser interactions with the app. The narration is a synthetic voice and there is no music. The captions burned into the video carry the same words. Times are when each line starts.

**Open a notice by number**

- 0:00 Aftertext is for people who put out local notices and readers who want an offline copy.
- 0:05 Each notice has a page number. In Teletext view, type three, zero, one to open the reading room hours. This is a fictional bulletin.

**Reading view from the keyboard**

- 0:17 In a fresh session, press Tab to reach Skip to bulletin. Press Enter to put focus inside the bulletin.
- 0:24 Press Shift plus Tab to reach Reading view. Press Enter again. Focus moves to the notice heading.
- 0:31 Right Arrow opens the next notice. Left Arrow goes back. The status line gives the page, title and position. The focus outline moves with the heading.
- 0:42 Home takes me back to the index. On a narrow phone, Reading view opens by default and wraps the notice to fit the screen.

**Edit, hand off and reload offline**

- 0:51 I'll change the title of the book swap notice and add a line about where to leave books. The preview updates as I type.
- 0:59 The notice is too long for one Teletext page. Next shows the second subpage, including the line I added.
- 1:07 Save bulletin keeps the edit on this device. Export file gives me one file with the whole bulletin, ready for someone else to open.
- 1:16 In a fresh session, I choose Open file and select that copy. The edited title and the added line are still there.
- 1:24 The app says it's available offline. I clear the browser cache, switch this session offline and reload. The imported bulletin still opens, with the edit intact.

**Kiro's development record**

- 1:35 Kiro wrote the first specification and input validator. For Reading view, Kiro wrote these requirements, the design and the tasks, then implemented the changes.
- 1:48 We added tests for three problems found in review. The write hook logged seven failed runs in a row before all twenty-four tests passed.
- 1:57 In the source folder, about forty-two percent of the nonblank lines match recorded Kiro output.

**Try it**

- 2:04 Try a numbered notice, then export a bulletin and reopen it offline. The site and the source repository are linked in the description.

The phone layout in the video is a 375 CSS-pixel browser viewport, not a physical phone. The hook entries shown are lines 21 to 28 of [`.kiro/specs/reading-view/hook-runs.log`](../.kiro/specs/reading-view/hook-runs.log).
