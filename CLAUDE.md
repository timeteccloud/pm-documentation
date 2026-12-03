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
│   ├── hub/                 the shared docs hub (hub.html) and build_hub.py
│   ├── screenshots/         shared screenshot engine (capture.py)
│   ├── srs/                 shared SRS writing rules (rules/), diagram engine, page shell, style gate
│   └── user-guide/          shared guide builder, look (user-guide.css), writing
│                            rules (rules/) and CSV template copier
└── products/
    └── <product>/
        ├── CLAUDE.md        the product's own rules
        ├── product.yml      source repos, owner, guide sections, theme colour, CSV templates
        ├── house-style.md   the product's own names and values for its guides
        ├── index.html       the product's docs hub, built from toolkit/hub/ (edit only its
        │                    TEMPLATES and DOC_TYPES blocks)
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
- SRS writing rules and methods are shared (`toolkit/srs/rules/`), and so is the
  page shell (`toolkit/srs/srs_engine.py`, `srs_page.py`). A product adds only its
  `srs/_template/references/house-style.md` (its persona, reference FR, banned words,
  document status), its glossary terms in `srs/_glossary.py` (started from
  `toolkit/srs/_glossary_starter.py`) and its generators. The glossary panel, style
  gate, revision history and Last Updated are shared too. A product that needs an SRS copies an existing
  product's `srs/_template/` and replaces the house style.

## Working in this repo

- Work on a branch and open a pull request; never push to `main` directly.
- Run `python -m unittest discover -s tests` after changing `toolkit/`, after
  migrating a product, and before merging. All must pass. A new shared behaviour
  gets a test and a row in `tests/TEST-CASES.md`.
- Each product's site deploys from `main` through its workflow in
  `.github/workflows/`.

## Docs hubs

Every product's `index.html` is built from one shared hub, `toolkit/hub/hub.html`, by
`python toolkit/hub/build_hub.py products/<product>`. A product's `index.html` keeps
only two blocks of its own: `TEMPLATES` (its documents) and `DOC_TYPES` (the line
describing each kind of document). Change anything else in `hub.html`, then rebuild
every product's hub. The name, icon and colours come from `product.yml` (`name`,
`hub:`, `theme:`).

**When migrating a product, ask its owner first: use the shared hub style, or keep
the product's own?** Do not decide for them. Shared is the default. A product that
keeps its own style sets `hub: style: own` in its `product.yml`; `build_hub.py` then
leaves its `index.html` alone, and fixes to the shared hub do not reach it.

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
