#!/usr/bin/env python3
"""
Build the main docs hub, hub/index.html, from toolkit/hub/main.html.

    python toolkit/hub/build_main_hub.py

The main hub has a card per product, a filter by category and a search
across every product's documents; a card opens that product's own hub
(products/<product>/index.html, built by build_hub.py). Run it again after
a product hub changes, so the counts and the search stay current.

Each product in products/ gives its card from its product.yml:
  hub: name            the card's title; the product's name when not set
  hub: summary         one line under the title
  hub: category        the filter it is listed under
  hub: url             where its hub is published; while empty, the card
                       links to products/<product>/index.html in this repo
  hub: icon / logo     the card's icon
  theme: brand         the card's colour
Its counts and search entries come from its index.html (TEMPLATES and
DOC_TYPES). Products not in this repo yet, the main hub's own address, its
Contact Support address, the website its logo opens and its Ask button (Otus)
are in toolkit/hub/main.yml.
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import REPO, Product  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'assistant'))
import otus_panel  # noqa: E402
import internal_notice  # noqa: E402

HERE = Path(__file__).resolve().parent
SHELL = HERE / 'main.html'
OUT = REPO / 'hub' / 'index.html'


def tint(hex_colour, white):
    h = hex_colour.lstrip('#')
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{round(c + (255 - c) * white):02x}' for c in rgb)


def main_settings():
    """main.yml: the main hub's url, support address, Ask setting and suggested
    questions, and the products not in this repo."""
    url, support, home, ask, questions, products, current, block = '', '', '', '', [], [], None, None
    for line in (HERE / 'main.yml').read_text(encoding='utf-8').splitlines():
        text = re.sub(r'\s+#.*$', '', line).rstrip()
        if not text.strip() or text.lstrip().startswith('#'):
            continue
        indent = len(text) - len(text.lstrip())
        key, _, value = text.strip().partition(':')
        key, value = key.strip(), value.strip().strip('"\'')
        if indent == 0:
            block = key
        if block == 'otus_suggestions' and text.strip().startswith('- '):
            questions.append(text.strip()[2:].strip().strip('"\''))
        elif indent == 0 and key == 'home':
            home = value
        elif indent == 0 and key == 'ask':
            ask = value
        elif indent == 0 and key == 'url':
            url = value
        elif indent == 0 and key == 'support':
            support = value
        elif indent == 2 and block == 'products':
            current = {'name': key}
            products.append(current)
        elif indent == 4 and current is not None:
            current[key] = value
    return url, support, home, ask, questions, products


def value(entry, key):
    """A string field of one TEMPLATES entry, in single or double quotes."""
    m = re.search(key + r""":\s*(['"])((?:\\.|(?!\1).)*)\1""", entry)
    return re.sub(r'\\(.)', r'\1', m.group(2)) if m else None


def documents(index_html):
    """[kind name, count, kind id] per kind of document, and every listed document as
    [label, kind name, file], from a product hub's TEMPLATES and DOC_TYPES."""
    text = index_html.read_text(encoding='utf-8')
    kinds = dict(re.findall(r"id: '([^']+)', name: '([^']+)'", text[text.index('const DOC_TYPES = ['):]))
    block = text[text.index('const TEMPLATES = ['):text.index('const DOC_TYPES = [')]
    docs = []
    for entry in re.split(r'\n {6}\{', block)[1:]:
        if re.search(r'\bdeprecated:\s*true', entry):
            continue
        label, file, folder = (value(entry, k) for k in ('label', 'file', 'folder'))
        if label and file:
            docs.append([label, kinds.get(folder or 'mailers', 'Documents'), file])
    counts = [[name, sum(d[1] == name for d in docs), kid] for kid, name in kinds.items()]
    return [c for c in counts if c[1]], docs


def product_card(folder):
    p = Product(folder)
    s = lambda *k: p.setting(*k) or ''  # noqa: E731
    brand = s('theme', 'brand').strip('"\'') or '#3d3935'
    icon = s('hub', 'icon') or s('hub', 'logo')
    rel = f'../products/{folder.name}/'
    counts, docs = documents(folder / 'index.html') if (folder / 'index.html').exists() else ([], [])
    return {
        'name': s('hub', 'name') or s('name'),
        'category': s('hub', 'category'),
        'summary': s('hub', 'summary'),
        'url': s('hub', 'url') or rel + 'index.html',
        'icon': rel + icon if icon else '',
        'colour': brand, 'soft': tint(brand, .93),
        'counts': counts, 'docs': docs,
    }


def build():
    _, support, home, ask, questions, external = main_settings()
    cards = [product_card(f) for f in sorted((REPO / 'products').iterdir()) if (f / 'product.yml').exists()]
    for e in external:
        cards.append({'name': e['name'], 'category': e.get('category', ''), 'summary': e.get('summary', ''),
                      'url': e.get('url', ''), 'icon': '', 'colour': '#737985', 'soft': '#f1f2f4',
                      'counts': [], 'docs': []})
    data = json.dumps(cards, ensure_ascii=False, indent=2).replace('</', '<\\/')
    href = support if re.match(r'[a-z]+:', support) else f'mailto:{support}'
    button = f'<a class="btn support" href="{html.escape(href)}">Contact Support</a>' if support else ''
    otus = ask == 'otus'
    page = (SHELL.read_text(encoding='utf-8').replace('{{PRODUCTS}}', data).replace('{{SUPPORT}}', button)
            .replace('{{NOTICE}}', internal_notice.footer())
            .replace('{{HOME}}', html.escape(home or './'))
            .replace('{{ASK}}', otus_panel.ask_button() if otus else '')
            .replace('{{OTUS}}', otus_panel.panel(questions) if otus else ''))
    if '{{' in page:
        sys.exit('main.html has a placeholder build_main_hub.py does not fill: '
                 + re.search(r'\{\{\w+\}\}', page).group(0))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding='utf-8', newline='\n')
    print(f'  wrote {OUT.relative_to(REPO)}  ({len(cards)} products)')


if __name__ == '__main__':
    build()
