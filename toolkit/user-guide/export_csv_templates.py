#!/usr/bin/env python3
"""
Copy a product's CSV templates from its source code into user-guide/files/,
so a guide can offer the same file the app's "Download template" button gives.

    python toolkit/user-guide/export_csv_templates.py products/sentritec

The list is `csv_templates:` in the product's product.yml. Each entry names
the file, the repo it comes from (`repo:`, a name under `sources:`; the
prototype when left out), the source file inside it, and either the line that
opens the array of rows (`rows:`), the line that opens the object whose fields
are its columns, for a template that is only a header row (`columns:`), or the
line before the string that holds the whole file (`text:`).
Each is read straight from the source, never retyped,
so the guide's copy cannot drift from what the app downloads. Run it again
after a template changes in the code, then rebuild the guides.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import REPO, Product  # noqa: E402


def templates(product):
    """The csv_templates: entries as dicts (file, source, rows, columns or text)."""
    items = []
    for line in product.block('csv_templates'):
        text = re.sub(r'\s+#.*$', '', line).strip()
        if text.startswith('- '):
            items.append({})
            text = text[2:]
        key, _, value = text.partition(':')
        if items and value.strip():
            items[-1][key.strip()] = value.strip().strip('"').strip("'")
    return items


def array_body(src, start, end='].join'):
    i = src.index(start) + len(start)
    return src[i:src.index(end, i)]


def main():
    if len(sys.argv) < 2:
        sys.exit('Usage: export_csv_templates.py products/<product>')
    product = Product(sys.argv[1])
    out = product.dir / 'user-guide' / 'files'
    out.mkdir(exist_ok=True)
    items = templates(product)
    if not items:
        sys.exit(f'{product.yml_path} has no csv_templates: list')
    for t in items:
        src = (product.source(t.get('repo', 'prototype')) / t['source']).read_text(encoding='utf-8')
        start = t.get('rows') or t.get('columns') or t['text']
        if start not in src:
            sys.exit(f'{t["source"]}: "{start}" not found - the template moved; update csv_templates')
        if 'text' in t:
            # The whole file in one string literal, its lines joined by \n.
            m = re.search(r"'((?:[^'\\]|\\.)*)'", src[src.index(start) + len(start):])
            content = m.group(1).replace('\\n', '\n')
            (out / t['file']).write_text(content, encoding='utf-8', newline='\n')
            print(f'  wrote {(out / t["file"]).relative_to(REPO)}  ({content.count(chr(10)) - 1} example rows)')
            continue
        if 'columns' in t:
            # A header-only template: the object's own fields, in order (its
            # nested fields are indented further and are not columns).
            body = array_body(src, start, '\n}')
            rows = [','.join(re.findall(r'^  (\w+):', body, re.M))]
            (out / t['file']).write_text(rows[0] + '\n', encoding='utf-8', newline='\n')
            print(f'  wrote {(out / t["file"]).relative_to(REPO)}  (header row only)')
            continue
        body = array_body(src, start)
        rows = []
        if 'ALL_HEADERS.join' in body:
            headers = re.findall(r"'([^']*)'", array_body(src, 'const ALL_HEADERS = [', ']'))
            rows.append(','.join(headers))
        rows += re.findall(r"^\s*'([^']*)',?\s*$", body, re.M)
        (out / t['file']).write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
        print(f'  wrote {(out / t["file"]).relative_to(REPO)}  ({len(rows) - 1} example rows)')


if __name__ == '__main__':
    main()
