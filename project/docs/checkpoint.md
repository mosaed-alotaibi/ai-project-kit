# Optional checkpoint

Run the commands below from the copied project root with Python 3.9 or newer. Use your saved starting revision in place of COMMIT. The script reads files beside itself. It needs no packages, network access, or Git repository for an initial structural check.

```sh
python3 checkpoint.py
python3 checkpoint.py --base COMMIT
python3 -m unittest discover -s tests
```

Each run prints one concise result and returns zero for PASS or EMPTY, or one for a failed check. PASS reports the number of goals, challenges, products, and acceptance checks, including checked and open counts. EMPTY means all four tracking files contain no second-level headings or acceptance rows. EMPTY performs no verification and cannot pass closeout.

## Tracking format

All four files must exist and use UTF-8. IDs use a letter followed by a positive integer without leading zeros. Goal, challenge, and product IDs must be unique within their file. Acceptance IDs must be unique within their challenge. Titles and check descriptions must be nonempty and cannot contain pipe characters.

GOALS.md uses headings like `## G1 | Title`.

docs/ROADMAP.md uses headings like `## C1 | G1 | active | Title`. The allowed states are planned, active, blocked, and complete. Every challenge references an existing goal and has at least one acceptance check.

```markdown
- [ ] A1 | Observable check | -
- [x] A2 | Observable check | records/example.txt
```

Write each check flush left using the exact markers above. Checked rows require one existing nonempty local file relative to the project root. Spaces in paths are supported. Absolute paths, parent traversal, backslashes, colons, remote URLs, and symlinks escaping the project are rejected. Unchecked rows use `-` for evidence. A completed challenge requires every check to be checked. Checking every row does not change the challenge state.

docs/PRODUCTS.md uses headings like `## P1 | C1, C2 | proposed | Title`. The allowed states are proposed, active, maintained, and retired. Every listed challenge must exist and cannot appear twice in the same product.

PROGRESS.md places the newest handoff first under `## YYYY-MM-DD | Title`, with a valid calendar date. Each required field has a nonempty value on its own line.

```markdown
**Scope** G1 C1 P1
**Baseline** Starting state
**Acceptance** Checks performed
**Result** Observed outcome
**Evidence** records/example.txt
**Next** Next action
**Scope change** Explanation when required
```

Scope lists exactly one existing goal, challenge, and product separated by whitespace, without duplicates. The challenge must reference that goal and the product must reference that challenge. The other values are free text. Scope change is optional unless Git comparison detects one of the changes below. Duplicate fields fail. Only the first handoff block is validated. Other prose is ignored, and this is a line-based convention rather than a general Markdown parser.

## Git closeout

The base must resolve to a local Git commit. Closeout reads the four tracking files at that commit, including when the project is in a repository subfolder. Missing files or a malformed baseline fail. An empty baseline permits the first populated handoff. Otherwise the newest handoff must differ from the baseline.

A nonempty Scope change explanation is required when an existing goal, challenge, product, or acceptance check disappears, a challenge changes goals, a product changes its challenge list, a completed challenge or retired product reopens, a checked acceptance row becomes unchecked, or acceptance text changes. Moving a check between challenges counts as removal. Adding any goal, challenge, product, or check also requires an explanation when the baseline is populated. Comparison uses stored text, so reordering a product's challenge list also requires an explanation.

This check verifies structure only. It does not run tests, judge evidence contents, verify claims, validate free-text progress references, enforce chronological ordering, or prove that changed handoff text describes the work. It reads current evidence files and does not require them to be tracked by Git. It compares tracking records only, not implementation changes. A nonempty explanation satisfies the mechanical rule without establishing its quality. Historical evidence files are not rechecked. These limits leave substantive review with the people doing the work.
