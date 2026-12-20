# The SRS generator

**Job:** how the page is built: the generator, the revision history of a
confirmed SRS, the diagrams and the notes. **Read:** before running or editing
a generator. The code is in `toolkit/srs/`.

## Build the page with the generator

Never hand-write the HTML.

```bash
cp .claude/skills/write-srs/assets/template.py products/<product>/srs/gen_<module>_srs.py
cd products/<product>/srs
python gen_<module>_srs.py <page>.html --inline   # screenshots read from ui/, embedded
```

- The product's `CLAUDE.md` names its pages (`org-admin-<module>-srs.html` for
  Sentritec).
- Fill in the DOCUMENT CONTENT block at the top of the copy; nothing below the
  "PAGE" marker needs editing. Sections left empty are skipped.
- Every later change edits the generator and re-runs it with the same output
  filename. Hand-editing the HTML means the next run silently throws the edit
  away.
- If a generator for this document already exists, edit that one, and only a
  draft SRS unless the task names a confirmed one.
- The style gate (`toolkit/srs/srs_style.py`) reads the banned words from the
  product's house style: the generator refuses to write the page while one is
  in the content. Fix the wording, never the gate.
- Concept figures go in `products/<product>/srs/_concept_figures.py`, using
  real demo-data names.

## Revision history of a confirmed SRS

Once a document is confirmed, every change to it is logged. In this repo, a
document is confirmed when it is not marked `draft: true` in the product's
`index.html`, and its version is `version:` there. Outside this repo, say that a
document is confirmed, and its version, on each run:

```bash
python gen_<module>_srs.py <module>-srs.html --inline --confirmed v0.1 --baseline   # first run after confirming
python gen_<module>_srs.py <module>-srs.html --inline --confirmed v0.1 --note "BR-05: ..."
```

- A run that changes the content stops and lists the changed parts until each has a
  note: `--note "<part>: ..."` for one part, or a note with no part name for the rest.
  How to word a note: "Revision notes" in `writing-rules.md`.
- The page gets a Revision history panel, and the changes in the current version are
  highlighted. Printed, the history is appendix A.
- The log is `changelog/<page>.json` beside the page. Keep it with the page and
  commit it with the page: losing it loses the history, and the generator stops
  rather than start a new one silently.
- If the generator says the revision log is missing, ask the person who asked for
  the change whether the document was only just confirmed. Run `--baseline` only
  if they say yes: it starts a new log.
- For a new version, pass the new `--confirmed` value; the highlights clear.

## Diagrams

Lanes are the actors (Admin, System, User, Door ...). Columns are the left-to-right
progress. Node kinds: `start` `step` `decision` `system` `email` `ok` `alt` `stop`.

```python
f = Flow(['Admin', 'System'], 6)          # lane names, number of columns
f.n('open', 0, 0, ['Open Users'], 'start')          # id, column, lane, [title, sub...], kind
f.n('rows', 1, 1, ['Rows gathered', 'sub-line'], 'system')
f.e('open', 'rows')                                  # plain arrow
f.e('open', 'rows', 'label', via='down', kind='alt') # labelled, dashed amber
svg = f.render('One sentence describing the figure for a screen reader.')
```

- **Keep the first line short**, about 24 characters. Only sub-lines wrap.
- **`via='down'` only when both nodes share a column.** Otherwise it draws a
  diagonal. Leave it off and the router draws an orthogonal dog-leg for a lane
  change.
- Two labelled edges leaving the same decision collide on the same elbow. Put one
  of them on `side='left'`.
- One screenful per figure. A path too long for one figure is two FRs.
- Declare the lanes in the order the work moves between them; re-ordering lanes
  usually fixes a tangled figure.
- `GRID_COLS = 7` keeps type the same size in every figure. Do not change it.

## Decision tables

A business rule whose result depends on two or more inputs is a decision table,
built with `dtable()` in the generator. How to write one:
`methods/rules-and-data.md`.

## Notes on the page

- Where the SRS states something the prototype does not do yet, a note for
  developers: `<blockquote class="dev-note"><b>Note for developers:</b> …</blockquote>`.
- A limit every reader must not miss, a note for readers:
  `<blockquote class="reader-note"><b>Note:</b> …</blockquote>`.
- Neither is a revision note. When they are written: `methods/behaviour.md`.
- A generator whose shell has no `blockquote.dev-note,blockquote.reader-note`
  CSS gets it copied in from `toolkit/srs/srs_page.py`.

## Check the built page

- Render the page headlessly and look at it: JavaScript errors, missing images,
  figures that overflow their sheet.
- Look at every diagram. Diagonal connectors and overlapping edge labels are the
  two failures the renderer produces, and both are invisible until you look.
