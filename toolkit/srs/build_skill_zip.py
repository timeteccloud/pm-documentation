#!/usr/bin/env python3
"""Build write-srs-skill.zip, for writing an SRS from another Claude account.

    python toolkit/srs/build_skill_zip.py products/<product> [out.zip]

The zip holds one folder, write-srs/, in the standard skill layout: the
write-srs skill (SKILL.md, references/, assets/), the product's house style
as references/house-style.md, and the code in this folder as scripts/. The
generator runs on its own from it. The zip is built when it is needed and
never committed: it would go stale the next time a rule changes.
"""
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))           # toolkit/srs
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
SKILL = os.path.join(ROOT, '.claude', 'skills', 'write-srs')


def files(product_dir):
    """{path in the zip: source path}."""
    out = {'SKILL.md': os.path.join(SKILL, 'SKILL.md'),
           'README.md': os.path.join(HERE, 'README.md'),
           'references/house-style.md': os.path.join(product_dir, 'house-style', 'srs.md')}
    for sub in ('references', 'assets'):
        for folder, _, names in os.walk(os.path.join(SKILL, sub)):
            for name in names:
                src = os.path.join(folder, name)
                out[os.path.relpath(src, SKILL).replace(os.sep, '/')] = src
    for name in ('srs_engine.py', 'srs_page.py', 'srs_style.py',
                 'last_updated.py', 'changelog.py'):
        out['scripts/' + name] = os.path.join(HERE, name)
    # The generator imports the glossary as _glossary; the starter takes its place.
    out['scripts/_glossary.py'] = os.path.join(SKILL, 'assets', '_glossary.example.py')
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit('Usage: build_skill_zip.py products/<product> [out.zip]')
    product_dir = os.path.abspath(sys.argv[1])
    out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else 'write-srs-skill.zip')
    todo = files(product_dir)
    missing = [src for src in todo.values() if not os.path.exists(src)]
    if missing:
        sys.exit('Not found: ' + ', '.join(missing))
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, src in sorted(todo.items()):
            z.write(src, 'write-srs/' + name)
            print(f'  {name}')
    print('ok', out)


if __name__ == '__main__':
    main()
