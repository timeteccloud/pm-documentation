# SRS code

The code every product's SRS generators build with. The writing rules, the
methods and the generator to copy are in the `write-srs` skill
(`.claude/skills/write-srs/`); each product's own values are in its
`house-style/srs.md`.

| File | What it is |
| --- | --- |
| `srs_engine.py` | The swimlane diagram engine. A generator ends with `srs_engine.build(globals())`. |
| `srs_page.py` | The page shell every draft SRS shares. |
| `srs_style.py` | The style gate: stops a generator writing the page while a banned word from the product's house style is in it. |
| `last_updated.py` | Fills in the byline's Last Updated date and time. |
| `changelog.py` | The revision history of a confirmed SRS. |
| `build_skill_zip.py` | Builds `write-srs-skill.zip` for another Claude account. |

## Writing an SRS

```bash
cp .claude/skills/write-srs/assets/gen_srs_template.py products/<product>/srs/gen_users_srs.py
cd products/<product>/srs
python3 gen_users_srs.py users-srs.html            # screenshots read from ui/
python3 gen_users_srs.py users-srs.html --inline   # one self-contained file to send
```

No dependencies. Python 3.8+. Fill in the DOCUMENT CONTENT block at the top of the
copy; nothing below "PAGE" needs editing. Read the writing rules and the product's
house style first. Sections you leave empty are skipped.

Sentritec's `products/sentritec/srs/org-admin-dashboard-srs.html`,
`org-admin-users-srs.html` and `org-admin-admins-roles-srs.html` are the worked
examples, with their generators beside them. Their screenshots live in `ui/`.

**Edit the generator, never the generated HTML** — otherwise the next run overwrites
your changes.

## Revision history of a confirmed SRS

`changelog.py` logs every change to a confirmed SRS; the log is
`changelog/<page>.json` beside the page, committed with the page. In this repo,
confirmed and the version come from the product's `index.html`; elsewhere, from
`--confirmed <version>`.

- After a change, re-run with `--note "..."` (or `--note "BR-05: ..."` per part).
- The first run after a document is confirmed takes `--baseline`. A missing log
  otherwise stops the generator, so history is never lost silently.
- `python new_version.py <page>.html v0.3` in the product's `srs/` folder starts a
  new version: archives the page, updates `index.html` and regenerates, which
  clears the highlights.

## House rules baked into the shell

The draft SRSs and the template share one page shell, `srs_page.py`, with the
diagram engine in `srs_engine.py`. A generator holds its document content only.
Change the shell here, then re-run every draft generator. The confirmed SRSs still
carry their own copy of the shell and move to the shared one when they are next
revised.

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

```bash
python toolkit/srs/build_skill_zip.py products/<product>
```

writes `write-srs-skill.zip` in the current folder. It holds `SKILL.md`,
`references/` (with the product's house style as `references/house-style.md`),
`assets/` and `scripts/` (this folder's code), and the generator runs on its own
outside this repo. Another team replaces `references/house-style.md` with its own
values. Install the folder as a skill where that account keeps skills on disk, or
attach the files to the chat and say "write the SRS for *module* using this
generator". The zip is not committed: build it again when it is needed.
