"""Read a product's product.yml.

Shared by the toolkit and by each product's scripts, so no script assumes it
sits inside a product's source repo. Only the simple form product.yml uses is
read (`key: value`, nested one level by indentation), so no YAML package is
needed.
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]      # pm-documentation/


class Product:
    def __init__(self, product_dir):
        self.dir = Path(product_dir).resolve()
        self.yml_path = self.dir / 'product.yml'
        self.yml = self.yml_path.read_text(encoding='utf-8')

    def block(self, key):
        """The indented lines under a top-level `key:`."""
        out, inside = [], False
        for line in self.yml.splitlines():
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            if not line[0].isspace():
                inside = line.split(':')[0].strip() == key
            elif inside:
                out.append(line)
        return out

    def source(self, name):
        """Absolute path of a source repo named under `sources:`."""
        for line in self.block('sources'):
            key, _, value = re.sub(r'\s+#.*$', '', line).partition(':')
            if key.strip() == name and value.strip():
                path = (REPO / value.strip()).resolve()
                if not path.exists():
                    raise SystemExit(f'sources.{name} points at {path}, which does not exist. '
                                     f'Clone it next to pm-documentation or fix {self.yml_path}.')
                return path
        raise SystemExit(f'{self.yml_path} has no sources.{name}')

    def prototype_frontend(self):
        return self.source('prototype') / 'frontend'
