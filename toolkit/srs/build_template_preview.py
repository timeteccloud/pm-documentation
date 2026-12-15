#!/usr/bin/env python3
"""
Build the write-srs skill's assets/template-preview.html: what the unfilled
generator (assets/template.py) looks like once built.

    python toolkit/srs/build_template_preview.py [products/<product>]

The template runs from the product's srs/ folder (default products/sentritec),
where it finds the product's settings and glossary, with the current page
shell and diagram engine from toolkit/srs/. So the preview always matches the
SRSs in the hub. Run it again after a change to the template or to anything
in toolkit/srs/.
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent                    # toolkit/srs
REPO = HERE.parents[1]
SKILL = REPO / '.claude' / 'skills' / 'write-srs' / 'assets'
COPY = '_gen_template_preview.py'                          # removed after the run


def main():
    product = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / 'products' / 'sentritec'
    srs = (product if product.is_absolute() else REPO / product) / 'srs'
    if not srs.is_dir():
        sys.exit(f'No srs/ folder in {product}.')
    copy = srs / COPY
    out = SKILL / 'template-preview.html'
    copy.write_text((SKILL / 'template.py').read_text(encoding='utf-8'), encoding='utf-8')
    try:
        # The layout lists the template alone, not the product's SRSs.
        env = dict(os.environ, SRS_TEMPLATE_PREVIEW='1')
        run = subprocess.run([sys.executable, COPY, str(out), '--inline'], cwd=srs, env=env)
    finally:
        copy.unlink(missing_ok=True)
    if run.returncode:
        sys.exit(run.returncode)
    print(f'wrote {out.relative_to(REPO)}')


if __name__ == '__main__':
    main()
