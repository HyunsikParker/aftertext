#!/usr/bin/env python3
"""Report exact retained Kiro output in UTF-8 files under src/.

Both references are kept in this repository and are the defaults:

  .kiro/records/first-build/validator-stdout.txt
      Kiro CLI stdout of 2026-11-01 UTC.
  .kiro/records/reading-view/patches/after-03-fix-review-try1.patch
      Working tree after task 7 on 2026-11-16 UTC, as a diff against the
      commit before the run.

The validator reference is the JavaScript fence in the recorded CLI stdout.
The Reading view reference is the new side of the final cumulative task 7
patch, by file. Added lines are candidates; hunk context only anchors the
comparison. Deleted lines and earlier, superseded snapshots do not count.

Split into byte lines retaining their terminators. Omit lines whose UTF-8
text is whitespace-only (including empty lines). In each file, count only
candidate lines in difflib.SequenceMatcher matching blocks (autojunk=False).
Equality is exact, including indentation and line endings. Both byte counts
sum the original lengths of these non-blank lines, including terminators.
Each current line can count once. Files without a same-path reference have
zero matches. This measures retained text, not development effort or all Kiro
work; files outside src/ are out of scope.
"""

import argparse
import hashlib
import os
from difflib import SequenceMatcher
from pathlib import Path


def validator_lines(stdout):
    lines = stdout.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line.strip() == b"```javascript")
    end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == b"```")
    return [(line, True) for line in lines[start + 1:end]]


def patch_postimages(patch):
    """Read new-side lines; flag additions separately from hunk context."""
    sources = {}
    rows = None
    in_hunk = False
    last_on_new_side = False
    for line in patch.splitlines(keepends=True):
        if line.startswith(b"diff --git "):
            rows = None
            in_hunk = False
        elif not in_hunk and line.startswith(b"+++ b/src/"):
            path = line[6:].rstrip(b"\r\n").decode("utf-8")
            rows = sources.setdefault(path, [])
        elif rows is not None and line.startswith(b"@@ "):
            in_hunk = True
            last_on_new_side = False
        elif rows is not None and in_hunk:
            if line[:1] in (b" ", b"+"):
                rows.append((line[1:], line[:1] == b"+"))
                last_on_new_side = True
            elif line.startswith(b"\\ No newline at end of file") and last_on_new_side:
                content, added = rows[-1]
                rows[-1] = (content.removesuffix(b"\n"), added)
                last_on_new_side = False
            else:
                last_on_new_side = False
    return sources


def is_nonblank(line):
    return bool(line.decode("utf-8").strip())


def matched_lines(reference, current):
    rows = [(line, added) for line, added in reference if is_nonblank(line)]
    matcher = SequenceMatcher(a=[line for line, _ in rows], b=current, autojunk=False)
    matched = []
    for start, _, size in matcher.get_matching_blocks():
        matched.extend(line for line, added in rows[start:start + size] if added)
    return matched


def count_cell(matched, total):
    share = f"{matched / total:.2%}" if total else "—"
    return f"{matched:,} / {total:,} ({share})"


def main():
    repo = Path(__file__).resolve().parents[1]
    validator_default = repo / ".kiro/records/first-build/validator-stdout.txt"
    patch_default = (
        repo / ".kiro/records/reading-view/patches/after-03-fix-review-try1.patch"
    )
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--validator-stdout", type=Path, default=validator_default)
    parser.add_argument("--reading-view-patch", type=Path, default=patch_default)
    args = parser.parse_args()

    stdout = args.validator_stdout.read_bytes()
    patch = args.reading_view_patch.read_bytes()
    references = patch_postimages(patch)
    for required in ("src/reading.js", "src/ui.js"):
        if not any(added and is_nonblank(line) for line, added in references.get(required, [])):
            parser.error(f"the Reading view patch has no additions for {required}")
    references["src/validate.js"] = validator_lines(stdout)
    hashes = [
        (args.validator_stdout, hashlib.sha256(stdout).hexdigest()),
        (args.reading_view_patch, hashlib.sha256(patch).hexdigest()),
    ]
    counts = []

    print("# Kiro share in `src/`")
    print("\nReproduce from the repository root: `python3 tools/kiro_share.py`.")
    print("\nThe validator reference is the JavaScript fence in the November 1 CLI stdout. "
          "The Reading view reference is the final November 16 task 7 patch: only added "
          "lines for each `src/` file count; context lines only anchor the comparison.")
    print("\nNon-blank byte lines are compared exactly with `difflib.SequenceMatcher` "
          "matching blocks (`autojunk=False`). Indentation and line endings are kept "
          "and counted in both byte columns. No current line is counted twice.")
    print("\nThis is a measure of retained source text. Specs, tests, hooks and "
          "the service worker are outside `src/` and are not included.")
    print("\n| File | Recorded reference | Matched / non-blank lines | Matched / non-blank line bytes |")
    print("|---|---|---:|---:|")
    for path in sorted((repo / "src").rglob("*")):
        if not path.is_file():
            continue
        name = path.relative_to(repo).as_posix()
        data = path.read_bytes()
        current = [line for line in data.splitlines(keepends=True) if is_nonblank(line)]
        matched = matched_lines(references.get(name, []), current)
        matched_bytes, current_bytes = sum(map(len, matched)), sum(map(len, current))
        counts.append((len(matched), len(current), matched_bytes, current_bytes))
        hashes.append((path, hashlib.sha256(data).hexdigest()))
        if name == "src/validate.js":
            label = "Validator stdout"
        else:
            label = "Reading view patch" if name in references else "None"
        print(f"| `{name}` | {label} | {count_cell(len(matched), len(current))} | "
              f"{count_cell(matched_bytes, current_bytes)} |")

    matched, total, matched_bytes, total_bytes = map(sum, zip(*counts))
    print(f"| **Total** | | **{count_cell(matched, total)}** | "
          f"**{count_cell(matched_bytes, total_bytes)}** |")
    print("\n## SHA-256 of measured files and evidence\n")
    for path, digest in hashes:
        print(f"- `{digest}` — `{os.path.relpath(path, repo)}`")


if __name__ == "__main__":
    main()
