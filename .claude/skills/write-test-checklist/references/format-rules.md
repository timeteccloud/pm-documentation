# Format rules

**Job:** the release file's fields, the workbook built from it, and where the files go.
**Read:** before writing a release file (workflow step 5).

## Where the files go

```
products/<product>/qa/
├── <module>.xlsx              built; never edit it by hand
└── <module>/
    ├── <release>.json         one per release tested, such as v26.12.9.1.json
    └── evidence/<release>/    the run's screenshots, TC-1.png, TC-2.png …
```

`<module>` is the module's name in kebab case, as its SRS names it (`users`,
`temporary-keys`). The release file is the source; the workbook is built from all
of the module's release files:

```
python toolkit/qa/build_checklist.py products/<product>/qa/<module>
```

A test run for a new release starts from a copy of the last release's file
(cases already written) or, for a module's first run, from
`assets/template.json`. Clear `actual`, `result`, `comments` and `evidence` in the
copy before running.

## The release file

| Field | What goes in it | Workbook |
| --- | --- | --- |
| `release` | The release note's version, letter for letter. The file is named after it | The tab's name |
| `release_note` | The release note and the items this module's cases cover | (kept in the file) |
| `requirement_document` | The URS or SRS and its version | Requirement document |
| `module` | The module, as its SRS names it | Module / feature |
| `environment_url` | The live environment's sign-in page, from `product.yml` | Environment URL |
| `test_account` | The role and the organisation, never a password | Test account |
| `tester` | Who ran the tests | Tester |
| `test_date` | The run's date, `YYYY-MM-DD` | Test date |
| `general_precondition` | What every case needs before it starts | General precondition |
| `cases` | The test cases, in run order | One row each |

Each case:

| Field | What goes in it | Column |
| --- | --- | --- |
| `id` | `TC-1`, `TC-2` … in order; a case keeps its ID in later releases | Test Case ID |
| `req` | The requirement it checks: `RN-3` (release note item 3), `URS-05` or `FR-3`; several joined with ` / ` | Req |
| `summary` | The behaviour checked, as one statement | Summary |
| `precondition` | What this case needs beyond the general precondition | Precondition |
| `steps` | A list, one action per item; numbered in the workbook | Steps |
| `expected` | A list, one result per step, in the same order | Expected result |
| `actual` | What happened: `As expected`, or what was seen instead | Actual result |
| `result` | `P`, `F`, `not actual`, `blocked` or `not run` | Results |
| `comments` | The defect, or the reason for `blocked`, `not run` or `not actual` | Comments |
| `evidence` | The screenshot, relative to the module's folder | Comments, after the text |

## Results

| Result | When |
| --- | --- |
| `P` | Every expected result was seen |
| `F` | At least one expected result was not seen. `comments` names the defect |
| `blocked` | The case could not run because of a fault elsewhere, such as an earlier F or a page that does not load. `comments` names it |
| `not run` | The case was not run on purpose: the owner did not approve it, or it needs something the run cannot reach (a device, a door, the mobile app). `comments` says which |
| `not actual` | The requirement no longer applies to this release. `comments` says what replaced it |

The Summary sheet's pass rate is P / (P + F + blocked): a blocked case counts against the release.
