#!/usr/bin/env python3
"""Start a new version of a confirmed SRS, in one step.

    python new_version.py org-admin-users-srs.html v0.3

1. Archives the current page as versions/<page>-<old version>.html, so the
   version picker in docs/index.html can still open it, highlights included.
2. In docs/index.html, sets the page's `version:` to the new version and adds
   the archived copy to the top of its `versions:` list.
3. Re-runs the page's generator, so the new version starts from the current
   text: the highlights and the Revision history count clear. The history
   itself is kept, grouped under the old version.

It stops without changing anything if the page is a draft, the new version is
already in use, or the archive file already exists.
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, '..', 'index.html')


def generator_for(page):
    """gen_<module>_srs.py for org-admin-<module>-srs.html; the primer by name."""
    if page == 'access-control-structure.html':
        return 'gen_access_structure.py'
    m = re.fullmatch(r'org-admin-(.+)-srs\.html', page)
    return f"gen_{m.group(1).replace('-', '_')}_srs.py" if m else None


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    page, new = sys.argv[1], sys.argv[2]
    text = open(INDEX, encoding='utf-8').read()
    at = text.find(f"file: 'srs/{page}'")
    if at < 0:
        sys.exit(f'{page} is not listed in docs/index.html.')
    end = text.find('sections:', at)
    entry = text[at:end]
    if re.search(r'\bdraft:\s*true', entry):
        sys.exit(f'{page} is a draft. Only a confirmed SRS has versions.')
    m = re.search(r"\bversion:\s*'([^']+)'", entry)
    old = m.group(1) if m else 'v0.1'
    if new == old or f"version: '{new}'" in entry:
        sys.exit(f'{new} is already used by {page}.')
    gen = generator_for(page)
    if not gen or not os.path.exists(os.path.join(HERE, gen)):
        sys.exit(f'No generator found for {page} (looked for {gen}).')
    archive = f"versions/{page.replace('.html', '')}-{old}.html"
    if os.path.exists(os.path.join(HERE, archive)):
        sys.exit(f'{archive} already exists. Nothing was changed.')

    # 1. Archive the current page.
    os.makedirs(os.path.join(HERE, 'versions'), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, page), os.path.join(HERE, archive))

    # 2. Point docs/index.html at the new version and list the archive.
    item = f"{{ version: '{old}', file: 'srs/{archive}' }}"
    if m:
        entry = entry.replace(m.group(0), f"version: '{new}'", 1)
    else:
        entry = entry.replace(f"file: 'srs/{page}',", f"file: 'srs/{page}',\n        version: '{new}',", 1)
    if re.search(r'\bversions:\s*\[', entry):
        entry = re.sub(r'(\bversions:\s*\[)\s*', lambda v: v.group(1) + item + ', ', entry, count=1)
    else:
        entry = entry.replace(f"version: '{new}',", f"version: '{new}',\n        versions: [{item}],", 1)
    with open(INDEX, 'w', encoding='utf-8', newline='') as f:
        f.write(text[:at] + entry + text[end:])

    # 3. Regenerate: the new version starts from the current text.
    subprocess.run([sys.executable, gen, page, '--inline'], cwd=HERE, check=True)
    print(f'{page}: {old} archived as {archive}; now {new}.')


if __name__ == '__main__':
    main()
