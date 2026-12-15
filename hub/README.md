# Main docs hub: setup for dev and IT

The docs are published as one main hub and one hub per product:

| Site | Built from | What it is |
| --- | --- | --- |
| Main hub | `hub/index.html` | A card per product, a filter by category and a search across every product's documents. A card opens that product's hub. |
| Product hub, e.g. Sentritec | `products/sentritec/` (the whole folder) | The product's guides, SRSs, mailers and notifications. Its **All products** tab goes back to the main hub. |

Every file is static HTML, CSS and images. No server code, database or build
step runs on the server: the pages are built in this repo and committed.

## What to set up

1. **A domain or path for each site**, for example:

   | Site | Example address |
   | --- | --- |
   | Main hub | `https://docs.example.com/` |
   | Sentritec hub | `https://docs.example.com/sentritec/` |

   Any layout works, because the links come from the settings in step 3.

2. **A deploy for the main hub.** Sentritec's hub has
   `.github/workflows/deploy-sentritec-docs.yml` (the `SERVER_TARGET` secret).
   It runs by hand only until the cutover from the old
   `SentriTec/.github/workflows/deploy-docs.yml`; the steps are at its top.
   Add a workflow for the main hub, copied from it, that deploys only the
   `hub/` folder, with its own secret, for example `MAIN_HUB_SERVER_TARGET`,
   and runs on changes to `hub/**`. Exclude `README.md`, as Sentritec's does.

   > **Important:** The product deploys use `rsync --delete` on their own
   > folder. Never point two deploys at the same folder, and never deploy the
   > main hub with `--delete` onto a folder that contains the product folders:
   > it would delete every product hub. The Otus docs assistant also runs on
   > the server and is not deployed from this repo: keep it out of every target.

3. **The addresses, once they are live.** Tell the PDT team, or set them
   yourself and rebuild:

   | Setting | File | Example |
   | --- | --- | --- |
   | The main hub's address | `toolkit/hub/main.yml`, `url:` | `url: https://docs.example.com/` |
   | Each product hub's address | `products/<product>/product.yml`, `hub:` `url:` | `url: https://docs.example.com/sentritec/` |
   | A product whose docs are not in this repo yet (iNeighbour) | `toolkit/hub/main.yml`, under `products:` | `url: https://…` |

   Then rebuild and commit:

   ```
   python toolkit/hub/build_hub.py products/sentritec
   python toolkit/hub/build_main_hub.py
   ```

Until the addresses are set, the links are paths inside this repo
(`hub/index.html` to `products/sentritec/index.html` and back). They work when
the repo is opened locally, and on a server whose folders match the repo's.

## Checking it locally

```
python -m http.server 8765 --bind 127.0.0.1
```

Run it from the repo root, then open http://127.0.0.1:8765/hub/index.html.
