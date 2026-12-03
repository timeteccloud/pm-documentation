# Tests

Unit and integration tests that show the repo's structure works. Every case,
with its scenario, is in [TEST-CASES.md](TEST-CASES.md).

## Run them

From the repo root:

```
python -m unittest discover -s tests -v
```

They take about two minutes. They need Python 3 and Pillow (`pip install
pillow`), nothing else. The browser tests (IT-14 to IT-16) also need Google
Chrome and are skipped without it.

To run one part:

```
python -m unittest discover -s tests -p "test_unit_*.py"          # unit tests only, a few seconds
python -m unittest discover -s tests -p "test_integration_*.py"   # integration tests only
```

## When to run them

- After changing anything in `toolkit/`: a change there reaches every product.
- Before merging to `main`.
- After migrating a product.

## The files

| File | What it tests |
| --- | --- |
| `test_unit_product_notifications_hub.py` | Product settings, notification IDs, the docs hub build |
| `test_unit_guides_srs_screenshots.py` | The user guide builder, the SRS tools, the screenshot engine |
| `test_integration_new_product.py` | Migrating a new product: every document type, own hub style, banned words, revision history |
| `test_integration_sentritec.py` | Sentritec rebuilt on the shared toolkit, the repo's links and paths, the skill zip, the browser |
| `helpers.py` | The sandbox (a temporary copy of the repo layout) and a test product |

The tests never change the real repo: what they build goes into a temporary
folder that is deleted afterwards.
