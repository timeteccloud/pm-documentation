#!/usr/bin/env python3
"""
Build the write-user-guide skill's assets/template-preview.html: what the
guide template (assets/template.md) looks like once built.

    python toolkit/user-guide/build_template_preview.py

The template is built by the real guide builder, in a temporary neutral
product (a placeholder logo, no product's name or colour), so the preview shows the current
look and nothing of any one product. The template's example screenshot does
not exist, so a grey placeholder stands in for it.
Every image is embedded, so the page opens on its own. Run it again after a
change to the template, the builder or user-guide.css.
"""
import base64
import io
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent                    # toolkit/user-guide
REPO = HERE.parents[1]
SKILL = REPO / '.claude' / 'skills' / 'write-user-guide' / 'assets'
SLUG = 'template-preview'
NEUTRAL_PRODUCT = """name: Product name
owner: Owner
top_admin_role: Top admin role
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


def placeholder(width=1200, height=640):
    """A grey WebP saying where a screenshot goes, at 2x like a real shot."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (width, height), '#f6f7f9')
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, width - 1, height - 1], outline='#d5d8de', width=4)
    d.text((width // 2, height // 2), 'Screenshot of the step', fill='#8a909b', anchor='mm',
           font_size=44)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=80)
    return buf.getvalue()


def main():
    template = (SKILL / 'template.md').read_text(encoding='utf-8')
    work = Path(tempfile.mkdtemp(prefix='guide-preview-'))
    try:
        demo = work / 'products' / 'product'
        guide = demo / 'user-guide'
        (guide / 'src').mkdir(parents=True)
        # A neutral product, not a real one: the template's preview has no
        # product's name, logo or colour.
        (demo / 'product.yml').write_text(NEUTRAL_PRODUCT, encoding='utf-8')
        (demo / 'logo.svg').write_text(LOGO, encoding='utf-8')
        # A template is never checked in the live app; the preview leaves out the
        # Not checked label so the page reads like a finished guide.
        shown = template.replace('\n---\n', '\nchecked: live\n---\n', 1)
        (guide / 'src' / f'{SLUG}.md').write_text(shown, encoding='utf-8')
        for src in re.findall(r'!\[[^\]]*\]\(([^)\s]+)\)', template):
            shot = guide / src
            shot.parent.mkdir(parents=True, exist_ok=True)
            shot.write_bytes(placeholder())
        result = subprocess.run([sys.executable, str(HERE / 'build_guides.py'), str(guide), SLUG],
                                capture_output=True, text=True, encoding='utf-8')
        page_file = guide / f'{SLUG}.html'
        if not page_file.exists():
            sys.exit('The template did not build:\n' + result.stdout + result.stderr)
        page = page_file.read_text(encoding='utf-8')

        def embed(m):
            path = guide / m.group(1)
            if not path.exists():
                return m.group(0)
            data = base64.b64encode(path.read_bytes()).decode()
            return f'src="data:image/webp;base64,{data}"'
        page = re.sub(r'src="(ui/[^"]+\.webp)"', embed, page)
        out = SKILL / 'template-preview.html'
        out.write_text(page, encoding='utf-8', newline='\n')
        print(f'wrote {out.relative_to(REPO)}')
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
