#!/usr/bin/env python3
"""
Build the write-srs skill's assets/template-preview.html: what the unfilled
generator (assets/template.py) looks like once built.

    python toolkit/srs/build_template_preview.py

The template runs in a temporary neutral product (no product's name, logo or
colour), made from the skill's own starter files, with the current page shell
and diagram engine from toolkit/srs/. So the preview shows the current look and
nothing of any one product. Run it again after a change to the template or to
anything in toolkit/srs/.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent                    # toolkit/srs
REPO = HERE.parents[1]
SKILL = REPO / '.claude' / 'skills' / 'write-srs' / 'assets'
WORK = REPO / '.srs-template-preview'                      # removed after the run
NEUTRAL_PRODUCT = """name: Product name
owner: Owner
user_guide_sections:
  - Getting started
theme:
  brand: "#4b5563"
hub:
  name: Product
"""
INDEX = 'const TEMPLATES = [\n];\nconst DOC_TYPES = [\n];\n'


def main():
    product = WORK / 'product'
    srs = product / 'srs'
    out = SKILL / 'template-preview.html'
    try:
        for folder in (srs, product / 'house-style', product / 'user-guide'):
            folder.mkdir(parents=True, exist_ok=True)
        (product / 'product.yml').write_text(NEUTRAL_PRODUCT, encoding='utf-8')
        (product / 'index.html').write_text(INDEX, encoding='utf-8')
        shutil.copy(SKILL / 'house-style.example.md', product / 'house-style' / 'srs.md')
        shutil.copy(SKILL / '_glossary.example.py', srs / '_glossary.py')
        shutil.copy(SKILL / 'template.py', srs / 'gen_template_srs.py')
        env = dict(os.environ, SRS_TEMPLATE_PREVIEW='1')
        run = subprocess.run([sys.executable, 'gen_template_srs.py', str(out), '--inline'],
                             cwd=srs, env=env)
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
    if run.returncode:
        sys.exit(run.returncode)
    print(f'wrote {out.relative_to(REPO)}')


if __name__ == '__main__':
    main()
