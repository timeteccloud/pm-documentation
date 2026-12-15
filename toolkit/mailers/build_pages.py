#!/usr/bin/env python3
"""
Build a page for every mailer, in the user guides' style, so the docs hub's
Mailer Templates tab works as its User Guide tab does.

    python toolkit/mailers/build_pages.py products/sentritec

Each mailer listed under Mailer Templates in the product's index.html
(TEMPLATES, no folder:) gets products/<product>/mailer-templates/<name>.html:
the guides' top bar and tabs row, a left list of every mailer under its
category (deprecated ones last), the mailer's name and description, a
Template / Example switch and the whole email, and its details on the right.
The email itself stays in mailers/ and is shown as it is. Run it again after
a mailer or its TEMPLATES entry changes.
"""
import html
import json
import re
import sys
from pathlib import Path

TOOLKIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLKIT / 'user-guide'))
sys.path.insert(0, str(TOOLKIT / 'hub'))
import build_guides as bg  # noqa: E402
from build_main_hub import value  # noqa: E402

OUT_DIR = 'mailer-templates'


def mailers(index_html):
    """The mailers in TEMPLATES, in the list's order."""
    text = index_html.read_text(encoding='utf-8').replace('\r\n', '\n')
    block = text[text.index('const TEMPLATES = ['):text.index('const DOC_TYPES = [')]
    out = []
    for entry in re.split(r'\n {6}\{', block)[1:]:
        if value(entry, 'folder'):
            continue
        file = value(entry, 'file')
        if not file:
            continue
        out.append({
            'slug': Path(file).stem,
            'file': file,
            'example': value(entry, 'example') or '',
            'label': value(entry, 'label') or Path(file).stem,
            'category': value(entry, 'category') or 'Other',
            'description': value(entry, 'description') or '',
            'deprecated': bool(re.search(r'\bdeprecated:\s*true', entry)),
        })
    return out


def split_cta(description):
    """'… CTA: Sign in.' -> ('…', 'Sign in')."""
    m = re.search(r'\s*CTA:\s*(.+?)\.?\s*$', description)
    if not m:
        return description, ''
    return description[:m.start()].strip(), m.group(1).strip()


def nav(items, current):
    out, cat = [], None
    live = [m for m in items if not m['deprecated']]
    for m in live + [m for m in items if m['deprecated']]:
        group = 'Deprecated' if m['deprecated'] else m['category']
        if group != cat:
            cat = group
            out.append(f'<p class="nav-section">{html.escape(group)}</p>')
        on = ' class="on" aria-current="page"' if m['slug'] == current else ''
        name = re.sub(r'\s*\(Deprecated\)$', '', m['label'])
        out.append(f'<a href="{m["slug"]}.html"{on}>{html.escape(name)}</a>')
    return ''.join(out)


PAGE_CSS = """
.mp-bar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 16px}
.mp-open{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font-size:13.5px;font-weight:500;text-decoration:none}
.mp-open:hover{background:var(--brand-soft);text-decoration:none}
.mp-open svg{width:14px;height:14px}
.mp-views{display:inline-flex;gap:2px;padding:3px;margin:0;border:1px solid var(--line);border-radius:9px;background:var(--soft)}
.mp-views button{height:30px;padding:0 14px;border:0;border-radius:6px;background:none;font:inherit;font-size:13.5px;font-weight:500;color:var(--muted);cursor:pointer}
.mp-views button:hover:not(:disabled){color:var(--ink)}
.mp-views button.on{background:var(--bg);color:var(--ink);box-shadow:0 1px 2px rgba(16,24,40,.1)}
.mp-views button:disabled{opacity:.45;cursor:not-allowed}
.mail-frame{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--soft)}
.mail-frame iframe{display:block;width:100%;height:640px;border:0;overflow:hidden}
/* No right-hand column: the email takes its room. */
@media (min-width:1201px){.layout>main{grid-column:2 / 4}}
"""

PAGE_JS = """
(function(){
  var frame=document.querySelector('.mail-frame iframe'),views=document.querySelector('.mp-views');
  if(!frame||!views)return;
  // The email is written into the frame (srcdoc), so the page can measure it even
  // when opened as a file, and the frame grows to the whole email: no inner scrolling.
  function fit(){try{var d=frame.contentDocument;frame.style.height=Math.max(d.documentElement.scrollHeight,d.body.scrollHeight)+'px';}catch(e){}}
  frame.addEventListener('load',function(){
    fit();setTimeout(fit,300);
    try{[].forEach.call(frame.contentDocument.images,function(i){i.addEventListener('load',fit);});}catch(e){}
  });
  addEventListener('resize',fit);
  var key='mailer-view';
  function show(mode){
    var b=views.querySelector('[data-mode="'+mode+'"]');if(!b||b.disabled)mode='template',b=views.querySelector('[data-mode="template"]');
    views.querySelectorAll('button').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',String(on));});
    frame.srcdoc=MAIL[b.dataset.mode];
    var open=document.querySelector('.mp-open');if(open)open.href=b.dataset.src;
    try{localStorage.setItem(key,mode);}catch(e){}
  }
  views.addEventListener('click',function(e){var b=e.target.closest('button[data-mode]');if(b&&!b.disabled)show(b.dataset.mode);});
  var saved='template';try{saved=localStorage.getItem(key)||'template';}catch(e){}
  show(saved);
})();
"""


def email(path):
    """A mailer's HTML for the page's frame, its relative links pointing at mailers/."""
    if not path.exists():
        return ''
    text = path.read_text(encoding='utf-8')
    base = '<base href="../mailers/">'
    return re.sub(r'<head[^>]*>', lambda h: h.group(0) + base, text, count=1) if '<head' in text else base + text


def build_page(m, items, tabs, product_name):
    summary = m['description']
    # "DEPRECATED — no longer sent. …" reads "No longer sent. …" under the Deprecated crumb.
    summary = re.sub(r'^DEPRECATED\s*[—-]+\s*(.)', lambda x: x.group(1).upper(), summary)
    name = re.sub(r'\s*\(Deprecated\)$', '', m['label'])
    src = '../' + m['file']
    example = ('../' + m['example']) if m['example'] else ''
    txt = Path(m['file']).with_suffix('.txt').as_posix()
    root = bg.HERE.parent
    mail = json.dumps({'template': email(root / m['file']),
                       'example': email(root / m['example']) if m['example'] else ''},
                      ensure_ascii=False).replace('</', '<\\/')
    views = ('<div class="mp-views" role="group" aria-label="Show the mailer as">'
             f'<button type="button" data-mode="template" data-src="{html.escape(src)}">Template</button>'
             f'<button type="button" data-mode="example" data-src="{html.escape(example)}"'
             + ('' if example else ' disabled title="This mailer has no example"') + '>Example</button></div>'
             f'<a class="mp-open" href="{html.escape(src)}" target="_blank" rel="noopener">'
             f'{bg.icon("arrow-up-right")}Open in new tab</a>')
    search = json.dumps([{'t': re.sub(r'\s*\(Deprecated\)$', '', x['label']), 'u': x['slug'] + '.html',
                          's': split_cta(x['description'])[0], 'h': []} for x in items],
                        ensure_ascii=False).replace('</', '<\\/')
    markdown = '../' + txt if (bg.HERE.parent / txt).exists() else ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(name)} | Mailer Templates | {html.escape(product_name)}</title>
{bg.ICON}<meta name="description" content="{html.escape(summary)}">
<!-- Built by toolkit/mailers/build_pages.py from {html.escape(m['file'])} and its TEMPLATES entry. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
<style>{bg.CSS}{PAGE_CSS}</style>
<script>
try{{if(window.self!==window.top)document.documentElement.classList.add('embedded');}}catch(e){{document.documentElement.classList.add('embedded');}}
</script>
</head>
<body>
{bg.topbar_html(markdown)}
{tabs}
<div class="layout">
<nav class="side" aria-label="Mailer templates">{nav(items, m['slug'])}</nav>
<main>
<p class="crumbs"><span>Mailer Templates</span><span>{html.escape('Deprecated' if m['deprecated'] else m['category'])}</span></p>
<h1>{html.escape(name)}</h1>
<p class="summary">{html.escape(summary)}</p>
<div class="mp-bar">{views}</div>
<div class="mail-frame"><iframe title="{html.escape(name)}" scrolling="no"></iframe></div>
</main>
</div>
<script>var GUIDES={search};var MAIL={mail};{bg.SEARCH_JS}{PAGE_JS}</script>
{bg.OTUS}</body>
</html>
"""


def main():
    if len(sys.argv) < 2:
        sys.exit('Usage: build_pages.py products/<product>')
    product_dir = Path(sys.argv[1]).resolve()
    bg.configure(product_dir / 'user-guide')
    product = bg.Product(product_dir)
    items = mailers(product_dir / 'index.html')
    if not items:
        sys.exit('No mailers in TEMPLATES')
    tabs = bg.tabs_html(product, current='mailers')
    out = product_dir / OUT_DIR
    out.mkdir(exist_ok=True)
    keep = set()
    for m in items:
        path = out / f"{m['slug']}.html"
        path.write_text(build_page(m, items, tabs, product.setting('hub', 'name') or product.setting('name') or ''),
                        encoding='utf-8', newline='\n')
        keep.add(path.name)
        print(f'  wrote {path.relative_to(product_dir.parent.parent)}')
    for old in out.glob('*.html'):
        if old.name not in keep:
            old.unlink()
            print(f'  removed {old.name}')


if __name__ == '__main__':
    main()
