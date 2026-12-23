# pm-documentation

The PDT team's shared repository for product documents: SRS, user guides,
UI/UX guidelines and the tools that build them, for Sentritec, iNeighbour and
the products that follow.

## Repo layout

```
pm-documentation/
├── CLAUDE.md                this file
├── .claude/
│   ├── agents/              shared agents (doc-writer, doc-proofreader, …)
│   └── skills/<skill>/      how to write each kind of document: SKILL.md, the
│                            writing rules (references/) and the templates a
│                            document starts from (assets/)
├── .github/workflows/       one deploy workflow per product site
├── hub/                     the main docs hub (index.html, built) and its setup note for dev and IT
├── toolkit/                 code only
│   ├── product.py           reads a product's product.yml
│   ├── product.example.yml  the starter product.yml for a new product
│   ├── lightbox.py          click a picture to see it big, on every page the hub opens
│   ├── assistant/           Otus: the Ask button and the panel it opens (interface only;
│   │                        the agent is not in this repo)
│   ├── hub/                 the product hubs' shell (hub.html, build_hub.py), the pages its
│   │                        tabs open (build_pages.py) and the main hub's (main.html,
│   │                        main.yml, build_main_hub.py)
│   ├── release-notes/       Release Notes tab builder, its page frame and look, example data
│   ├── screenshots/         shared screenshot engine (capture.py)
│   ├── srs/                 SRS diagram engine, page shell, style gate, skill zip builder
│   └── user-guide/          shared guide builder, look (user-guide.css) and CSV template copier
└── products/
    └── <product>/
        ├── CLAUDE.md        the product's own rules
        ├── product.yml      source repos, owner, guide sections, theme colour, CSV templates
        ├── house-style/     the product's own names and values: user-guide.md, srs.md
        ├── index.html       the product's docs hub, built from toolkit/hub/ (edit only its
        │                    TEMPLATES and DOC_TYPES blocks)
        ├── srs/  user-guide/  mailers/  others/  …
        ├── public/          the public help site (user guides only), built; see Public help site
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
- A path to code (Sentritec's `frontend/src/…`, for example) is inside one of the
  product's source repos, not inside this repo. Each product says where its app
  lives and how to build it in `product.yml` (`screenshots: prototype:`).
- Give Claude read access to the source repos, for example
  `claude --add-dir ../SentriTec`.
- Every product's user guides share one builder and one look,
  `toolkit/user-guide/`. A product sets its guide sections and its theme
  colour in `product.yml` (`user_guide_sections:`, `theme: brand:`). The theme
  colour is the product's own primary colour, taken from its prototype, not a
  separate choice; the lighter tints are worked out from it, and so is the link
  colour (links and the current page) unless the owner sets `theme: link:`. Its
  `user-guide/build_guides.py` is a short wrapper around the shared builder.
- Where a file goes: shared and used as it is → `toolkit/` (code) or a skill's
  `references/` (rules); a blank starting point that is copied and filled in →
  a skill's `assets/` (or `toolkit/product.example.yml`); belongs to one product
  → `products/<product>/`.
- Names: lowercase with hyphens (`writing-rules.md`), except Python, which needs
  underscores to import (`build_guides.py`). Skills are verb-noun (`write-srs`).
  Inside a skill, a name does not repeat the skill's subject (`template.py`, not
  `srs-template.py`), and the same role has the same name in every skill:
  `references/writing-rules.md` for the wording rules, `assets/template.<ext>`
  for the skeleton a document starts from, and `<file it becomes>.example.<ext>`
  for a file a product fills in once (`product.example.yml`,
  `house-style.example.md`).
- No icons or emoji in Markdown files, including tick and cross marks. Use words: a good
  and a bad example are labelled **Use:** and **Not:**.
- User guide rules are shared (`.claude/skills/write-user-guide/`); a product adds only
  its `house-style/user-guide.md`, copied from the skill's
  `assets/house-style.example.md`. A new product needs a `product.yml` (copied from
  `toolkit/product.example.yml`), that house style, and in `user-guide/` its guides (`src/`)
  and Sentritec's `build_guides.py`, copied unchanged. While its screenshots come
  from the prototype, it also keeps a shot list per guide (`shots/`) and the skill's
  `assets/capture_guide_ui.py`, copied unchanged. A shot list can import `CLICK_TEXT`
  and `CLICK` from the shared engine (`from capture import CLICK_TEXT, CLICK`);
  `shots/_helpers.py` is only for a product's own extra helpers and is optional.
- SRS writing rules and methods are shared (`.claude/skills/write-srs/references/`), and so is the
  page shell (`toolkit/srs/srs_engine.py`, `srs_page.py`). A product adds only its
  `house-style/srs.md` (its persona, reference FR, banned words, document status),
  copied from `.claude/skills/write-srs/assets/house-style.example.md`, its glossary terms in `srs/_glossary.py` (started from
  `.claude/skills/write-srs/assets/_glossary.example.py`) and its generators. The glossary panel, style
  gate, revision history and Last Updated are shared too. Each generator is copied
  from `.claude/skills/write-srs/assets/template.py`; the capture script,
  `srs/capture_srs_ui.py`, is the skill's `assets/capture_srs_ui.py` copied
  unchanged, with one shot list per module in `srs/shots/`.
- Every SRS page sits in the docs' page layout (`toolkit/srs/page_layout.py`): the
  guides' top bar and tabs, the SRS list on the left (an SRS with versions lists them under its arrow), the
  document, and "On this page". A draft gets it from `srs_page.py`; a confirmed
  SRS's generator ends with `page_layout.wrap(html, out)`, which also writes a page
  for each older version in `srs/versions/` (`<file>.v0.1.html`). In the hub's
  `TEMPLATES`, an SRS has `page: true`.

## How a skill is laid out

Every `write-<document>` skill follows one map, so whoever knows one skill can
find their way round another. A skill has only the files its document needs;
a file that does one of these jobs has this name.

| File | Job |
| --- | --- |
| `SKILL.md` | The workflow, the principles, the hand-over checklist and a table of the skill's files. Short: the details are in `references/` |
| `references/writing-rules.md` | How the document is worded |
| `references/format-rules.md` | How it is put together: its parts and the layout of each |
| `references/content-types.md` | What to write for each kind of change, and what else the change reaches |
| `references/<builder>.md` | What the builder or generator reads (`markdown.md`, `generator.md`) |
| `references/screenshots.md` | Which shots, and how to capture and name them |
| `references/proofread.md` | How to check a finished document |
| `references/methods/` | Steps for writing one kind of section, when a document needs them (the SRS's FRs, rules, logic check) |
| `assets/template.<ext>` | The skeleton a document starts from |
| `assets/template-preview.html` | The template, built. A script in `toolkit/<document>/` rebuilds it |
| `assets/<file it becomes>.example.<ext>` | A file a product fills in once (`house-style.example.md`) |

- Each rule exists once, in its skill. A product's `house-style/<document>.md`
  holds only the product's values; `toolkit/` holds code and how to run it.
  Neither restates a rule.
- A generated file has a script that makes it, and the skill says when to run it.
- A rule says what to do. Why it changed goes in the commit message.
- An agent points at its skill and adds only how it works: its tools, its
  limits and what it reports.

## Working in this repo

- Work on a branch and open a pull request; never push to `main` directly.
- Each product's site deploys from `main` through its workflow in
  `.github/workflows/`.

## Docs hubs

Every product's `index.html` is built from one shared hub, `toolkit/hub/hub.html`, by
`python toolkit/hub/build_hub.py products/<product>`. A product's `index.html` keeps
only two blocks of its own: `TEMPLATES` (its documents) and `DOC_TYPES` (the line
describing each kind of document). Change anything else in `hub.html`, then rebuild
every product's hub. The name, icon and colours come from `product.yml` (`name`,
`hub:`, `theme:`).

The hub looks like the user guides: the guides' top bar (logo, search, and the Log In
and Ask buttons from `user_guide_header:`), a row of tabs (All products, Home, then one
per kind of document in `DOC_TYPES` that has a document), and under it the kind's documents on
the left with the open document beside them. The User Guide tab opens the guide pages
themselves: each guide page carries the same top bar and tabs row (built from the hub's
`DOC_TYPES`), so a guide looks the same opened from the hub or on its own. The Mailer Templates,
Notifications, UI/UX Handbook, Release Notes and Others tabs work the same way: each document has a page
in the guides' style (`mailer-templates/`, `notification-pages/`, `handbook-pages/`,
`release-notes-pages/`, `other-pages/`; a page whose document is not written yet says Coming soon), built by
`python toolkit/hub/build_pages.py products/<product>` from the document and its
`TEMPLATES` entry; run it after either changes, and after the notification list is rebuilt.

The Release Notes tab is built from the developers' release notes data (its format:
`products/<product>/release-notes/data-format.md`) by `python
toolkit/release-notes/build_release_notes.py products/<product>`, which also writes the tab's
`TEMPLATES` entries (between their markers) and runs `build_pages.py`. The client email of a
LIVE release is ours: `release-notes/client/<version>.json`. Run it after new builds or
releases, and after a client file changes.

The **main hub** (`hub/index.html`) has a card per product, a filter by category and a
search across every product's documents; a card opens the product's hub, and the product
hub's **All products** tab comes back. Build it with `python toolkit/hub/build_main_hub.py`
after any product hub changes. Each card comes from the product's `product.yml` (`hub:`
`name`, `summary`, `category`, `url`); the main hub's own address, its Contact Support address,
the website its logo opens, its Ask button and the products not in this repo yet are in `toolkit/hub/main.yml`. While an address is empty, the links are paths
inside this repo. How to publish it: `hub/README.md`.

**When migrating a product, ask its owner first: use the shared hub style, or keep
the product's own?** Do not decide for them. Shared is the default. A product that
keeps its own style sets `hub: style: own` in its `product.yml`; `build_hub.py` then
leaves its `index.html` alone, and fixes to the shared hub do not reach it.

## Public help site

The docs hub is internal. What customers see is a product's public help site: its user
guides only, set under `public:` in `product.yml` (for Sentritec, help.sentritec.io). It is
built into `products/<product>/public/` by `python toolkit/user-guide/build_public.py
products/<product>`, which `build_guides.py` runs after every guide build, so commit
`public/` with the guides. It publishes only the guides checked in the live app
(`guide_list: checked`), has no tabs row, no "Not checked" labels and no internal-use footer
(`toolkit/internal_notice.py`, on every internal page), and shows the Ask
button only with `ask: otus`. A product with more than one guide list (`user_guide_lists:`, one
per portal, such as Sentritec One and Sentritec Pass) publishes each list in its own folder
(help.sentritec.io/one/, /pass/), and the site's front page links to each; in the docs hub, a
switch above the left list moves between them. It deploys through its own workflow
(`deploy-<product>-help.yml`) to its own server folder; the internal deploy leaves
`public/` out.

Each product deploys to its own server folder, named by its own secret (for example
`INEIGHBOUR_SERVER_TARGET`). Never give two workflows the same target: the deploy
deletes what is not in the product's folder.

## Products

Each product's own rules are in its folder's `CLAUDE.md`, which Claude loads when
it works on that product's files. Read it before changing that product's documents.

| Product | Rules |
| --- | --- |
| Sentritec | `products/sentritec/CLAUDE.md` |

A new product adds its own `CLAUDE.md` and a row here.
