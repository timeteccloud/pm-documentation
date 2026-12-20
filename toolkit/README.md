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
| `hub/build_hub.py`, `hub/hub.html` | Builds a product's docs hub (`index.html`) from the one shared hub. The product's own document list (`TEMPLATES`) and section descriptions (`DOC_TYPES`) are kept as they are. | `name`, `hub: name`, `hub: logo`, `theme: brand`, `theme: hub-soft` |
| `user-guide/build_guides.py` | Builds the user guides from Markdown into HTML pages, and stops on a banned word. | `user_guide_sections`, `theme: brand` |
| `user-guide/user-guide.css` | The look of every product's user guides, in the product's theme colour. | `theme: brand` |
| `user-guide/export_csv_templates.py` | Copies the CSV templates a guide offers for download, straight from the source code. | `sources`, `csv_templates` |
| `screenshots/capture.py` | Takes real screenshots with headless Chrome, crops them and saves them as WebP, for both SRSs and user guides. A product keeps only its list of shots. | `sources` (it shoots a build of the prototype) |
| `srs/srs_engine.py`, `srs/srs_page.py` | The SRS diagram engine and page shell. A product's SRS generator holds only its document and ends with `srs_engine.build(globals())`. Used by draft SRSs; confirmed SRSs keep their own copy until they are next revised. | — |
| `srs/changelog.py`, `srs/last_updated.py` | The revision history of a confirmed SRS (it stops an unlogged change), and the Last Updated date in each SRS byline. | — |
| `srs/srs_style.py` | The SRS style gate: stops a generator writing the page while a banned word from the product's `house-style/srs.md` is in it. | — |
| `srs/build_skill_zip.py` | Packs the `write-srs` skill, a product's house style and this SRS code into a zip for another Claude account. | — |
| `product.example.yml` | The starter `product.yml` for a new product, every key explained. | — |
| `notifications/build_list.py` | Builds one notification page per module from `notifications.json`, and lists the pages in the docs hub. | `name`, `theme: brand` |
| `qa/build_checklist.py` | Builds a module's test checklist workbook (`qa/<module>.xlsx`) from its release files, one tab per release, and the blank template in the `write-test-checklist` skill. Needs openpyxl (`pip install openpyxl`). | — |

## Run a tool

Every tool takes the product's folder:

```
python toolkit/user-guide/build_guides.py products/<product>/user-guide
python toolkit/user-guide/export_csv_templates.py products/<product>
python toolkit/notifications/build_list.py products/<product>
python toolkit/qa/build_checklist.py products/<product>/qa/<module>
```

A product's own `user-guide/build_guides.py` and `user-guide/capture_guide_ui.py`
are short wrappers around these tools, so a product can also run them from its
own folder.

Each tool explains its options and input format at the top of its file.

## Changing a tool

A change here changes every product's documents. Rebuild each product's
documents after the change and check them before you merge.

You need Python 3 and Google Chrome. The screenshot engine also needs Pillow
(`pip install pillow`).
