# pm-documentation

The PDT team's shared repository for product documents: SRS, user guides,
UI/UX guidelines and the tools that build them, for Sentritec, iNeighbour and
the products that follow.

## Repo layout

```
pm-documentation/
├── CLAUDE.md                this file
├── .claude/agents, skills/  shared agents and skills (srs-writer, guide-writer, …)
├── .github/workflows/       one deploy workflow per product site
├── toolkit/
│   ├── product.py           reads a product's product.yml
│   ├── screenshots/         shared screenshot engine (capture.py)
│   └── user-guide/          shared guide builder, look (user-guide.css), writing
│                            rules (rules/) and CSV template copier
└── products/
    └── <product>/
        ├── product.yml      source repos, owner, guide sections, theme colour, CSV templates
        ├── house-style.md   the product's own names and values for its guides
        ├── index.html       the product's docs hub
        ├── srs/  user-guide/  mailers/  others/  …
        └── _product.py      reads product.yml for the product's scripts
```

## Source repos are read only

Every product keeps its own repos: a **prototype repo**, which the SRS is
written from, and **live repos**, which user guides describe once the product
is built. Their paths are in `products/<product>/product.yml` under `sources:`,
relative to this repo's root (the repos are cloned next to pm-documentation).

- Never write to a source repo. Read it to verify what a document says.
- Before working on a product, read its `product.yml`. The owner named there
  settles open questions and confirms documents.
- A path such as `frontend/src/…` in the rules below is inside the product's
  prototype repo, not inside this repo.
- Give Claude read access to the source repos, for example
  `claude --add-dir ../SentriTec`.
- Every product's user guides share one builder and one look,
  `toolkit/user-guide/`. A product sets its guide sections and its theme
  colour in `product.yml` (`user_guide_sections:`, `theme: brand:`). The theme
  colour is the product's own primary colour, taken from its prototype, not a
  separate choice; the lighter tints are worked out from it. Its
  `user-guide/build_guides.py` is a short wrapper around the shared builder.
- User guide rules are shared (`toolkit/user-guide/rules/`); a product adds only
  its `house-style.md`. A new product needs a `product.yml`, a `house-style.md`,
  and in `user-guide/` its guides (`src/`), a shot list per guide (`shots/`) and
  Sentritec's two short scripts, `build_guides.py` and `capture_guide_ui.py`,
  copied unchanged. A shot list can import `CLICK_TEXT` and `CLICK` from the
  shared engine (`from capture import CLICK_TEXT, CLICK`); `shots/_helpers.py`
  is only for a product's own extra helpers and is optional.
- SRS rules are not shared yet: they live in `products/<product>/srs/_template/`.
  Until they move to the toolkit, a product that needs an SRS starts by copying
  them from `products/sentritec/` and filling in its own house style.

## Working in this repo

- Work on a branch and open a pull request; never push to `main` directly.
- Each product's site deploys from `main` through its workflow in
  `.github/workflows/`.

# Sentritec

Sources: `products/sentritec/product.yml` — prototype `../SentriTec` (for SRSs),
web portal `../sentritec-web` and mobile app `../sentritec-mobile` (for user guides).
Owner: Aisyah Razali.

## Docs and SRS

`products/sentritec/` holds Sentritec's specification documents. An SRS is written **from its references**,
never from memory or from an older document. The prototype (`frontend/`) is one
reference, not the only one: it is the source for what the portal shows and does.
What the system enforces beyond the screen (a credential accepted at a door, which
of schedule, exception, override and lockdown takes effect) comes from decisions
agreed with Aisyah. The list of references is in `references/house-style.md`.

### Writing or updating an SRS

SRS pages are **generated**, never hand-written.

> **STOP — before changing a single word of any SRS, including a one-word
> proofreading fix, read `products/sentritec/srs/_template/references/writing-rules.md` and
> `references/house-style.md` in full.** They are the only copy of the rules,
> and they are binding. They apply to
> edits and proofreads, not only to writing a new module. Do not rewrite SRS prose
> from your own sense of what sounds formal — that is how wrong words get in.

The rules come down to seven principles, repeated here so they load every session:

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

**When Aisyah corrects SRS wording, update the guidelines too.** A correction is a lesson,
not a one-off fix — and not automatically a new rule. Follow "Updating these rules" in
`products/sentritec/srs/_template/references/writing-rules.md`: an example under an existing rule
before a new rule, at most three examples per rule. Then apply the lesson to every
draft SRS, not only the document being proofread.

- Template: `products/sentritec/srs/_template/gen_srs_template.py`
- Writing rules: `products/sentritec/srs/_template/references/writing-rules.md` — read it first
- House style (persona, reference FR, UI verbs, banned words the style gate enforces):
  `products/sentritec/srs/_template/references/house-style.md`
- Running the generator and the shell's house rules: `products/sentritec/srs/_template/README.md`
- Worked examples: `products/sentritec/srs/gen_dashboard_srs.py`, `gen_users_srs.py` and
  `gen_admins_roles_srs.py`, each producing a `products/sentritec/srs/org-admin-*-srs.html`

There are three ways an SRS gets written. Know which one you are in before you
start — they differ in what counts as the source of truth.

| Flow | Source of truth | Screenshots |
| --- | --- | --- |
| **A. Built module** — the module exists | the running code for screen claims; agreed decisions for enforced behaviour | real, captured from the app |
| **B. Editing an existing SRS** | the same split as A | recapture only if the UI changed |
| **C. Planning a new module** — nothing built yet | the SRS itself | none; the SRS is the spec the UI is built to |

---

#### Flow A — writing an SRS for a module that exists

For a new module:

1. Read that module's code under the prototype repo's `frontend/src/features/user-admin/modules/<module>/`,
   plus whatever it pulls from `modules/shared/data/`. Derived values, defaults and
   precedence rules are where specs go wrong — read the functions that compute them,
   not just the ones that render.
2. Capture real screenshots by rendering the app; do not mock screens up. Note that
   the prototype's `frontend/node_modules` is a Windows install, so a headless build has to be run from
   a copy of `src` elsewhere, not in place. Screenshots go in
   `products/sentritec/srs/ui/<module>/`, named `NN-what-it-shows.webp` where NN is the FR they
   belong to, so the folder sorts in reading order.
3. Copy `products/sentritec/srs/_template/gen_srs_template.py` to `products/sentritec/srs/gen_<module>_srs.py`,
   fill in its DOCUMENT CONTENT block, and run it.
4. Add the finished document to `products/sentritec/index.html` under the right category.

**Never edit a generated `*-srs.html` by hand.** The next run of its generator
overwrites the edit silently. Change the generator and re-run it.

#### Flow B — editing or proofreading an existing SRS

1. Find the text in the **generator**, never the HTML.
2. **Verify the claim against its source before changing the words** — the running
   code for a screen claim, the agreed decision for enforced behaviour. Most
   errors found in review are not style — they are statements no one checked. A
   search box that does not exist, a field named for what it is not, a status
   derived from the wrong column: each read fine and each was wrong.
3. Edit the generator, then re-run it with the **exact output filename and
   `--inline`**:
   `python gen_<module>_srs.py org-admin-<module>-srs.html --inline`
   Omitting the filename writes a stray `srs.html`; omitting `--inline` drops the
   embedded screenshots.
4. If the UI changed, recapture the affected screenshots
   (`python products/sentritec/srs/capture_srs_ui.py <module>`).
5. If the correction is a rule rather than a one-off, add it to `references/writing-rules.md`
   (or `references/house-style.md`) and run `build_skill_zip.py`.

#### Flow C — writing an SRS for a module that does not exist yet

Planning starts with the SRS: there is no code to read and no screen to capture,
so the document **is** the specification the UI gets built to. The writing rules
all still apply; only the source of truth moves.

1. Work from whatever defines the intended behaviour — the decisions made with
   Aisyah, the wireframes in the prototype repo's `knowledge-base/`, the sibling modules this one must
   be consistent with. State what it decides as fact — no `(agreed with …)` in the
   text, and nothing in the byline, which is only `Prepared (by <name>) DD/MM/YYYY; Last Updated …`.
2. Write the FRs first and the data model with them. A requirement with no data
   model row is usually a requirement that has not been thought through. Then run
   the logic check (`products/sentritec/srs/_template/references/methods/logic-check.md`, agent
   `logic-checker`) on the FRs and business rules, save its report to
   `products/sentritec/srs/logic-checks/<module>.md`, and settle its gaps with Aisyah before the
   document goes further. Run it again whenever a business rule is
   added or changed, in any flow.
3. **Leave the screenshot list empty.** Do not mock screens up, and do not
   describe a screen as though it exists. Where a layout decision is still open,
   say plainly that it is undecided rather than inventing a detail that the build
   will then be measured against. There is no KIV badge.
4. Prefer a diagram over a described screen: a flow diagram specifies behaviour
   without pretending to specify pixels.
5. Mark the document in-progress in `products/sentritec/index.html` (`draft: true`) until the
   module is built.
6. **When the module is built, come back and run Flow A over it** — capture the
   real screenshots and verify every claim against the code. Until that pass is
   done the document states intent, not behaviour, and the two always drift.


### Confirmed SRSs are frozen

An SRS that is **not** marked `draft: true` in `products/sentritec/index.html` is confirmed. Never
change a confirmed SRS — its generator, its HTML or its screenshots — unless Aisyah
asks for that document by name. New writing rules and shell changes apply to draft
SRSs and new ones only; "apply to every SRS" below means every *draft* SRS.

**The glossary is the exception.** `_glossary.py` is shared, and a glossary change
goes to every SRS, confirmed ones included. After editing it, regenerate every
generator (with `--inline`, including `gen_access_structure.py`) and check that
the confirmed documents' diff touches only the glossary. A glossary change is not
logged in the revision history, so it needs no `--note`.

### Revision history of a confirmed SRS

A confirmed SRS logs every change to its content (`products/sentritec/srs/_changelog.py`; the log
is `products/sentritec/srs/changelog/<page>.json`). After a change, its generator stops and lists
the changed parts until it is re-run with a one-line note, which the style gate checks:
`python gen_<module>_srs.py org-admin-<module>-srs.html --inline --note "..."`.
Each changed part is its own row; `--note "BR-05: ..."` gives one part its own note,
and a note without a part name covers every part not named. The first run after an
SRS is confirmed takes `--baseline`; a missing log otherwise stops the generator.
Commit the log with the page. Start a new version with
`python products/sentritec/srs/new_version.py <page>.html v0.3` (archives, updates index.html,
regenerates).
The page gets a Revision history side panel (button under Glossary); the same
history prints as appendix A, which is hidden on screen. Each part changed in the current version
(`version:` in `products/sentritec/index.html`) has its added or changed words highlighted and its
removed words struck through, against its text when the version
started. Moving to a new version clears the highlights. Drafts log nothing. Last Updated is filled in by the generator
(`_last_updated.py`); never type a date into a byline.

### Shell rules shared by every SRS

Apply a change to all the generators at once so the set stays consistent: masthead title
on one line at 22.5px (the size the longest title needs); figures, screenshots and their
captions centred; A4-proportioned sheets; light theme only; no KIV badge — an
unsettled point is written as ordinary prose; a refresh keeps the reader's place
(the `srs.scroll:` script in each page); a pop-up screenshot (any shot not marked
`wide`) shows at its real on-screen size, never stretched to fill the column; the
module box in section 3 opens with one or two concept figures (simple diagrams of
the module's core relationship, real demo-data names, drawn in
`products/sentritec/srs/_concept_figures.py`).

`products/sentritec/srs/_template/writing-srs-skill.zip` packages `SKILL.md`, the two `references/` files, the
generator and the style gate for writing an SRS from another Claude account. Rebuild it
with `build_skill_zip.py`; never edit it by hand.

## Notification lists

`products/sentritec/notifications/` holds one page per module (`<module>.html`), each a
table of that module's notifications (email, Sentritec Pass push, banner): trigger,
recipient, channel, text, email template and status. Edit `notifications.json`, then
build with `python toolkit/notifications/build_list.py products/sentritec`. The build
also writes the hub's entries for these pages; never edit the pages or those entries.
Each notification has a fixed ID, `NT-<module code>-nn` (`NT-US-01`); module codes sit
once under `modules` in the JSON. Never renumber or reuse an ID; mark a dropped one
Deprecated instead of deleting it. Leave `id`
out of a new entry and the build gives it its module's next number.

## User guides

`products/sentritec/user-guide/` holds user guides (one guide per module, one section per task), shown in the
hub's **User Guide** folder. Agent: `guide-writer`.

- Rules: `toolkit/user-guide/rules/` (shared) and `products/sentritec/house-style.md`
  (Sentritec's values) — read them before any guide edit, even one word.
- Source: `products/sentritec/user-guide/src/<slug>.md`. Build: `python products/sentritec/user-guide/build_guides.py <slug>`
  (style gate included). Never edit a built `<slug>.html` by hand.
- Screenshots: real, from `python products/sentritec/user-guide/capture_guide_ui.py <guide> [<task>]`,
  into `ui/<guide>/<task>/` (a Getting started guide: `ui/<guide>/`). One shot list per
  guide in `shots/<guide>.py`. The engine is shared (`toolkit/screenshots/`).
- CSV templates: `python toolkit/user-guide/export_csv_templates.py products/sentritec`,
  from the list in `product.yml`.
- Every label and result comes from the real product's code: the web portal
  (`../sentritec-web`, branch master) and the mobile app (`../sentritec-mobile`,
  branch main), as `product.yml` and `house-style.md` say. The SRSs keep reading the
  prototype. A feature that is not built gets no guide. New guides go in `products/sentritec/index.html` with `folder: 'user-guide'`, `category` = the guide's section, `draft: true`.
