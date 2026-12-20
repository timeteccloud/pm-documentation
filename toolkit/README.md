# Toolkit

Tools every product shares. Each tool reads the product's settings from
`products/<product>/product.yml`, so a new product reuses the tool as it is and
changes only its own `product.yml`.

The toolkit is code only. The writing rules and the templates a document starts
from are in the skills that use them (`.claude/skills/<skill>/references/` and
`assets/`), and a product's own values are in its `house-style/`.

| Tool | What it does | Settings it reads in `product.yml` |
| --- | --- | --- |
| `product.py` | Reads a product's `product.yml`. Every other tool uses it. | — |
| `hub/build_hub.py`, `hub/hub.html` | Builds a product's docs hub (`index.html`) from the one shared hub. The product's own document list (`TEMPLATES`) and section descriptions (`DOC_TYPES`) are kept as they are. | `name`, `hub: name`, `hub: logo`, `user_guide_header`, `theme: brand`, `theme: hub-soft` |
| `lucide.py` | The Lucide icons the live app uses (lucide-react), for every icon the guides, the hubs and the Otus panel draw. Add an icon by copying its shapes from lucide.dev. | — |
| `assistant/otus_panel.py`, `assistant/otus-mark.svg` | Otus, the docs assistant: the Ask button beside the search and the panel it opens on the right, on the hub and every guide. The interface only: it is not connected to the Otus agent yet. | `user_guide_header: ask: otus`, `otus_suggestions` |
| `hub/build_main_hub.py`, `hub/main.html`, `hub/main.yml` | Builds the main docs hub (`hub/index.html`): a card per product, a filter by category and a search across every product's documents. `main.yml` holds the main hub's address and the products not in this repo yet. | `name`, `hub: name`, `hub: summary`, `hub: category`, `hub: url`, `hub: icon`, `theme: brand` |
| `user-guide/build_guides.py` | Builds the user guides from Markdown into HTML pages, and stops on a banned word. | `user_guide_sections`, `theme: brand` |
| `user-guide/build_template_preview.py` | Builds the write-user-guide skill's `assets/template-preview.html` from its template, in the product's colour. | `theme: brand`, `user_guide_sections` |
| `user-guide/user-guide.css` | The look of every product's user guides, in the product's theme colour. | `theme: brand` |
| `user-guide/export_csv_templates.py` | Copies the CSV templates a guide offers for download, straight from the source code. | `sources`, `csv_templates` |
| `screenshots/capture.py` | Takes real screenshots with headless Chrome, crops them and saves them as WebP, for both SRSs and user guides. A product keeps only its list of shots. | `sources` (it shoots a build of the prototype) |
| `srs/srs_engine.py`, `srs/srs_page.py` | The SRS diagram engine and page shell. A product's SRS generator holds only its document and ends with `srs_engine.build(globals())`. Used by draft SRSs; confirmed SRSs keep their own copy until they are next revised. | — |
| `srs/changelog.py`, `srs/last_updated.py` | The revision history of a confirmed SRS (it stops an unlogged change), and the Last Updated date in each SRS byline. | — |
| `srs/build_template_preview.py` | Builds the write-srs skill's `assets/template-preview.html` from its template, with the current page shell, so it matches the SRSs in the hub. | — |
| `srs/srs_style.py` | The SRS style gate: stops a generator writing the page while a banned word from the product's `house-style/srs.md` is in it. | — |
| `srs/build_skill_zip.py` | Packs the `write-srs` skill, a product's house style and this SRS code into a zip for another Claude account. | — |
| `product.example.yml` | The starter `product.yml` for a new product, every key explained. | — |
| `hub/build_pages.py` | Builds a page in the user guides' style for every mailer, notification page and other page the hub lists (`mailer-templates/`, `notification-pages/`, `other-pages/`): the left list of the kind's documents, the document's name and description, and the whole document at full height. Mailers also get a Template / Example switch and Open in new tab. The hub's tabs open these pages. Run it after a document, its `TEMPLATES` entry or the notification list changes. | `name`, `hub`, `theme`, `user_guide_header` (via the guide builder) |
| `notifications/build_list.py` | Builds one notification page per module from `notifications.json`, and lists the pages in the docs hub. | `name`, `theme: brand` |

## Run a tool

Every tool takes the product's folder:

```
python toolkit/user-guide/build_guides.py products/<product>/user-guide
python toolkit/user-guide/export_csv_templates.py products/<product>
python toolkit/notifications/build_list.py products/<product>
```

A product's own `user-guide/build_guides.py` (and `user-guide/capture_guide_ui.py`,
while its shots come from the prototype) are short wrappers around these tools, so a product can also run them from its
own folder.

Each tool explains its options and input format at the top of its file.

## Changing a tool

A change here changes every product's documents. Rebuild each product's
documents after the change and check them before you merge.

You need Python 3 and Google Chrome. The screenshot engine also needs Pillow
(`pip install pillow`).
