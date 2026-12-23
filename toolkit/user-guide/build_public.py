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
publish keeps its words and loses the link.

With one left list, the guides are in user-guide/ and the front page opens the
first. With user_guide_lists: (one list per portal), each list is in its own
folder, named by its id (help.sentritec.io/one/, /pass/), a link to another
list's guide goes to its folder, and the front page has a card for each list.
The switch between the lists, above the left list in the docs hub, is left out. The site holds only the files its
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

    bg.configure(product_dir / 'user-guide')
    bg.TABS = ''
    bg.NOTICE = ''              # the internal-use footer is for the docs hub only
    bg.MARK_UNCHECKED = False
    bg.CHECKED_ONLY = product.setting('public', 'guide_list') != 'all'
    if product.setting('public', 'ask') != 'otus':
        bg.HEADER['ask'] = ''
        bg.OTUS = ''
    # One list: the guides are in user-guide/. More (user_guide_lists:): each in its own folder.
    bg.LIST_DIRS = bool(bg.LISTS)
    bg.LIST_SWITCH = False                  # each list has its own address; the front page links to both
    bg.OUT = site if bg.LISTS else site / 'user-guide'
    folders = [site / lst['id'] for lst in bg.LISTS] or [bg.OUT]
    for folder in folders:
        folder.mkdir(parents=True)
    guides = bg.guide_list()
    bg.PUBLISHED = {g['slug'] for g in bg.listed(guides)}
    print(f'Public site: {len(bg.PUBLISHED)} of {len(guides)} guides')
    ok = bg.build_all()

    pages = sorted(p for folder in folders for p in folder.glob('*.html'))
    if not pages:
        print('  no guide pages written')
        return False
    (site / 'index.html').write_text(home_page(product, guides), encoding='utf-8', newline='\n')

    # Copy only the files the pages use: screenshots, figures, CSV templates, the icon.
    # A file's path from the page is the same as from user-guide/, so it lands beside the page.
    problems = []
    for page in pages:
        text = page.read_text(encoding='utf-8')
        for ref in set(re.findall(r'(?:src|href)="([^"#?]+)', text)):
            if re.match(r'[a-z]+:|//', ref) or re.search(r"[\s'+]", ref):
                continue                        # a web address, or a link the page's script makes
            target = (page.parent / ref).resolve()
            if target.exists():
                continue
            source = (product_dir / 'user-guide' / ref).resolve()
            if (ref.endswith('.html') or not source.is_file()
                    or not source.is_relative_to(product_dir) or 'public' in source.relative_to(product_dir).parts):
                problems.append(f'{page.relative_to(site).as_posix()}: links outside the public site: {ref}')
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)

    url = (product.setting('public', 'url') or '').rstrip('/')
    if url:
        locs = ''.join(f'<url><loc>{html.escape(url)}/{p.relative_to(site).as_posix()}</loc></url>'
                       for p in pages)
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


def home_page(product, guides):
    """The site's front page. One list: straight to its first guide. More: a card
    for each list (its name and summary) that opens its first guide."""
    name = html.escape(product.setting('hub', 'name') or product.setting('name') or '')
    firsts = []
    for lst in bg.LISTS or [None]:
        first = next((g for g in guides if g['slug'] in bg.PUBLISHED and not g.get('parent')
                      and bg.list_of(g) is lst), None)
        if first:
            firsts.append((lst, f'{lst["id"] if lst else "user-guide"}/{first["slug"]}.html'))
    if len(firsts) == 1:
        return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                f'<title>{name} Help</title>\n'
                f'<meta http-equiv="refresh" content="0; url={firsts[0][1]}">\n'
                f'</head>\n<body><a href="{firsts[0][1]}">Open the user guide</a></body>\n</html>\n')
    root = re.search(r':root\{[^}]*\}', bg.CSS).group(0)      # the guides' colours
    icon = product.setting('hub', 'icon') or product.setting('hub', 'logo')
    icon = f'<link rel="icon" type="image/svg+xml" href="{html.escape(icon)}">\n' if icon else ''
    h = bg.HEADER
    brand = h.get('logo') or f'<span>{html.escape(h["name"])}</span>'
    if h.get('home'):
        brand = f'<a class="brand" href="{html.escape(h["home"])}" aria-label="Website">{brand}</a>'
    else:
        brand = f'<span class="brand">{brand}</span>'
    login = f'<a class="btn" href="{html.escape(h["login"])}">Log In</a>' if h.get('login') else ''
    support = bg.support_button(h.get('support')).replace('class="btn support"', 'class="btn"')
    cards = ''.join(f'<a class="card" href="{href}"><b>{html.escape(lst["name"])}</b>'
                    f'<span>{html.escape(lst["summary"])}</span></a>' for lst, href in firsts)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} Help</title>
{icon}<meta name="description" content="Help for {name}: {', '.join(html.escape(l['name']) for l, _ in firsts)}.">
<!-- Built by toolkit/user-guide/build_public.py. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<style>{root}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15.5px/1.6 'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif}}
header{{display:flex;align-items:center;justify-content:space-between;gap:16px;height:64px;padding:0 max(16px,calc((100% - 960px)/2));background:var(--soft);border-bottom:1px solid var(--line)}}
.brand{{display:flex;align-items:center;color:var(--ink);font-weight:700;text-decoration:none}}
.brand svg{{height:24px;width:auto}}
.acts{{display:flex;gap:8px}}
.btn{{padding:7px 14px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font-size:14px;font-weight:500;text-decoration:none;white-space:nowrap}}
.btn:hover{{border-color:var(--brand-dot)}}
main{{max-width:960px;margin:0 auto;padding:72px 16px 96px}}
h1{{margin:0 0 8px;font-size:32px;line-height:1.25}}
main>p{{margin:0 0 40px;color:var(--muted)}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px}}
.card{{display:block;padding:24px;border:1px solid var(--line);border-radius:12px;color:var(--ink);text-decoration:none;transition:border-color .15s,box-shadow .15s}}
.card:hover{{border-color:var(--brand-dot);box-shadow:0 2px 8px rgba(29,35,48,.06)}}
.card b{{display:block;margin-bottom:6px;font-size:18px;color:var(--link)}}
.card span{{color:var(--muted)}}
@media (max-width:520px){{.acts .btn:last-child:not(:first-child){{display:none}}h1{{font-size:26px}}main{{padding-top:40px}}}}
</style>
</head>
<body>
<header>{brand}<div class="acts">{login}{support}</div></header>
<main>
<h1>{name} Help</h1>
<p>Choose where you need help.</p>
<div class="cards">{cards}</div>
</main>
</body>
</html>
"""


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: build_public.py <products/<product>>')
    sys.exit(0 if run(sys.argv[1]) else 1)
