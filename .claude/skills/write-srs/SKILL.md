---
name: write-srs
description: Write, edit or proofread a module SRS (software requirement specification) for a product (Sentritec, iNeighbour, …) in products/<product>/srs/ — a functional requirement, its business rules, diagram, screens or data model. Use for any SRS work, even a one-word change.
---

# Writing a module SRS

## Which product

Every task is for one product under `products/`. If the task does not name it,
ask. Before anything else, read `products/<product>/product.yml`: `sources:`
names the product's source repos (read only, cloned next to this repo) and
`owner:` names the person who settles open questions. Below, `<product>` is
that folder name. A path to code is inside one of the product's source repos,
not inside this repo. Each product keeps its app in its own folder
(`screenshots: prototype: app:` in `product.yml`; Sentritec's is `frontend/`),
and its house style says where in the code to look for each module.

For a new SRS, a long first draft or an update, hand the work to the
`doc-writer` agent instead; for a proofread, to `doc-proofreader`.

## Before you write a single word

**Read `references/writing-rules.md` in this skill and the product's house style,
`products/<product>/house-style/srs.md`, in full** — before writing a new SRS,
before editing one, and before a one-word proofreading fix. They are the only
copy of the rules: the writing rules are the same for every product, and the
house style holds the product's values (persona, reference FR, UI verbs, banned
words, notation). This file covers the workflow; follow it in this conversation,
so the owner can correct the wording as it goes. The rules come down to seven
principles:

1. **Every statement has a source** — the prototype's code for what the portal
   shows; the agreed decision for what the system enforces beyond the screen;
   otherwise `Not yet settled`, naming who settles it.
2. **Every requirement can be tested** — trigger, result and boundary.
3. **Every reference points at one thing** — no `it`, `both` or `here` a reader
   could resolve two ways.
4. **One name per thing, one place per fact** — UI names letter for letter; link a
   fact instead of restating it.
5. **Say the whole fact** — actor, object and recipient; a status with its
   consequence.
6. **Describe it plainly** — present tense, the short common word, no slang,
   hedging or banned word.
7. **Easy to read** — one idea per sentence; three or more items as bullets.

**The final check is a reading:** would a developer, a tester and a stakeholder
each understand it correctly on the first read? If a rewrite is more exact but
harder to read, it is not finished.

The style gate (`toolkit/srs/srs_style.py`) reads the banned words from the
product's house style: the generator refuses to write the page while one is in
the content.

## What this produces

One self-contained HTML page per module: numbered sections, then one printed
"sheet" per functional requirement with its own swimlane diagram, screenshots,
data model and business rules. A developer reads one FR block and has everything
for that requirement. A stakeholder reads sections 1–3 and stops.

**Build it with the generator, never by hand-writing HTML.**

```bash
cp .claude/skills/write-srs/assets/template.py products/<product>/srs/gen_<module>_srs.py
cd products/<product>/srs
python gen_<module>_srs.py <page>.html --inline   # screenshots read from ui/, embedded
```

The product's `CLAUDE.md` names its pages (`org-admin-<module>-srs.html` for
Sentritec). Fill in the DOCUMENT CONTENT block at the top of the copy; nothing
below the "PAGE" marker needs editing. Sections left empty are skipped. Every
later change edits the generator and re-runs it with the same output filename —
hand-editing the HTML means the next run silently throws the edit away. If a
generator for this document already exists, edit that one, and only a draft SRS
unless the task names a confirmed one.

| File | What it is |
| --- | --- |
| `references/writing-rules.md` | The writing rules. Read first. |
| `references/methods/` | How to write each kind of section: what to read, the steps, a model, and when it is done. See "Which method" below. |
| `assets/template.py` | The generator: the content blocks to fill. Copy it per module. |
| `assets/template-preview.html` | What the unfilled generator produces. Rebuild it with `python toolkit/srs/build_template_preview.py` after changing the template or anything in `toolkit/srs/` |
| `assets/_glossary.example.py` | The starter glossary. A new product copies it to `products/<product>/srs/_glossary.py`, the one term list all its SRSs share. |
| `assets/house-style.example.md` | The starter house style for a new product. |
| `products/<product>/house-style/srs.md` | The product's values for the rules. |
| `toolkit/srs/` | The code the generator builds with: diagram engine, page shell, style gate, Last Updated, revision history. Its `README.md` covers running the generator and the shell's house rules. |

**Which method.** The principles in `writing-rules.md` apply to every section. A
method adds how to write one kind of section:

| Writing | Read |
| --- | --- |
| An FR's claim, trigger, steps, postcondition, paths, notes | `methods/behaviour.md` |
| Business rules, decision tables, the data model | `methods/rules-and-data.md` |
| Checking that the rules hold up in every situation | `methods/logic-check.md` |
| Proofreading a written SRS against its sources and the rules | `methods/proofread.md` |
| Sections 1–3.2, the glossary | the Reference part of `writing-rules.md` (methods to come) |

## Revision history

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
- The page gets a Revision history panel, and the changes in the current version are
  highlighted. Printed, the history is appendix A.
- The log is `changelog/<page>.json` beside the page. Keep it with the page: losing it
  loses the history, and the generator stops rather than start a new one silently.
- For a new version, pass the new `--confirmed` value; the highlights clear.

**Writing the notes.** One note per changed part, in the form
`<part>: <what changed>`, for example
`--note "BR-05: A new user has a Bluetooth code from the system. Bluetooth Unlock remains off until an admin toggles it on."`

- Say what the reader now finds, not how you edited it ("Adds the Bluetooth code
  field", not "Updated the table").
- Plain words, one idea per sentence, no banned word: the style gate checks notes
  too.
- If the person who asked for the change gives a note's wording, use it as given.
- If the generator says the revision log is missing, ask that person whether the
  document was only just confirmed. Run `--baseline` only if they say yes: it
  starts a new log.
- Commit `changelog/<page>.json` with the page.

## Which flow are you in?

They differ in what counts as the source of truth. Decide before you start.

| Flow | Source of truth | Screenshots |
| --- | --- | --- |
| **A. The module exists** | the running code for screen claims; agreed decisions for enforced behaviour | real, captured from the app |
| **B. Editing an existing SRS** | the same split as A | recapture only if the UI changed |
| **C. Planning — nothing built yet** | the SRS itself | none |

**Flow A — order of work.** Strict; getting it backwards anchors the document on
layout before it has anything correct to say.
1. **Read the source first**: the module's folder in the prototype (where to look
   is under SRS references in the house style) and the shared data it imports.
   Derived values, defaults and precedence rules are where specs go wrong, so read
   the functions that compute them, not only the ones that render. Write down every
   UI label exactly as the code spells it.
2. **Draft the FR list** from the screens and actions you found: one FR per feature
   or behaviour, each with a verb-phrase name.
3. **Capture real screenshots.** Render the actual application; do not mock screens
   up. Element-screenshot dialogs rather than cropping full pages. Add the shots to
   `products/<product>/srs/capture_srs_ui.py`, named `NN-what-it-shows.webp`, where
   NN is the FR they belong to, then build the prototype as `screenshots: prototype:`
   in `product.yml` says (`build:`, run inside `app:`) and run
   `python products/<product>/srs/capture_srs_ui.py <module>`. The shots land in
   `ui/<module>/`.
4. **Only then fill in the generator**: copy `assets/template.py` to
   `gen_<module>_srs.py`, or edit the existing one. Add concept figures in
   `products/<product>/srs/_concept_figures.py`, using real demo-data names. Run it.
   The style gate blocks banned words; fix the wording, never the gate.
5. **Register** the document in the product's `index.html` with `draft: true`.

The prototype is one of the SRS's references, not the only one; the house style
lists them. It cannot show what happens at a door, so behaviour beyond the screen
is specified from agreed decisions even in Flow A — never left out because the
prototype does not compute it.

**Flow B** differs from A in one way that matters: verify the claim against its
source *before* changing the words. Most review findings are not style; they are
statements no one checked.

**Flow C** is planning-led: the document is the specification the UI gets built to.
Write the FRs and the data model together, then run the logic check in
`references/methods/logic-check.md` on the FRs and business rules, and settle its gaps
with the decision owner. Leave the screenshot list empty, never
mock a screen up or describe one as though it exists, and say plainly where a
layout decision is still open. Prefer a flow diagram to a described screen. When
the module is built, run Flow A over the document.

## Document structure

**1 Introduction** — 1.1 Purpose ("This document specifies ..."), 1.2 Scope.
**2 System Overview** — 2.1 Product Perspective, 2.2 User Roles, 2.3 Assumptions &
Constraints.
**3 Module Specification** — 3.1 Purpose ("To ..."), 3.2 Actors, then one or two
concept figures, then 3.3 Functional Requirements.

**Each FR block, in this order:**

1. `FR-NN` and a verb-phrase name ("Add a user", not "User creation").
2. **The claim** — see "The FR" in `references/writing-rules.md`.
3. **The diagram** — a swimlane figure, only where the flow branches or changes
   state.
4. **The spec table** — Actor · Surface · Trigger · Preconditions · Main steps ·
   Postcondition · Alternate paths · Error paths (only when the FR has one). Paths
   follow `references/methods/behaviour.md`.
5. **Screens** — the screenshots for this requirement, one carousel when there are
   several.
6. **Data model** — one table per entity: Field · Type · Required · Default ·
   Rules. Types in plain words: Number · Text · Date · Date and time · Yes / No ·
   Choice · List · Link to <entity>. Mark a derived field Derived and say what
   derives it.
7. **Business rules** — BR-01, BR-02 ... numbered continuously across the document.
   A rule whose result depends on two or more inputs is a decision table
   (`dtable()` in the generator); see Decision tables in `references/writing-rules.md`.

## Diagram rules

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

## Before you deliver

- Render the page headlessly and look at it: JavaScript errors, missing images,
  figures that overflow their sheet.
- Look at every diagram. Diagonal connectors and overlapping edge labels are the
  two failures the renderer produces, and both are invisible until you look.
- Check every claim against the source one more time. A claim is the sentence a
  reader trusts without checking.
- Each fact appears once. Scope, 2.3 Assumptions & Constraints and the BRs do not
  repeat each other; other places link.
- No `it`, `them`, `they`, `there`, `both` or `here` that could point at two things.
- Each bullet holds one idea, and each name matches the UI letter for letter.
- Where the SRS states something the prototype does not do yet, there is a note for
  developers: `<blockquote class="dev-note"><b>Note for developers:</b> …</blockquote>`.
  A limit every reader must not miss is a note for readers:
  `<blockquote class="reader-note"><b>Note:</b> …</blockquote>`. Neither is a
  revision note. Copy the `blockquote.dev-note,blockquote.reader-note` CSS into an
  older generator's shell if it is missing.
- Each figure and caption agrees with the text and the demo data.
- Check that state names are identical across figures, tables and rules.
- Confirm the numbering: FR ids sequential, BR ids continuous, figure numbers
  matching their captions.

## Outside this repo

`python toolkit/srs/build_skill_zip.py products/<product>` packs this skill,
the product's house style and the code in `toolkit/srs/` into
`write-srs-skill.zip`, for writing an SRS from another Claude account. The zip
holds `SKILL.md`, `references/` (with the house style as
`references/house-style.md`), `assets/` and `scripts/`, and the generator runs
on its own:

```bash
# in the folder where the SRS will live; <skill> is the unzipped write-srs folder
cp <skill>/scripts/*.py <skill>/assets/template.py .
mv template.py gen_<module>_srs.py
cp -r <skill>/references .                # the gate reads references/house-style.md
python gen_<module>_srs.py <module>-srs.html --inline
```

Another team replaces `references/house-style.md` with its own values. The zip
is built when it is needed and never committed.
