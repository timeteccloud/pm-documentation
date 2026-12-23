#!/usr/bin/env python3
"""
Build a page in the user guides' style for every mailer, notification page
and other page the docs hub lists, so the hub's Mailer Templates,
Notifications, UI/UX Handbook, Release Notes and Others tabs work as its User
Guide tab does.

    python toolkit/hub/build_pages.py products/sentritec

Each document in the product's index.html (TEMPLATES) of those kinds gets a
page in the kind's folder (KINDS below): the guides' top bar and tabs row, a
left list of the kind's documents under their categories, the document's name
and description, and the whole document below at its full height. A mailer
also gets a Template / Example switch and Open in new tab. The document itself
stays where it is and is shown as it is, less its own title (the page has
one). Run it again after a document, its TEMPLATES entry or the notification
list (toolkit/notifications/build_list.py) changes.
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

# The kinds of document that get pages: the hub's folder id -> the folder the
# pages are written to. The hub's PAGE_OF (hub.html) points at the same folders.
KINDS = {'mailers': 'mailer-templates', 'notifications': 'notification-pages', 'others': 'other-pages',
         'handbook': 'handbook-pages', 'release-notes': 'release-notes-pages'}

# A document's own title block, hidden in its frame: the page above shows the
# title. Notification pages (crumbs, h1), Empty States (kicker, h1, lede), Links (page-head).
HIDE = ('<style>.wrap>.crumbs,.wrap>.kicker,.wrap>h1,.wrap>h1+.lede,.page-head'
        '{display:none!important}'
        # It sits on the page: no backdrop of its own, no side or top padding, and
        # no rule above the first section now that its title is gone.
        'html,body{background:transparent!important}'
        # A page centred in the window (Device Login Fallback) starts at the top instead.
        'html,body{height:auto!important}body{min-height:0!important;padding-top:0!important;justify-content:flex-start!important}'
        '.wrap{padding-top:0!important;padding-left:0!important;padding-right:0!important;max-width:none!important}'
        '.wrap>.lede+h2{margin-top:0!important;padding-top:0!important;border-top:0!important}</style>')


def documents(index_html, kind):
    """The kind's documents in TEMPLATES, in the list's order."""
    text = index_html.read_text(encoding='utf-8').replace('\r\n', '\n')
    block = text[text.index('const TEMPLATES = ['):text.index('const DOC_TYPES = [')]
    out = []
    for entry in re.split(r'\n {6}\{', block)[1:]:
        if (value(entry, 'folder') or 'mailers') != kind:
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
            'page': bool(re.search(r'\bpage:\s*true', entry)),
            # A sub-page (parent: its document's file) is listed under it, behind an arrow;
            # group: names the heading it sits under there (a release notes build's month).
            'parent': value(entry, 'parent') or '',
            'group': value(entry, 'group') or '',
            # heading: true = the entry is its section's heading: the section name opens it.
            'heading': bool(re.search(r'\bheading:\s*true', entry)),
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
    ordered = live + [m for m in items if m['deprecated']]

    def link(m, name=None):
        on = ' class="on" aria-current="page"' if m['slug'] == current else ''
        name = name or re.sub(r'\s*\(Deprecated\)$', '', m['label'])
        return f'<a href="{m["slug"]}.html"{on}>{html.escape(name)}</a>'
    for m in ordered:
        if m['parent']:
            continue
        group = 'Deprecated' if m['deprecated'] else m['category']
        heading = m['heading'] and not m['deprecated']
        if group != cat:
            cat = group
            if not heading:
                out.append(f'<p class="nav-section">{html.escape(group)}</p>')
        kids = [k for k in ordered if k['parent'] == m['file']]
        if not kids and not heading:
            out.append(link(m))
            continue
        # The name opens the document; the arrow opens or closes its sub-pages, as in the guides.
        # A heading entry is shown as its section's name, with no arrow: its sub-pages always show.
        is_open = heading or m['slug'] == current or any(k['slug'] == current for k in kids)
        toggle = (f'<button type="button" class="nav-toggle" aria-expanded="{str(is_open).lower()}" '
                  f'aria-label="Show or hide its pages"></button>') if kids and not heading else ''
        if heading:
            out.append(f'<div class="nav-parent nav-head{" open" if is_open else ""}">'
                       f'{link(m, group)}{toggle}</div>')
            if not kids:
                continue
        else:
            out.append(f'<div class="nav-parent{" open" if is_open else ""}">{link(m)}{toggle}</div>')
        out.append(f'<div class="nav-kids"{"" if is_open else " hidden"}>')
        # Sub-pages with a group: each group folds on its own. The one holding the open
        # page is open, else the first (a release notes build's latest month).
        groups = []
        for k in kids:
            if groups and groups[-1][0] == k['group']:
                groups[-1][1].append(k)
            else:
                groups.append((k['group'], [k]))
        here = next((i for i, (_, ks) in enumerate(groups) if any(k['slug'] == current for k in ks)), 0)
        for i, (name, ks) in enumerate(groups):
            if not name:
                out.extend(link(k) for k in ks)
                continue
            shut = '' if i == here else ' hidden'
            out.append(f'<button type="button" class="nav-group" aria-expanded="{str(i == here).lower()}">'
                       f'{html.escape(name)}</button><div class="nav-group-kids"{shut}>')
            # Under a heading the list leaves out its name: "SIT 26.12.12.4" under SIT is "26.12.12.4".
            prefix = group + ' ' if heading else None
            out.extend(link(k, k['label'][len(prefix):] if prefix and k['label'].startswith(prefix) else None)
                       for k in ks)
            out.append('</div>')
        out.append('</div>')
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
.mp-views[hidden],.mp-bar[hidden]{display:none}
/* A notification or other page sits on the page, not in a box. */
.mail-frame.plain{border:0;border-radius:0;background:none}
.mail-frame{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--soft)}
.mail-frame iframe{display:block;width:100%;height:640px;border:0;overflow:hidden}
.soon{margin-top:8px;padding:48px 24px;border:1px dashed var(--line);border-radius:12px;text-align:center;color:var(--muted)}
.soon p{margin:0}
.soon-tag{display:inline-block;margin:0 0 10px!important;padding:3px 10px;border-radius:999px;background:var(--brand-soft);color:var(--link);font-size:12.5px;font-weight:600}
/* An entry shown as its section's heading (heading: true): the section name opens it. */
.side .nav-head{margin:12px 0 0}
.side .nav-head:first-child{margin-top:0}
.side .nav-head a{padding:6px 0;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.07em;color:var(--ink)}
.side .nav-head a:hover{color:var(--link)}
.side .nav-head a.on{color:var(--link)}
/* A sub-page list's heading (a release notes build's month). */
.side .nav-kids .nav-group{display:flex;align-items:center;justify-content:space-between;width:100%;margin:6px 0 0;padding:4px 0;border:0;background:none;cursor:pointer;font:inherit;font-size:10.5px;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:#9aa0ab;text-align:left}
.side .nav-kids .nav-group:first-child{margin-top:0}
.side .nav-kids .nav-group:hover{color:var(--ink)}
.side .nav-kids .nav-group::after{content:'';width:5px;height:5px;margin-right:9px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:rotate(-45deg);transition:transform .15s}
.side .nav-kids .nav-group[aria-expanded="true"]::after{transform:rotate(45deg)}
.side .nav-group-kids a{padding-left:8px}
/* No right-hand column: the email takes its room. */
@media (min-width:1201px){.layout>main{grid-column:2 / 4}}
"""

# A page whose document is not written yet.
SOON = ('<div class="soon"><p class="soon-tag">Coming soon</p><p>This page is being written. '
        'Check back soon.</p></div>')

PAGE_JS = """
// The arrow beside a document in the left list opens or closes its sub-pages.
document.addEventListener('click',function(e){
  // A month (a group of sub-pages) opens or closes on its own.
  var g=e.target.closest('.nav-group');
  if(g){var list=g.nextElementSibling,show=list.hidden;list.hidden=!show;g.setAttribute('aria-expanded',String(show));return;}
  var b=e.target.closest('.nav-toggle');if(!b)return;
  var row=b.closest('.nav-parent'),kids=row.nextElementSibling,open=kids.hidden;
  kids.hidden=!open;row.classList.toggle('open',open);b.setAttribute('aria-expanded',String(open));
});
(function(){
  var frame=document.querySelector('.mail-frame iframe'),views=document.querySelector('.mp-views');
  if(!frame||!views)return;
  // The email is written into the frame (srcdoc), so the page can measure it even
  // when opened as a file, and the frame grows to the whole email: no inner scrolling.
  function fit(){try{var d=frame.contentDocument;frame.style.height=Math.max(d.documentElement.scrollHeight,d.body.scrollHeight)+'px';}catch(e){}}
  frame.addEventListener('load',function(){
    fit();setTimeout(fit,300);
    try{[].forEach.call(frame.contentDocument.images,function(i){i.addEventListener('load',fit);});}catch(e){}
    // The document grows after load too (a release notes row opens): fit again.
    try{new ResizeObserver(fit).observe(frame.contentDocument.body);}catch(e){}
  });
  addEventListener('resize',fit);
  var key='mailer-view';
  // Only a mailer has a Template / Example switch; for the others it is hidden.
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


def embed(path, hide=False):
    """A document's HTML for the page's frame: its relative links point at its
    own folder, and (hide) its own title block is hidden."""
    if not path.exists():
        return ''
    text = path.read_text(encoding='utf-8')
    extra = f'<base href="../{path.parent.name}/">' + (HIDE if hide else '')
    return re.sub(r'<head[^>]*>', lambda h: h.group(0) + extra, text, count=1) if '<head' in text else extra + text


def build_page(m, items, tabs, product_name, kind, kind_name):
    summary = m['description']
    # "DEPRECATED — no longer sent. …" reads "No longer sent. …" under the Deprecated crumb.
    summary = re.sub(r'^DEPRECATED\s*[—-]+\s*(.)', lambda x: x.group(1).upper(), summary)
    name = re.sub(r'\s*\(Deprecated\)$', '', m['label'])
    src = '../' + m['file']
    example = ('../' + m['example']) if m['example'] else ''
    txt = Path(m['file']).with_suffix('.txt').as_posix()
    root = bg.HERE.parent
    is_mail = kind == 'mailers'
    mail = json.dumps({'template': embed(root / m['file'], not is_mail),
                       'example': embed(root / m['example']) if m['example'] else ''},
                      ensure_ascii=False).replace('</', '<\\/')
    views = ''
    if is_mail:
        views = ('<div class="mp-views" role="group" aria-label="Show the mailer as">'
                 f'<button type="button" data-mode="template" data-src="{html.escape(src)}">Template</button>'
                 f'<button type="button" data-mode="example" data-src="{html.escape(example)}"'
                 + ('' if example else ' disabled title="This mailer has no example"') + '>Example</button></div>')
    else:
        views = f'<span hidden class="mp-views"><button type="button" data-mode="template" data-src="{html.escape(src)}"></button></span>'
    if is_mail:                                  # Open in new tab: mailers only
        views += (f'<a class="mp-open" href="{html.escape(src)}" target="_blank" rel="noopener">'
                  f'{bg.icon("arrow-up-right")}Open in new tab</a>')
    search = json.dumps([{'t': re.sub(r'\s*\(Deprecated\)$', '', x['label']), 'u': x['slug'] + '.html',
                          's': split_cta(x['description'])[0], 'h': []} for x in items],
                        ensure_ascii=False).replace('</', '<\\/')
    markdown = '../' + txt if is_mail and (bg.HERE.parent / txt).exists() else ''
    frame = (f'<div class="mail-frame{"" if is_mail else " plain"}"><iframe title="{html.escape(name)}" '
             f'scrolling="no"></iframe></div>')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(name)} | {html.escape(kind_name)} | {html.escape(product_name)}</title>
{bg.ICON}<meta name="description" content="{html.escape(summary)}">
<!-- Built by toolkit/hub/build_pages.py from {html.escape(m['file'])} and its TEMPLATES entry. Do not edit by hand. -->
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
<nav class="side" aria-label="{html.escape(kind_name)}">{nav(items, m['slug'])}</nav>
<main>
<p class="crumbs"><span>{html.escape(kind_name)}</span><span>{html.escape('Deprecated' if m['deprecated'] else m['category'])}</span></p>
<h1>{html.escape(name)}</h1>
{'' if kind == 'notifications' else f'<p class="summary">{html.escape(summary)}</p>'}
<div class="mp-bar"{'' if is_mail else ' hidden'}>{views}</div>
{frame if (root / m['file']).exists() else SOON}
</main>
</div>
{bg.NOTICE}<script>var GUIDES={search};var MAIL={mail};{bg.SEARCH_JS}{PAGE_JS}</script>
{bg.LIGHTBOX}{bg.OTUS}</body>
</html>
"""


def main():
    if len(sys.argv) < 2:
        sys.exit('Usage: build_pages.py products/<product>')
    product_dir = Path(sys.argv[1]).resolve()
    bg.configure(product_dir / 'user-guide')
    product = bg.Product(product_dir)
    index = product_dir / 'index.html'
    text = index.read_text(encoding='utf-8')
    names = dict(re.findall(r"id: '([^']+)', name: '([^']+)'", text[text.index('const DOC_TYPES = ['):]))
    product_name = product.setting('hub', 'name') or product.setting('name') or ''
    for kind, folder in KINDS.items():
        items = documents(index, kind)
        out = product_dir / folder
        if not items:
            continue
        tabs = bg.tabs_html(product, current=kind)
        out.mkdir(exist_ok=True)
        keep = set()
        for m in items:
            path = out / f"{m['slug']}.html"
            path.write_text(build_page(m, items, tabs, product_name, kind, names.get(kind, kind)),
                            encoding='utf-8', newline='\n')
            keep.add(path.name)
        for old in out.glob('*.html'):
            if old.name not in keep:
                old.unlink()
                print(f'  removed {folder}/{old.name}')
        print(f'  wrote {len(items)} pages in {folder}/')


if __name__ == '__main__':
    main()
