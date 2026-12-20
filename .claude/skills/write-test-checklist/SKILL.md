---
name: write-test-checklist
description: Write and run a test checklist for a product's release (Sentritec, iNeighbour, …) in products/<product>/qa/ — test cases from the release note and the URS or SRS, run in the live app, with the actual result, P or F, evidence and the defects found. Use for any QA or testing work on a release or a module, even one test case.
---

# Writing and running a test checklist

A test checklist proves, case by case, that a release does what its
requirements say. It covers one module (such as Users). The workbook holds one tab
per release tested, named after the release (such as `v26.12.9.1`), so each
release's results sit beside the last one's.

This skill is shared by every product. A product adds only its values in
`product.yml`: the live environment and demo organisation (`screenshots: live:`)
and its owner.

## Which product and release

Every task is for one product under `products/` and one release. If the task does
not name both, ask. Before anything else, read `products/<product>/product.yml`.
`owner:` names the person who settles open questions, and `screenshots: live:`
names the environment and the only organisation a test may use.

The **release note** for the release is the starting point. It is sent by email,
so ask the owner for it (pasted or as a file) if the task does not include it.
The release's name is the release note's version, letter for letter, and the
live repo's tag (`git -C <web repo> tag`) confirms it.

## The five principles

1. **Every test case traces to a requirement.** Its Req is a release note item,
   a URS ID or an SRS FR. A case with no requirement is not written; a requirement
   with no case is reported as not covered.
2. **Every expected result comes from the requirement, never from the screen.**
   Write the expected results before running the test. When the app differs from
   the requirement, the case fails, even if the app looks reasonable.
3. **Every result has evidence.** A P or an F names what was seen and the
   screenshot that shows it. A case not run is `not run` with the reason, never left blank.
4. **Leave the environment as you found it.** Tests use the demo organisation only,
   create their own data and remove it, and put back every setting they change.
5. **One check per case.** A case tests one behaviour, so an F points at one fault.

## Workflow

| Step | Do | Read first |
| --- | --- | --- |
| 0 | Before any change | `references/writing-rules.md`, `references/format-rules.md`, in full |
| 1 | **Collect the test basis**: the release note, the URS or SRS for each module it touches (`products/<product>/srs/`), and the live repo at the release's tag | |
| 2 | **Design the cases** and list each requirement against its case IDs | `references/methods/design-tests.md` |
| 3 | **Show the owner the plan** before running: the cases, and every case that touches something outside the demo data (see run-tests, "Ask first"). Run only what the owner approves | |
| 4 | **Run the cases** in the live app, recording the actual result, the result and the evidence for each | `references/methods/run-tests.md` |
| 5 | **Write the file** `products/<product>/qa/<module>/<release>.json`, then build the workbook: `python toolkit/qa/build_checklist.py products/<product>/qa/<module>` | `references/format-rules.md` |
| 6 | **Report**: the counts, each defect, the requirements not covered, and what was not tested | `references/methods/run-tests.md`, "Report" |

## Hand-over checklist

- Every requirement in the release note has at least one case, or is listed as not covered with the reason.
- Every case has a result from the list, and every P and F has an actual result and evidence.
- Every defect has a severity and the steps to reproduce it.
- The demo organisation's data and settings are as they were before the run.
- The workbook is rebuilt and its new tab is named after the release.

## Files

| File | What it is |
| --- | --- |
| `references/writing-rules.md` | How a test case is worded |
| `references/format-rules.md` | The JSON's fields, the workbook and where the files go |
| `references/methods/design-tests.md` | How to choose the cases from the requirements |
| `references/methods/run-tests.md` | How to run them in the live app, record evidence and report defects |
| `assets/template.json` | The release file a run starts from, with one example case |
| `assets/template.xlsx` | The blank workbook, for a tester who fills it in by hand. Rebuild: `python toolkit/qa/build_checklist.py --template .claude/skills/write-test-checklist/assets/template.xlsx` |
