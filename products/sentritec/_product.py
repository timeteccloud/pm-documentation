"""Read this product's product.yml.

Scripts in srs/ and user-guide/ import this to find the source repos instead of
assuming the docs sit inside the prototype repo. Only the simple `key: value`
form used in product.yml is read, so no YAML package is needed.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent          # products/<product>/
REPO = HERE.parents[1]                          # pm-documentation/
_YML = (HERE / 'product.yml').read_text(encoding='utf-8')


def source(name):
    """Absolute path of a source repo named under `sources:`."""
    block = re.search(r'^sources:\n((?:[ \t]+.*\n?)*)', _YML, re.M)
    m = block and re.search(rf'^\s+{re.escape(name)}:\s*([^#\n]+)', block.group(1), re.M)
    if not m:
        raise SystemExit(f'product.yml has no sources.{name}')
    path = (REPO / m.group(1).strip()).resolve()
    if not path.exists():
        raise SystemExit(f'sources.{name} points at {path}, which does not exist. '
                         f'Clone it next to pm-documentation or fix product.yml.')
    return path


def prototype_frontend():
    return source('prototype') / 'frontend'
