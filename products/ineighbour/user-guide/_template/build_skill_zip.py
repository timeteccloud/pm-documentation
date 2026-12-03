#!/usr/bin/env python3
"""Rebuild the shareable skill from the files in this folder.

Run after changing SKILL.md, README.md, the template, the style guide, the
example guide or build_guides.py:   python build_skill_zip.py

It writes to docs/user-guide-inb/share/, the only things to send to another team:
  writing-ineighbour-user-guide/        the skill as a plain folder
  ineighbour-user-guide-skill.zip       the same folder, zipped
  i-neighbour-guides/                   the guide folder support continues: every guide's
                                        source, screenshots and built page, with the builder
  i-neighbour-guides.zip                the same folder, zipped
  HANDOVER.md                           the cover note for the team (from HANDOVER.md here)
All of these are built: never edit them; edit the sources here and run this again.
Do not send this _template folder: the builder and the example live elsewhere.
"""
import os
import shutil
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                # docs/user-guide-inb
FILES = {                                   # path in the zip: source path
    'SKILL.md': os.path.join(HERE, 'SKILL.md'),
    'README.md': os.path.join(HERE, 'README.md'),
    'references/style-guide.md': os.path.join(HERE, 'references', 'style-guide.md'),
    'assets/guide-template.md': os.path.join(HERE, 'guide-template.md'),
    'examples/book-key-collection.md': os.path.join(ROOT, 'src', 'book-key-collection.md'),
    'scripts/build_guides.py': os.path.join(ROOT, 'build_guides.py'),
    # Claude Code only: copy into .claude/agents/ (see README).
    'agents/ineighbour-guide-writer.md': os.path.join(HERE, 'ineighbour-guide-writer.md'),
}

SKILL = 'writing-ineighbour-user-guide'
SHARE = os.path.join(ROOT, 'share')
folder = os.path.join(SHARE, SKILL)
shutil.rmtree(folder, ignore_errors=True)
for name, src in FILES.items():
    os.makedirs(os.path.dirname(os.path.join(folder, name)), exist_ok=True)
    shutil.copyfile(src, os.path.join(folder, name))
    print(f'  {name:<36} {sum(1 for _ in open(src, encoding="utf-8")):>5} lines')

out = os.path.join(SHARE, 'ineighbour-user-guide-skill.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for name in FILES:
        z.write(os.path.join(folder, name), SKILL + '/' + name)
shutil.copyfile(os.path.join(HERE, 'HANDOVER.md'), os.path.join(SHARE, 'HANDOVER.md'))

# The guide folder, laid out as the skill expects it (SKILL.md, "The guide folder").
GUIDES = 'i-neighbour-guides'
gdir = os.path.join(SHARE, GUIDES)
shutil.rmtree(gdir, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'src'), os.path.join(gdir, 'src'))
shutil.copytree(os.path.join(ROOT, 'ui'), os.path.join(gdir, 'ui'))
os.makedirs(os.path.join(gdir, 'references'))
shutil.copyfile(os.path.join(HERE, 'references', 'style-guide.md'),
                os.path.join(gdir, 'references', 'style-guide.md'))
shutil.copyfile(os.path.join(ROOT, 'build_guides.py'), os.path.join(gdir, 'build_guides.py'))
for f in os.listdir(ROOT):
    if f.endswith('.html'):
        shutil.copyfile(os.path.join(ROOT, f), os.path.join(gdir, f))
gzip = os.path.join(SHARE, GUIDES + '.zip')
with zipfile.ZipFile(gzip, 'w', zipfile.ZIP_DEFLATED) as z:
    for base, _, names in os.walk(gdir):
        for n in names:
            full = os.path.join(base, n)
            z.write(full, os.path.join(GUIDES, os.path.relpath(full, gdir)))
print('ok', folder)
print('ok', out)
print('ok', gdir)
print('ok', gzip)
print('ok', os.path.join(SHARE, 'HANDOVER.md'))
