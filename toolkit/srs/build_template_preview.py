#!/usr/bin/env python3
"""
Build the write-srs skill's assets/template-preview.html: what the unfilled
generator (assets/template.py) looks like once built.

    python toolkit/srs/build_template_preview.py

The template runs in a temporary neutral product (a placeholder logo, no product's
name or colour), made from the skill's own starter files, with the current page shell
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
user_guide_header:
  logo: logo.svg
"""
# Where a product's logo goes: a grey box reading "Logo".
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 32" role="img" aria-label="Logo"><rect x="1" y="1" width="118" height="30" rx="6" fill="#f3f4f6" stroke="#9ca3af" stroke-dasharray="4 3"/><text x="60" y="21" text-anchor="middle" font-family="sans-serif" font-size="13" fill="#6b7280">Logo</text></svg>'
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
        (product / 'logo.svg').write_text(LOGO, encoding='utf-8')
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
