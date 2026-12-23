---
name: write-release-email
description: Write or edit the client email for a LIVE release of a product (Sentritec, iNeighbour, …): choose which changes clients see and word each one, in products/<product>/release-notes/client/<version>.json. Use when a release goes LIVE, or for any change to a release's client email, even one word.
---

# Writing a release's client email

When a version goes LIVE, its clients get an email listing what changed for them. The
facts about each change are the developers': their release notes data (its format:
`products/<product>/release-notes/data-format.md`). The email is ours: which changes
clients see, and how each one is worded.

The email is one file per release, `products/<product>/release-notes/client/<version>.json`,
started from `assets/template.json`. It holds only the client line of each change that
clients see. The builder (`toolkit/release-notes/build_release_notes.py`) puts the lines
into the email, under New features or Fixes and improvements, and adds the subject,
opening and closing, which are the same for every release.

## Which product

Every task is for one product under `products/`. If the task does not name it, ask. Read
`products/<product>/product.yml` first: `release_notes: data:` is where the data is,
`sources:` and `branches:` name the live repos to check a change against, and `owner:` is
the person who approves the email.

## The five principles

1. **Every line has a source.** What a line says comes from the change's data and, where the
   data is unclear, from its commits and code. A screen, report or button is named as the
   product spells it.
2. **Only what a client notices.** A change goes in when a client sees it or it changes what
   they can do. Internal work never goes in.
3. **One sentence per change, from the client's side**: what they can do now, or what now
   works as it should.
4. **Keep the size honest.** The email says what changed, in proportion. A small fix never
   reads as a big release.
5. **The owner approves.** Claude drafts; the owner decides what clients read and sends the
   email.

## Workflow

| Step | Do | Read first |
| --- | --- | --- |
| 0 | Before any change, even one word | `references/writing-rules.md`, in full |
| 1 | **Name the release** (the version, such as `26.12.13.1`) and read its data: `live/<version>/meta.json` under the data address. A release whose data has no `items` cannot have an email yet: tell the owner and stop | |
| 2 | **Understand each change.** Read its `title`, `summary`, `kind` and `prs`. Where they do not say what a client sees, read the PR's commits in the live repo (`git log` between the PR's merge commit's parents) and the screens it touches. Note each screen's name as the code spells it | |
| 3 | **Choose** the changes clients see, by "Choosing changes" in the writing rules. Keep a short reason for each one left out | `references/writing-rules.md` |
| 4 | **Write** `products/<product>/release-notes/client/<version>.json` from `assets/template.json`: one line per chosen change, keyed by its `id` exactly as the data spells it. An existing file is the owner's: change only what the task asks | |
| 5 | **Build:** `python toolkit/release-notes/build_release_notes.py products/<product>` (add `--data <folder>` when the data is not at the product's address). Fix every error it reports | |
| 6 | **Check, then hand over** (below) | |

## Before you hand over

Read the email on the release's page (Client email) as a client who knows the product but
not the code:

- Every line is one sentence that says what the client can do now or what now works, and
  names screens as the product does.
- No ticket, PR, branch, person or internal name appears.
- Every change a client would notice is in, and no internal change is.
- The email reads in proportion to the release: one small fix reads as one small fix.

Then reply with the email's text as the page shows it, the changes **left out** and why,
and **open questions** for the owner: anything the data and the code could not settle.
Do not send the email; the owner sends it.

A correction from the owner is a lesson: "Updating these rules" in
`references/writing-rules.md` says where it goes.

## Files

| File | Job |
| --- | --- |
| `references/writing-rules.md` | Which changes go in, and how a client line is worded |
| `assets/template.json` | The file a release's client email starts from |
