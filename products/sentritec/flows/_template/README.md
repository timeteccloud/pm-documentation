# Flow-document template

Two ways to make another document that looks like *Sentritec Onboarding Flows*.
Pick one per document — don't mix them, or the two copies drift.

| File | Use it when |
| --- | --- |
| `gen_flow.py` | You want more figures, or you'll revise them repeatedly. Diagram geometry is calculated, so nothing can end up misaligned. |
| `flow-doc-template.html` | One or two figures, or a shape the generator can't draw. You write the SVG by hand. |

Both produce the same design: same fonts, colours, figure layout, spec tables,
KIV highlighting, floating glossary.

---

## 1. The generator — `gen_flow.py`

```bash
python3 gen_flow.py          # writes onboarding-flows.html next to the script
```

No dependencies. Python 3.8+. It ships with all eight Sentritec figures, so it
doubles as a worked example — delete the ones you don't want.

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
- **`via='down'`** — vertical drop. **Only when both nodes share a column**;
  otherwise it draws a diagonal. Leave it off and the router does an orthogonal
  dog-leg (right, down, right), which is what you want for a lane change.
- **Columns** are 0-based. Declare more columns than you use and the figure
  spreads to fill the canvas width; every figure is drawn on the same 7-column
  grid, so type is the same size in all of them. Don't change `GRID_COLS`.

**The spec table.** One entry in the `specs` dict, five keys, all optional:

```python
specs['myflow'] = {
    'roles':       [('Role name', 'What they do here.')],
    'assumptions': ['A given the drawing depends on.'],
    'flow':        ['Numbered happy path, one step per box.'],
    'data':        [('Record', 'State · State — lifetimes and caps')],
    'rules':       [('The case', 'What the system does.')],
}
```

Values are HTML, so `<b>`, `<ul>`, `<table class="mini">`, `<p class="note">`
and `<div class="cell-note">` all work inside a cell.

**Then register it:**

```python
figures.append(dict(
    id='myflow',                       # anchor; must match the TOC href
    who='Who does it · start to finish',
    title='Name of the flow',
    claim='Two or three short sentences. Under 40 words.',
    svg=f.render('One sentence for screen readers'),
    spec=specs['myflow'],
))
```

Figures render in `figures` order and the table of contents is built from it.

### Marking what isn't settled

- Whole spec row — add its label to `KIV` (applies in every figure) or
  `KIV_FIG` (`('figure_id', 'Row label')`).
- List item — prefix the string with `[KIV] `.
- Mid-sentence — `<span class="kiv-inline">text<span class="kiv-tag">KIV</span></span>`.

### Two gotchas

1. **Escapes.** Older strings in the file contain literal `—` / `·`
   text; newer ones contain real `—` / `·`. Check with
   `grep -n … | cat -v` before a find-and-replace, or match both forms.
2. **Output is a fragment** — no doctype, no `<meta charset>`. That's what the
   Artifact platform wants (it adds the shell). To open it as a local file,
   wrap it:

```python
frag = open('onboarding-flows.html', encoding='utf-8').read()
frag = frag.replace('<title>Sentritec Onboarding Flows</title>', '', 1)
open('standalone.html', 'w', encoding='utf-8').write(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Your title</title></head><body>' + frag + '</body></html>')
```

---

## 2. The hand-written shell — `flow-doc-template.html`

Standalone and openable as-is. It contains the full stylesheet, the glossary
button and its script, a masthead, **one** complete figure, the decisions
section and the footer. Comments in the file give the diagram geometry:

```
lane band   108px tall, first at y=14      lane centre  band top + 54
column x    106, 314, 522, 730, 938, 1146, 1354   (pitch 208)
node        172 wide; 48 / 64 / 80 / 96 tall (one line per 16px)
node y      lane centre − height/2
title       lane centre + 4.5 · 13px · weight 600
sub lines   title + 16, then +16 … · 11.5px · #6E6B66
```

Copy the whole `<figure>` per flow, bump `animation-delay` by 0.05s, and add a
matching `<a>` to the TOC. Draw arrows **before** boxes so the boxes paint over
the arrowheads, and route orthogonally — never diagonally.

---

## Conventions worth keeping

- **`claim` is not a summary.** It states what a reader would otherwise get
  wrong. Two or three sentences.
- **No `GET` / `POST`, no field-level validation.** Stakeholders read these.
- **One word per state, everywhere.** A state called Inactive in one figure and
  Suspended in another reads as two different products.
- **Derived vs set.** Say which states the system works out and which an admin
  types, or every reader will assume the wrong one.
- **Fonts come from Google Fonts.** Offline, both files fall back to system
  sans. Inline the font files if that matters.
