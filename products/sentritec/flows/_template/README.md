# Flow and SRS document templates

Four ways to make a Sentritec document. All of them draw swimlane diagrams from the
same code, so figures look the same wherever they appear. Pick one per document —
don't mix them, or two copies drift apart.

| File | Makes | Use it when |
| --- | --- | --- |
| `gen_flow_template.py` | A flow document: one figure per flow, each with its roles, assumptions, steps, states and business rules. | Agreeing behaviour before an SRS, or recording how something works today. |
| `../../srs/_template/gen_srs_template.py` | A module SRS: numbered sections, one page per functional requirement, each with its diagram, screens, data model and business rules. | Specifying a module for development. |
| `gen_flow.py` | The original *Sentritec Onboarding Flows* page, with all eight figures. | A worked example to copy figures from. Older page style. |
| `flow-doc-template.html` | A hand-written page with one figure. | One or two figures, or a shape the generator can't draw. You write the SVG yourself. Older page style. |

Previews of the two templates sit beside them: `flow-template-preview.html` here,
`srs-template-preview.html` in `docs/srs/_template`.

---

## Using either generator

```bash
cp gen_srs_template.py ../../srs/gen_users_srs.py   # or gen_flow_template.py
python3 gen_users_srs.py out.html                   # screenshots read from ui/
python3 gen_users_srs.py out.html --inline          # one self-contained file
```

No dependencies. Python 3.8+. Fill in the DOCUMENT CONTENT block at the top;
nothing below "PAGE" needs editing. Each file starts with its own conventions —
read those first, they carry the house rules (how a Purpose starts, when to fill
a data model, when a business rule is worth writing).

Output is a full HTML page. `--inline` embeds the screenshots as data URIs, which
makes one file you can email at the cost of size (the Dashboard SRS is 1.2 MB).
Without it, keep the page and its `ui/` folder together.

### A figure is two things

**The drawing.** Declare lanes, place nodes on a grid, connect them:

```python
f = Flow(['Admin', 'Server', 'Email'], 5)      # lane names, number of columns

f.n('users',  0, 0, ['Users'], 'start')        # id, column, lane, [title, sub…], kind
f.n('add',    1, 0, ['Add user', 'name · email · groups'])
f.n('created',1, 1, ['User created', 'state: Not invited'], 'system')
f.n('mail',   1, 2, ['Invitation', '24 h · single use'], 'email')

f.e('users', 'add')                            # plain arrow
f.e('add', 'created', via='down')              # straight down — same column only
f.e('created', 'mail', 'unique', kind='alt')   # labelled, dashed orange
```

- **`kind`** — `start` `step` (default) `decision` `system` `email` `ok` `alt` `stop`.
  Matches the legend swatches.
- **Keep the first line short**, about 24 characters. Only the sub-lines wrap.
- **`via='down'`** — vertical drop. **Only when both nodes share a column**;
  otherwise it draws a diagonal. Leave it off and the router does an orthogonal
  dog-leg (right, down, right), which is what you want for a lane change.
- **Columns** are 0-based. Declare more columns than you use and the figure
  spreads to fill the canvas width; every figure is drawn on the same 7-column
  grid, so type is the same size in all of them. Don't change `GRID_COLS`.

**The text beside it.** In the SRS template that is the requirement table plus the
optional screens, data model and rules; in the flow template it is the spec table.
Both are plain Python lists, so `<b>`, `<ul>` and `KIV(...)` work inside a cell.

### Marking what isn't settled

Wrap text in `KIV('…')`, or prefix a list item with `[KIV] `. Both highlight the
row and add the KIV tag.

---

## Conventions worth keeping

- **The claim is not a summary.** It states what a reader would otherwise get
  wrong. Two or three sentences, under 40 words.
- **1.1 Purpose** starts "This document specifies …". **3.1 Purpose** starts
  "To …". One sentence each.
- **No page addresses, no code names, no file paths.** Stakeholders read these.
- **One word per state, everywhere.** A state called Inactive in one figure and
  Suspended in another reads as two different products.
- **Derived vs set.** Say which states the system works out and which a person
  types, or every reader will assume the wrong one.
- **Fonts come from Google Fonts.** Offline, the page falls back to system sans.

---

## What lives where

- `docs/flows` — flow documents and this template folder.
- `docs/srs` — module SRS documents, their `ui/` screenshots, and the SRS template.
  `org-admin-dashboard-srs.html` and its generator are the worked example.
