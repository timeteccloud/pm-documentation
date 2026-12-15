---
name: write-srs
description: Write, edit or proofread a module SRS (software requirement specification) for a product (Sentritec, iNeighbour, …) in products/<product>/srs/ — a functional requirement, its business rules, diagram, screens or data model. Use for any SRS work, even a one-word change.
---

# Writing a module SRS

An SRS says what the system must do, one module per document: one
self-contained HTML page with a sheet per functional requirement (layout:
`references/format-rules.md`), built by a generator (`references/generator.md`).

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

**Read `references/writing-rules.md` and the product's house style,
`products/<product>/house-style/srs.md`, in full** — before writing a new SRS,
before editing one, and before a one-word proofreading fix. They are the only
copy of the rules: the writing rules are the same for every product, and the
house style holds the product's values (persona, reference FR, UI verbs, banned
words, notation). This file covers the workflow; follow it in this conversation,
so the owner can correct the wording as it goes. The rules come down to seven
principles:

1. **Every statement has a source** — the prototype's code for what the portal
   shows; the agreed decision for what the system enforces beyond the screen;
   otherwise `Not yet settled`, saying what is undecided.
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

What to do for the change in front of you: `references/content-types.md`.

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
3. **Capture real screenshots** (`references/screenshots.md`).
4. **Only then fill in the generator** and run it (`references/generator.md`).
   Write each section with its method (see Files).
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

## Before you deliver

- Check the built page and every diagram ("Check the built page" in
  `references/generator.md`).
- Check every claim against the source one more time. A claim is the sentence a
  reader trusts without checking.
- Each fact appears once; other places link.
- No `it`, `them`, `they`, `there`, `both` or `here` that could point at two things.
- Each bullet holds one idea, and each name matches the UI letter for letter.
- Where the SRS states something the prototype does not do yet, there is a note
  for developers (`references/generator.md`, Notes on the page).
- Each figure and caption agrees with the text and the demo data.
- The numbering holds (`references/format-rules.md`, Numbering).

## Files

| File | Job |
| --- | --- |
| `references/writing-rules.md` | How an SRS is worded, and revision notes. Read first |
| `references/format-rules.md` | How every SRS is put together: sections, the FR block, numbering |
| `references/content-types.md` | What to do for each kind of change, and what else it reaches |
| `references/generator.md` | The generator, revision history, diagrams and notes on the page |
| `references/screenshots.md` | Where shots come from, and how to capture and name them |
| `references/proofread.md` | Proofreading a written SRS against its sources and the rules |
| `references/methods/behaviour.md` | Writing an FR's claim, trigger, steps, postcondition, paths, notes |
| `references/methods/rules-and-data.md` | Writing business rules, decision tables, the data model |
| `references/methods/logic-check.md` | Checking that the rules hold up in every situation |
| `assets/template.py` | The generator: the content blocks to fill. Copy it per module |
| `assets/template-preview.html` | What the unfilled generator produces. Rebuild it with `python toolkit/srs/build_template_preview.py` after changing the template or anything in `toolkit/srs/` |
| `assets/capture_srs_ui.py` | The capture script. A product copies it unchanged to `products/<product>/srs/`, with one shot list per module in `srs/shots/` |
| `assets/_glossary.example.py` | The starter glossary. A new product copies it to `products/<product>/srs/_glossary.py`, the one term list all its SRSs share |
| `assets/house-style.example.md` | The starter house style for a new product |
| `products/<product>/house-style/srs.md` | The product's values for the rules |
| `toolkit/srs/` | The code the generator builds with: diagram engine, page shell, style gate, Last Updated, revision history |

Sections 1–3.1 and the glossary have no method of their own: their rules are in
`references/format-rules.md` and `references/writing-rules.md`.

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
