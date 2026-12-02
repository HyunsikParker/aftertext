Read .kiro/specs/reading-view/brief.md first. Then read index.html, src/ui.js, styles.css, sw.js, src/validate.js, src/core.js, tests/holdout.test.js and README.md, so that the spec matches the code that exists.

Write a Kiro feature spec for the brief as three files in .kiro/specs/reading-view/:

1. requirements.md: an introduction, a short section "What exists today" taken from the code, then numbered requirements. Each requirement has a user story ("As a ..., I want ..., so that ...") and numbered acceptance criteria in EARS form (WHEN / IF / WHILE ..., THE SYSTEM SHALL ...). Cover every item under "Wanted" in the brief and the limits that stay. End with a list "Not covered".

2. design.md: overview; the files that change and why; the exported functions of the new pure module with inputs, outputs and examples; how src/ui.js uses them; a table of focus and announcement rules (trigger, focus target, message); error handling for storage failure; a test plan that says which acceptance criteria are covered by Node tests and which need a browser or a screen reader; decisions with reasons. If you choose not to do something the brief asks for, say so and why.

3. tasks.md: four to six top-level tasks. Each starts with a line of the exact form `- [ ] N. Title` (N is 1, 2, 3 ...), followed by indented plain bullets without checkboxes, ending with a bullet `_Requirements: 1.1, 2.3_`. Order the tasks so that `npm test` passes after each one: the pure module and its tests first, then the syntax-check test, then DOM wiring, then styles, then the service worker and the key list. Every task must be doable with file reads and writes only. Do not add tasks that need a browser, a shell or a person; put those checks in a final section "Checks for a person" that has no checkbox.

Rules: follow the steering documents. In this step write only the three spec files and do not change any other file. Do not claim that a test or check has been run. After writing the files, read .kiro/test-status.txt and end your reply with its first line and a three-line summary of the spec.
