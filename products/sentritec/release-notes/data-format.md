# Release notes data format

The data the release notes script (`.github/scripts/release-notes.mjs` in
timeteccloud/sentritec) publishes on releases.sentritec.io, and what the PDT docs hub
reads from it. The hub builds its own Release Notes pages from these files, so the
script owns the facts about each change and the hub only displays them. The client
email is written on the PDT side and is not part of this data.

## Files

| File | Status | Holds |
| --- | --- | --- |
| `sit/<version>.json` | Exists; add `prs` | One SIT build |
| `live/<version>/meta.json` | Exists; add `items` | One LIVE release |
| `sit/index.json` | Add | Every SIT build's summary, newest first (the list `renderSitIndex` already gets) |
| `live/index.json` | Add | Every LIVE release's summary, newest first (the list `renderLiveIndex` already gets) |

The index files let the hub find the versions without reading the HTML pages. All files
are UTF-8 JSON; dates are `YYYY-MM-DD` in Asia/Kuala_Lumpur, as `today()` gives.

A value the script cannot find is `null`, never a guess. The hub shows it as "Not given".

## A SIT build: `sit/<version>.json`

| Field | Status | Value |
| --- | --- | --- |
| `version` | Exists | `"26.12.12.4"` |
| `date` | Exists | The date the notes were made |
| `count` | Exists | Number of PRs |
| `from` | Exists | The previous SIT build, or `null` |
| `services` | Add | The services this build rebuilt (the `--services` input), `[]` when not given |
| `prs` | Add | The PRs in this build, in merge order: the objects `renderSitPage` already receives |

## A change: each object in `prs`

| Field | Status | Value | Where the script gets it |
| --- | --- | --- | --- |
| `number` | Exists | `671` | `prDetails` |
| `url` | Exists | The PR's address | `prDetails` |
| `title` | Exists | The PR title as written, `"[TKT-182] bug(reports): show Unknown User"` | `prDetails` |
| `branch` | Exists | `"bug/tkt-182-show-unknown-user-not-raw-credential"` | `prDetails` |
| `author` | Exists | The account that opened the PR | `prDetails` |
| `ticket` | Exists | `"TKT-182"`, or `"PR #669"` when there is no ticket | `ticketOf` |
| `kind` | Exists | `new`, `fix`, `revert` or `internal` | `kindOf` |
| `summary` | Exists | The PR template's **In short:** line, `""` when not filled | `inShort` |
| `pic` | Add | The person who did the change: the PR's first assignee, else the author of its commits. A display name, such as `"Teo Tuan Yee"` | `d.assignees`; `git log` on the PR's commits |
| `migration` | Add | `true` when the PR changes a file under `Sentritec.Platform.Migrator/Migrations/` | The PR's changed files |
| `risk` | Add | `low`, `medium` or `high` from the template's **Risk:** line, else `null` | The PR body |
| `beforeAfter` | Add | The template's Before / After table: `[{ "before": "…", "after": "…" }]`, `[]` when empty | The PR body |
| `smokeTest` | Add | The template's **Smoke test on SIT** steps, one string per step, `[]` when empty | The PR body |

`migration` comes from the changed files, so it is right even when the PR template is
not filled in. The last three read the PR template, the same way `inShort` reads its
first line; PRs merged before the template existed (before #672) give `null` and `[]`.

## A LIVE release: `live/<version>/meta.json`

| Field | Status | Value |
| --- | --- | --- |
| `version`, `from`, `date`, `count` | Exist | As for a SIT build; `from` is the previous LIVE |
| `client`, `reviewed` | Exist | Keep as they are. The hub does not use them: the PDT side chooses what clients see |
| `items` | Add | One object per ticket: the items `renderLiveInternal` already receives |

Each object in `items`: `id` (the ticket), `kind`, `title`, `summary`, and `prs`, its PRs
as described under "A change".

## Example: SIT 26.12.12.4

The first four fields are what the script published for this build. The `prs` values come
from the two PRs' merge commits and commits. `summary`, `risk`, `beforeAfter` and
`smokeTest` are shown empty: both PRs were opened before the PR template was merged
(#672), so their descriptions most likely do not have those parts. The script fills in
whatever is really there.

```json
{
  "version": "26.12.12.4",
  "date": "2026-12-22",
  "count": 2,
  "from": "26.12.12.3",
  "services": [],
  "prs": [
    {
      "number": 669,
      "url": "https://github.com/timeteccloud/sentritec/pull/669",
      "title": "Merge tech-debt updates, add Multica handoff doc",
      "branch": "update-document",
      "author": "timetectty",
      "ticket": "PR #669",
      "kind": "internal",
      "summary": "",
      "pic": "Teo Tuan Yee",
      "migration": false,
      "risk": null,
      "beforeAfter": [],
      "smokeTest": []
    },
    {
      "number": 671,
      "url": "https://github.com/timeteccloud/sentritec/pull/671",
      "title": "[TKT-182] bug(reports): show Unknown User",
      "branch": "bug/tkt-182-show-unknown-user-not-raw-credential",
      "author": "timetectty",
      "ticket": "TKT-182",
      "kind": "fix",
      "summary": "",
      "pic": "Teo Tuan Yee",
      "migration": false,
      "risk": null,
      "beforeAfter": [],
      "smokeTest": []
    }
  ]
}
```

A PR whose template is filled in would carry, for example:

```json
"summary": "The Access Events and Denied Access reports show Unknown User for a card or PIN that belongs to no user.",
"risk": "low",
"beforeAfter": [{ "before": "The Person column shows the card number or PIN.", "after": "It shows Unknown User." }],
"smokeTest": [
  "Badge in with a card that is not given to any user.",
  "As an org admin, open the Access Events report. Expect: the Person column shows Unknown User."
]
```

## Access

The hub's builder reads these files over HTTPS from releases.sentritec.io. While the
site is limited to staff, the builder needs the same access a staff member has: run it
from the office network, or give it the shared login.
