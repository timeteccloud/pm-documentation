#!/usr/bin/env python3
"""Build a product's public help site: its user guides only, for customers.

    python toolkit/user-guide/build_public.py products/sentritec

The site is written to products/<product>/public/ and deployed on its own
(for Sentritec, help.sentritec.io); the docs hub with every kind of document
stays internal. build_guides.py runs this after it builds the guides, so the
two never drift apart. Never edit public/ by hand: each build replaces it.

The guides are built by the shared builder from the same src/, with these
differences, set under public: in product.yml:
  url:         the site's address; used for sitemap.xml and robots.txt
  guide_list:  checked publishes only the guides checked in the live app
               (front matter checked:); all publishes every guide
  ask:         otus keeps the Ask button; none leaves it out
and always: no tabs row (All products, Home and the other kinds of document
are internal) and no "Not checked" labels. A link to a guide the site does not
publish keeps its words and loses the link. The site holds only the files its
pages use, and the build stops if a page links to anything outside it.
"""
import html
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import build_guides as bg  # noqa: E402  the shared guide builder
from product import Product  # noqa: E402


def run(product_dir):
    """Build the public site; True when every page was written and every link resolves."""
    product_dir = Path(product_dir).resolve()
    product = Product(product_dir)
    if not product.block('public'):
        sys.exit(f'{product.yml_path}: add a public: block (see toolkit/product.example.yml)')
    documents = [d.strip() for d in (product.setting('public', 'documents') or 'user-guide').split(',')]
    if documents != ['user-guide']:
        sys.exit(f'{product.yml_path}: public: documents: only user-guide can be published yet')
    site = product_dir / 'public'
    # Emptied, not removed: Windows will not remove a folder a shell or server has open.
    for old in site.glob('*') if site.exists() else []:
        shutil.rmtree(old) if old.is_dir() else old.unlink()
    guides_out = site / 'user-guide'
    guides_out.mkdir(parents=True)

    bg.configure(product_dir / 'user-guide')
    bg.TABS = ''
    bg.MARK_UNCHECKED = False
    bg.CHECKED_ONLY = product.setting('public', 'guide_list') != 'all'
    if product.setting('public', 'ask') != 'otus':
        bg.HEADER['ask'] = ''
        bg.OTUS = ''
    bg.OUT = guides_out
    guides = bg.guide_list()
    bg.PUBLISHED = {g['slug'] for g in bg.listed(guides)}
    print(f'Public site: {len(bg.PUBLISHED)} of {len(guides)} guides')
    ok = bg.build_all()

    pages = sorted(guides_out.glob('*.html'))
    if not pages:
        print('  no guide pages written')
        return False
    first = next(g['slug'] for g in guides if g['slug'] in bg.PUBLISHED and not g.get('parent'))
    (site / 'index.html').write_text(
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        f'<title>{html.escape(product.setting("name") or "")} Help</title>\n'
        f'<meta http-equiv="refresh" content="0; url=user-guide/{first}.html">\n'
        f'</head>\n<body><a href="user-guide/{first}.html">Open the user guide</a></body>\n</html>\n',
        encoding='utf-8', newline='\n')

    # Copy only the files the pages use: screenshots, figures, CSV templates, the icon.
    problems = []
    for page in pages:
        text = page.read_text(encoding='utf-8')
        for ref in set(re.findall(r'(?:src|href)="([^"#?]+)', text)):
            if re.match(r'[a-z]+:|//', ref) or re.search(r"[\s'+]", ref):
                continue                        # a web address, or a link the page's script makes
            target = (guides_out / ref).resolve()
            if target.exists():
                continue
            source = (product_dir / 'user-guide' / ref).resolve()
            if (ref.endswith('.html') or not source.is_file()
                    or not source.is_relative_to(product_dir) or 'public' in source.relative_to(product_dir).parts):
                problems.append(f'{page.name}: links outside the public site: {ref}')
                continue
            target = site / source.relative_to(product_dir)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)

    url = (product.setting('public', 'url') or '').rstrip('/')
    if url:
        locs = ''.join(f'<url><loc>{html.escape(url)}/user-guide/{p.name}</loc></url>' for p in pages)
        (site / 'sitemap.xml').write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</urlset>\n',
            encoding='utf-8', newline='\n')
        (site / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {url}/sitemap.xml\n',
                                         encoding='utf-8', newline='\n')
    for p in problems:
        print(f'  ERROR {p}')
    print(f'  wrote {site.relative_to(product_dir.parents[1])}/')
    return ok and not problems


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: build_public.py <products/<product>>')
    sys.exit(0 if run(sys.argv[1]) else 1)
