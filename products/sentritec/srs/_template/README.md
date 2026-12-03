# SRS template

| File | What it is |
| --- | --- |
| `toolkit/srs/rules/` | **The writing rules and methods — the only copy**, shared by every product. Not in this folder. |
| `references/house-style.md` | Sentritec's values for those rules: persona, reference FR, UI verbs, banned words, notation, document status. Another team replaces this file. |
| `SKILL.md` | The skill's instructions, for the zip. |
| `gen_srs_template.py` | The generator. Copy it per module. |
| `srs-template-preview.html` | What the unfilled template produces. |
| `build_skill_zip.py` | Rebuilds `writing-srs-skill.zip` from the files in this folder and the shared rules and shell in `toolkit/srs/`. |
| `writing-srs-skill.zip` | The generator, the rules and a SKILL.md — for another Claude account. |
| `README.md` | This file. |

## Writing an SRS

```bash
cp gen_srs_template.py ../gen_users_srs.py
cd ..
python3 gen_users_srs.py users-srs.html            # screenshots read from ui/
python3 gen_users_srs.py users-srs.html --inline   # one self-contained file to send
```

No dependencies. Python 3.8+. Fill in the DOCUMENT CONTENT block at the top of the
copy; nothing below "PAGE" needs editing. Read both files in `references/` first. Sections
you leave empty are skipped.

`../org-admin-dashboard-srs.html`, `../org-admin-users-srs.html` and
`../org-admin-admins-roles-srs.html` are the worked examples, with their generators
beside them. Screenshots for all three live in `../ui/`.

**Edit the generator, never the generated HTML** — otherwise the next run overwrites
your changes.

## Revision history of a confirmed SRS

`toolkit/srs/changelog.py` logs every change to a confirmed SRS; the log is
`../changelog/<page>.json`, committed with the page. In this repo, confirmed and the
version come from `docs/index.html`; elsewhere, from `--confirmed <version>`.

- After a change, re-run with `--note "..."` (or `--note "BR-05: ..."` per part).
- The first run after a document is confirmed takes `--baseline`. A missing log
  otherwise stops the generator, so history is never lost silently.
- `python ../new_version.py <page>.html v0.3` starts a new version: archives the
  page, updates `docs/index.html` and regenerates, which clears the highlights.

## Writing style

Every writing rule is in [`toolkit/srs/rules/writing-rules.md`](../../../../toolkit/srs/rules/writing-rules.md), and
Sentritec's own values are in [`references/house-style.md`](references/house-style.md).
This README repeats none of them, so there is one copy to keep up to date. The style
gate reads its banned words from `house-style.md`.

## House rules baked into the shell

The draft SRSs and the template share one page shell: `toolkit/srs/srs_page.py`, with
the diagram engine in `toolkit/srs/srs_engine.py`. A generator holds its document
content only and ends with `srs_engine.build(globals())`. Change the shell there, then
re-run every draft generator. The confirmed SRSs still carry their own copy of the
shell and move to the shared one when they are next revised.

- A note for developers (`<blockquote class="dev-note">`) and a note for every
  reader (`<blockquote class="reader-note">`) share one quote style (left bar, grey
  background); the CSS is in the shell. The wording rule is in `writing-rules.md`.
- Masthead title on one line, 22.5px in every document — the size the longest title
  (ST220926-3) needs. A script shrinks it further if a future title is longer.
- Figures, screenshots and their captions centred. A lone half-width screenshot spans
  both columns, centred, capped at 560px.
- A4-proportioned sheets, light theme only, glossary with a search box. There is no
  KIV badge: an unsettled point is written as ordinary prose, naming what is
  undecided and who settles it.
- A refresh keeps the reader's place: a script in the page saves the scroll position
  (`srs.scroll:<path>` in localStorage) and restores it on load, unless the URL has
  a `#` anchor. It is part of the shared shell.
- A pop-up screenshot (any shot not marked `wide`) is shown at its real on-screen
  size — its pixel width divided by the capture scale of 2 — never stretched to
  fill the column.

## Using it in another Claude account

Unzip `writing-srs-skill.zip`. It holds `SKILL.md`, `references/` and `scripts/` (the
generator, the shared shell and the style gate), and the generator runs on its own outside this repo.
Another team replaces `references/house-style.md` with its own persona, reference FR
and banned words, and keeps everything else. Install the folder as a skill where that account keeps skills on disk, or attach
the files to the chat and say "write the SRS for *module* using this generator".

After changing the rules, the generator or `SKILL.md`, run `python build_skill_zip.py`
here to refresh the zip.
