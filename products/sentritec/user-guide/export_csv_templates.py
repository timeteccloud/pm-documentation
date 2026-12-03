#!/usr/bin/env python3
"""
Copy the prototype's CSV templates into docs/user-guide/files/, so a guide
can link the same file the app's "Download template" button gives.

    python docs/user-guide/export_csv_templates.py

Run it after a template changes in the prototype, then rebuild the guides.
The templates are read straight from the dialogs' source, never retyped,
so the guide's copy cannot drift from what the app downloads.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import _product  # noqa: E402  product.yml: where the prototype repo is

MODULES = _product.prototype_frontend() / 'src' / 'features' / 'user-admin' / 'modules'
OUT = HERE / 'files'

# (source file, array that holds the rows, file name the app downloads)
TEMPLATES = [
    ('users/dialogs/ImportUsersDialog.tsx', 'const TEMPLATE_CSV = [', 'users_template.csv'),
    ('doors/dialogs/ImportCredentialsDialog.tsx', 'const TEMPLATE_CSV = [', 'credentials_template.csv'),
    ('devices/ClaimDeviceDialog.tsx', 'const csv = [', 'claim-devices-template.csv'),
]


def array_body(src, start, end='].join'):
    i = src.index(start) + len(start)
    return src[i:src.index(end, i)]


def main():
    OUT.mkdir(exist_ok=True)
    for rel, start, name in TEMPLATES:
        src = (MODULES / rel).read_text(encoding='utf-8')
        if start not in src:
            sys.exit(f'{rel}: "{start}" not found - the template moved; update TEMPLATES')
        body = array_body(src, start)
        rows = []
        if 'ALL_HEADERS.join' in body:
            headers = re.findall(r"'([^']*)'", array_body(src, 'const ALL_HEADERS = [', ']'))
            rows.append(','.join(headers))
        rows += re.findall(r"^\s*'([^']*)',?\s*$", body, re.M)
        (OUT / name).write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
        print(f'  wrote {(OUT / name).relative_to(_product.REPO)}  ({len(rows) - 1} example rows)')


if __name__ == '__main__':
    main()
