#!/usr/bin/env python3
"""Rebuild writing-srs-skill.zip from the files in this folder.

Run after changing anything in references/, SKILL.md, README.md, the
generator or the style gate:   python build_skill_zip.py
The zip holds one folder, writing-srs/, in the standard skill layout
(SKILL.md, references/, scripts/), ready to install as a skill.
"""
import os
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLKIT = os.path.join(HERE, '..', '..', '..', '..', 'toolkit', 'srs')
RULES = os.path.join(TOOLKIT, 'rules')       # the shared writing rules and methods
FILES = {                                   # path in the zip: source path
    'SKILL.md': os.path.join(HERE, 'SKILL.md'),
    'README.md': os.path.join(HERE, 'README.md'),
    'references/writing-rules.md': os.path.join(RULES, 'writing-rules.md'),
    'references/house-style.md': os.path.join(HERE, 'references', 'house-style.md'),
    'references/methods/behaviour.md': os.path.join(RULES, 'methods', 'behaviour.md'),
    'references/methods/rules-and-data.md': os.path.join(RULES, 'methods', 'rules-and-data.md'),
    'references/methods/logic-check.md': os.path.join(RULES, 'methods', 'logic-check.md'),
    'scripts/gen_srs_template.py': os.path.join(HERE, 'gen_srs_template.py'),
    'scripts/srs_engine.py': os.path.join(HERE, '..', '..', '..', '..', 'toolkit', 'srs', 'srs_engine.py'),
    'scripts/srs_page.py': os.path.join(HERE, '..', '..', '..', '..', 'toolkit', 'srs', 'srs_page.py'),
    'scripts/srs_style.py': os.path.join(TOOLKIT, 'srs_style.py'),
    'scripts/_srs_style.py': os.path.join(HERE, '..', '_srs_style.py'),
    'scripts/_last_updated.py': os.path.join(HERE, '..', '_last_updated.py'),
    'scripts/_changelog.py': os.path.join(HERE, '..', '_changelog.py'),
}

out = os.path.join(HERE, 'writing-srs-skill.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, src in FILES.items():
        z.write(src, 'writing-srs/' + name)
        print(f'  {name:<38} {sum(1 for _ in open(src, encoding="utf-8")):>5} lines')
print('ok', out)
