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

    def setting(self, *keys):
        """The value at a nested key, e.g. setting('screenshots', 'prototype', 'app'),
        or None if product.yml does not set it."""
        stack = []                                  # (indent, key) of the lines above
        for line in self.yml.splitlines():
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            indent = len(line) - len(line.lstrip())
            key, _, value = re.sub(r'\s+#.*$', '', line.strip()).partition(':')
            while stack and stack[-1][0] >= indent:
                stack.pop()
            stack.append((indent, key.strip()))
            if tuple(k for _, k in stack) == keys:
                return value.strip() or None
        return None

    def _prototype_setting(self, key, what):
        value = self.setting('screenshots', 'prototype', key)
        if value is None:
            raise SystemExit(f'{self.yml_path} has no screenshots: prototype: {key}: ({what}).')
        return value

    def prototype_app(self):
        """The folder in the prototype repo that holds the app (screenshots: prototype: app:)."""
        app = self._prototype_setting('app', 'the folder in the prototype repo that holds the '
                                      'app, "." for the repo itself')
        return (self.source('prototype') / app).resolve()

    def prototype_build(self):
        """The build the screenshots are taken from: (command, output folder).
        The command is run inside prototype_app(); the output is inside it too."""
        command = self._prototype_setting('build', 'the command that builds the app')
        output = self._prototype_setting('output', 'the folder the build writes, inside the app')
        return command, self.prototype_app() / output

    def build_hint(self):
        """One line telling the reader how to make the build."""
        command, _ = self.prototype_build()
        return f'In {self.prototype_app()}, run: {command}'
