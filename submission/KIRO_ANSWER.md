Kiro CLI, run headless, is the only Kiro product used.

Custom agents: spec (no tools) wrote the first specification. spec-build (file read and write only, write paths limited in the agent file, no shell) did the Reading view work on November 16.

Specs: from a one-page brief, spec-build wrote requirements.md (seven requirements, 31 acceptance criteria in EARS form), design.md and tasks.md, then completed six implementation tasks and a review fix, one session each.

Steering: product.md and tech.md, loaded through the agent's resources.

Hook: postToolUse on fs_write ran npm test after every write and saved the result for the agent to read. It ran 35 times, including seven failures during the fix before the suite reached 24/24. See .kiro/specs/reading-view/hook-runs.log.

Kiro generated the first validator, reading.js and the Reading view changes to ui.js. In src/, 321 of 758 non-blank lines (by size, 12,155 of the 39,738 bytes on non-blank lines) match recorded Kiro output: 244 validator lines, 52 in reading.js and 25 in ui.js. The prompts, session logs and outputs are in .kiro/records/, and python3 tools/kiro_share.py repeats the count.

Other tools: Codex reviewed the original spec, revised the validator and built the first app. Claude Code wrote the Reading view brief, the engineering steering file, the agent and the hook, and added eight review tests for the fix. Not used: the Kiro IDE, interactive spec mode, MCP, PBT, Crew and powers.
