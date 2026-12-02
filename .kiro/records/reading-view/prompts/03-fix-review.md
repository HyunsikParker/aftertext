The test suite fails. A reviewer added two test files, tests/focus.test.js and tests/announce.test.js. They describe three defects in the reading-view work:

1. Focus never moves. src/ui.js calls .focus() on an h2 that has no tabindex, and pressing the Reading view button does not move focus at all.
2. The notice position in the announcement is wrong when a bulletin stores its notices in an order other than page order, because the position is taken from the stored order.
3. In the Teletext grid the announcement made by go() lost the subpage of a long notice, which requirement 1.5 keeps.

Do this:

1. Read tests/focus.test.js, tests/announce.test.js, src/reading.js, src/ui.js and requirements 1 and 2 in .kiro/specs/reading-view/requirements.md. The file .kiro/test-status.txt is older than the new tests; your first write refreshes it.
2. Make every test pass by changing src/reading.js and src/ui.js only. Do not change any file in tests/. Do not weaken a test.
   - src/reading.js stays free of document and window.
   - In src/ui.js, focus moves to the heading only after something the reader did in Reading view: in go(), in step() and when the Reading view button is pressed. Never on first load, never in the editor. Remove an import that is no longer used.
3. A hook runs npm test after each write. Read .kiro/test-status.txt after your last write and repeat until its first line starts with PASS.
4. Then, in .kiro/specs/reading-view/tasks.md, add before the section "Checks for a person": `- [x] 7. Fix focus, notice position and Teletext subpage found in review`, with three plain sub-bullets saying what changed and a last bullet `_Requirements: 1.1, 1.5, 2.1, 2.2, 2.3_`. If the focus table in design.md no longer matches the code, correct those rows.
5. End your reply with the files you changed, the first line of .kiro/test-status.txt and the checks a person must do in a browser. Do not say that such a check passed.
