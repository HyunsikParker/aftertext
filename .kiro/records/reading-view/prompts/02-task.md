Implement task {N} of .kiro/specs/reading-view/tasks.md, and only that task.

1. Read .kiro/test-status.txt. If its first line starts with FAIL, fix that cause first.
2. Read .kiro/specs/reading-view/requirements.md, design.md and tasks.md, then the source files that task {N} touches.
3. Make the change. Add or extend tests in tests/ for every piece of pure logic you add. Leave the existing tests as they are unless design.md says otherwise.
4. A hook runs `npm test` after each write. Read .kiro/test-status.txt after your last write. If its first line starts with FAIL, fix the cause and read it again; repeat until it starts with PASS. Do not weaken or delete a test to get a pass.
5. When the first line starts with PASS, tick the task in tasks.md by changing `- [ ] {N}.` to `- [x] {N}.` and change nothing else in that file. If you cannot finish, leave it unticked and add one indented bullet under it that starts with `Blocked:` and says why.
6. End your reply with: the files you changed, the first line of .kiro/test-status.txt, and what a person must check in a browser or with a screen reader for this task. Do not say that such a check passed.
