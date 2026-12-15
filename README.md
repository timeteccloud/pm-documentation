# pm-documentation

The PDT team's shared repository for product documents: SRSs, user guides,
mailers, notification lists and the tools that build them.

## Products

| Product | Folder |
| --- | --- |
| Sentritec | [products/sentritec/](products/sentritec/README.md) |

Each product's README says which documents it has and how to update them.

## What is where

| Folder | What it holds |
| --- | --- |
| `hub/` | The main docs hub, which lists every product's hub, and how dev and IT publish it (`hub/README.md`). |
| `products/<product>/` | Everything for one product: its documents, its docs hub (`index.html`) and its settings (`product.yml`). |
| `toolkit/` | Tools every product shares: the user guide builder and look, the screenshot engine, the notification list builder. See [toolkit/](toolkit/README.md). |
| `.claude/` | The Claude agents and skills that write and check the documents (`doc-writer`, `doc-proofreader`, `logic-checker`, `srs-sync`). |
| `.github/workflows/` | One deploy workflow per product's docs site. |

`CLAUDE.md` holds the repo-wide rules, and each product's folder has its own `CLAUDE.md`
with its rules for each kind of document. Read them before changing a
document, or let Claude read them for you.

## Documents are built, not hand-written

Most pages here are generated from a source file: an SRS from its
`gen_*_srs.py`, a user guide from its Markdown, a notification page from
`notifications.json`. Change the source and rebuild. An edit made to the built
HTML is lost at the next build.

## Source repos

Each product's documents are written from that product's own code repos. The
repos are cloned next to this one and are only read, never changed. Each
product's `product.yml` names its repos and which document reads which.

```
PDT/
├── pm-documentation/     this repo
├── <product prototype>/  the SRSs read it
└── <product live code>/  the user guides read it
```

## Add a product

1. Create `products/<product>/` with a `product.yml` (copy
   `toolkit/product.example.yml` and fill it in) and a `house-style/user-guide.md`
   for the product's own names (copy
   `.claude/skills/write-user-guide/assets/house-style.example.md`).
2. For user guides, add `user-guide/src/` for the guides and copy Sentritec's
   `build_guides.py` unchanged. While the screenshots come from the prototype, also
   add `user-guide/shots/` for the screenshot lists and copy
   `.claude/skills/write-user-guide/assets/capture_guide_ui.py` unchanged.
3. **Ask the product's owner whether to use the shared hub style or keep the
   product's own.** Shared: the product gets the same hub as every other product,
   and every later fix to the hub reaches it. Own: the product keeps its existing
   hub page, sets `hub: style: own` in `product.yml`, and maintains that page
   itself; fixes to the shared hub do not reach it. Its `TEMPLATES` list still
   needs the `// --- Notifications` and `// --- Others` comments for the
   notification builder.
   For the shared style, set `hub: name` and `hub: logo` in `product.yml`, put the
   icon in the product's folder, then run
   `python toolkit/hub/build_hub.py products/<product>`. Its document list starts
   empty; add each document to `TEMPLATES` in the new `index.html`. Never copy
   another product's `index.html`.
4. Give it a card on the main hub: set `hub: summary`, `hub: category` (and later
   `hub: url`) in `product.yml`, remove it from `products:` in
   `toolkit/hub/main.yml` if it was listed there, then run
   `python toolkit/hub/build_main_hub.py`.
5. Add the product to the Products table above, and a deploy workflow in
   `.github/workflows/` (copy an existing one). **Give it its own server folder
   secret, for example `INEIGHBOUR_SERVER_TARGET`. Never reuse `SERVER_TARGET`:**
   the deploy deletes whatever is in the target folder, so a shared secret would
   replace another product's live site.

For SRSs, the writing rules, page shell, glossary panel, style gate and revision
history are shared (the `write-srs` skill and `toolkit/srs/`). A product copies
`.claude/skills/write-srs/assets/house-style.example.md` to `house-style/srs.md`,
fills in its own values, and starts its glossary by copying `.claude/skills/write-srs/assets/_glossary.example.py` to `srs/_glossary.py`.

## Working here

Work on a branch and open a pull request to `main`. Each product's site
deploys from `main`.
