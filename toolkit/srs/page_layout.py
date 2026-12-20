"""
An SRS in the docs' page layout, as a user guide is: the guides' top bar and
tabs row, every SRS in the left list, the document in the reading column, and
its sections and functional requirements in the right column.

Two ways in, both shared by every product:

    page_layout.compose(...)   a draft SRS's shell (srs_page.py) gives the parts
    page_layout.wrap(html, out) a finished SRS from any shell (a confirmed SRS's
                                own generator) is lifted into the layout as its
                                last step, after its revision log is checked, so
                                its content is exactly what the generator made

The guides' styles and the SRS's own are kept apart with @scope, so neither
restyles the other's lists, tables or figures. On screen the document is one
reading column with no paper sheets; printing and Export as PDF still give A4
pages with the table of contents. The glossary is left off for now.
"""
import html as _html
import json
import os
import re
import sys

_TOOLKIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _d in ('user-guide', 'hub'):
    if os.path.join(_TOOLKIT, _d) not in sys.path:
        sys.path.insert(0, os.path.join(_TOOLKIT, _d))
import build_guides as _bg  # noqa: E402
import build_pages as _bp   # noqa: E402

# How the document fits the layout. Selectors start at .srs-main so they outrank
# the SRS's own scoped rules.
LAYOUT_CSS = r'''
html{scroll-padding-top:126px}   /* a jump lands below the top bar and tabs */
.srs-main{min-width:0}
.srs-main .crumbs{font-size:13px;color:#5d6472;margin:0 0 14px}
.srs-main .crumbs span+span{color:var(--link)}
.srs-main .crumbs span+span::before{content:'\203A';margin:0 8px;color:#a0a6b0}
.srs-main.srs-scope{font-family:'Plus Jakarta Sans',system-ui,sans-serif;background:none;font-size:15.5px}   /* the guides' body size */
.srs-scope h1,.srs-scope h2,.srs-scope h3,.srs-scope .sec h4,.srs-scope .gloss-btn,.srs-scope .toc-title,
.srs-scope table.spec>thead th,.srs-scope table.spec>tbody>tr>th{font-family:'Plus Jakarta Sans',system-ui,sans-serif}
.srs-main .wrap{max-width:none;margin:0;gap:64px;zoom:1!important}
.srs-main .masthead,.srs-main section.sec{background:none;border:0;border-radius:0;box-shadow:none;min-height:0;padding:0;animation:none}
.srs-main .masthead::before,.srs-main .masthead::after,.srs-main section.sec::before,.srs-main section.sec::after{display:none}
.srs-main .masthead h1{text-align:left;white-space:normal;font-size:32px!important;line-height:1.2;letter-spacing:-.01em;font-weight:700}
.srs-main .meta-line{text-align:left;font-style:normal;margin-top:10px;font-size:14px}
/* The confidentiality note at the end of the document, as a guide's Last updated line;
   printed, Confidential at the top of every page and the note at the bottom. */
.srs-main .srs-foot{color:#6b7280;font-size:13px;margin:48px 0 0;text-align:center}
.srs-main .srs-foot b{font-weight:600;color:#4b5563}
@media print{.srs-main .srs-foot{display:none}}
.srs-main .masthead nav.toc,.srs-main .doc-toc{display:none}
.srs-main section.sec>h2{font-size:24px}
.srs-main section.flow-sheet{padding-top:8px;border-top:1px solid #e6e8ec}
/* The document starts closer under its title than one section is to the next. */
.srs-main .masthead+section.sec{margin-top:-24px}
/* The first FR follows the 3.3 heading: no divider, and not a whole section's gap away. */
.srs-main section.sec:has(#frs)+section.flow-sheet{margin-top:-64px;padding-top:0;border-top:0}
.srs-main section.sec:has(#frs)+section.flow-sheet>.flow-block>h4:first-child{margin-top:14px}
/* The shell's floating extras give way to the layout. */
.toc-bar,.page-badge,.zoom-ctl{display:none!important}
/* The right column: the revision history button (the glossary is left off for now). */
.rail-tools{margin-top:24px}
.rail-tools .gloss-fab{position:static;align-items:stretch;gap:8px}
.rail-tools #glossBtn,.rail-tools #glossPanel{display:none!important}
.rail-tools .rev-btn{width:100%;justify-content:flex-start;border-radius:8px;box-shadow:none;font-size:13.5px;font-weight:500;padding:8px 12px}
.srs-main .old-ver{margin:0 0 20px;padding:10px 14px;border:1px solid #f0d49b;border-radius:8px;background:#fff8ea;color:#7a4b00;font-size:14px}
.srs-main .old-ver a{color:inherit;font-weight:600;text-decoration:underline}
/* Revision history open: the page makes room for it, as for Otus. */
body.rev-docked{margin-right:420px}
body.rev-docked .rail{display:none}
body.rev-docked .layout{grid-template-columns:256px minmax(0,780px)}
@media (max-width:900px){body.rev-docked{margin-right:0}}
.srs-main .masthead h1{text-wrap:pretty!important}
/* The breadcrumb row: Revision history at its right, when the SRS has one. */
.srs-main .crumbs-row{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 14px}
.srs-main .crumbs-row .crumbs{margin:0}
.crumb-acts .rev-btn{display:inline-flex;align-items:center;gap:7px;height:32px;padding:0 12px;border:1px solid #e6e8ec;border-radius:8px;
  background:#fff;box-shadow:none;font:inherit;font-size:13px;font-weight:500;color:#1d2330;cursor:pointer;transform:none}
.crumb-acts .rev-btn:hover{background:#f6f7f9;transform:none}
.crumb-acts .rev-btn svg{width:15px;height:15px;color:#5d6472}
/* The breadcrumb row's buttons sit in the SRS's scope, which would paint its page colour behind them. */
.srs-main .crumb-acts{background:none}
/* The copy button at the end of the title. */
.srs-main .title-cp{display:inline-grid;place-items:center;width:32px;height:32px;margin-left:6px;vertical-align:middle;border:0;border-radius:8px;background:none;color:#8a909c;cursor:pointer;padding:0}
.srs-main .title-cp:hover{background:#f1f2f5;color:#1d2330}
.srs-main .title-cp svg{width:17px;height:17px}
.srs-main .title-cp .ok{display:none}.srs-main .title-cp.done .ok{display:block}.srs-main .title-cp.done .copy-i{display:none}
.srs-main .title-cp.done{color:var(--link)}
@media print{.srs-main .title-cp{display:none}}
/* The left list: an SRS with versions opens and closes them with its arrow, as a guide's sub-pages. */
@media print{
  @page{size:A4;margin:16mm 14mm;@top-left{content:"Confidential";font-family:"IBM Plex Mono",monospace;font-size:10px;letter-spacing:.08em;color:#6E6B66}
    @bottom-center{content:"Confidential. For TimeTec internal use only. Do not share it outside TimeTec.";font-family:"Plus Jakarta Sans",sans-serif;font-size:9px;color:#6E6B66}}
  .srs-main .crumbs{display:none}
  .srs-main .masthead nav.toc,.srs-main .doc-toc{display:block}
  .srs-main .wrap{gap:0}
  .srs-main section.sec{break-before:page;padding:0 0 24px}
  .srs-main section.flow-sheet{border-top:0}
}
'''

# The right column marks the section or requirement being read.
TOC_JS = r'''
// The copy button after the title copies it.
document.addEventListener('click', function(e){
  var b = e.target.closest('.title-cp'); if (!b) return;
  var t = b.getAttribute('data-copy');
  function done(){ b.classList.add('done'); b.title = 'Copied'; setTimeout(function(){ b.classList.remove('done'); b.title = 'Copy title'; }, 1500); }
  function old(){ var a = document.createElement('textarea'); a.value = t; a.style.position = 'fixed'; a.style.opacity = '0';
    document.body.appendChild(a); a.select(); try { document.execCommand('copy'); done(); } catch (x) {} a.remove(); }
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, old); else old();
});
// The arrow beside an SRS in the side menu opens or closes its versions.
document.addEventListener('click', function(e){
  var b = e.target.closest('.nav-toggle');
  if (!b) return;
  var row = b.closest('.nav-parent'), kids = row.nextElementSibling;
  var open = kids.hidden;
  kids.hidden = !open;
  row.classList.toggle('open', open);
  b.setAttribute('aria-expanded', String(open));
});
(function(){
  var links=[].slice.call(document.querySelectorAll('.rail .toc a'));
  if(!links.length||!('IntersectionObserver' in window))return;
  var byId={};links.forEach(function(a){byId[a.getAttribute('href').slice(1)]=a;});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting){var a=byId[e.target.id];if(!a)return;links.forEach(function(x){x.classList.remove('on');});a.classList.add('on');}});},
    {rootMargin:'0px 0px -70% 0px'});
  Object.keys(byId).forEach(function(id){var el=document.getElementById(id);if(el)io.observe(el);});
})();
'''

TOC_ICON = ('<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            'aria-hidden="true"><path d="M2 4h1M2 8h1M2 12h1M6 4h8M6 8h8M6 12h8"/></svg>')


def _index_entry(product_dir, me):
    """The SRS's TEMPLATES entry text, for its version and older versions."""
    text = open(os.path.join(product_dir, 'index.html'), encoding='utf-8').read().replace('\r\n', '\n')
    block = text[text.index('const TEMPLATES = ['):text.index('const DOC_TYPES = [')]
    for entry in re.split(r'\n {6}\{', block)[1:]:
        if f"file: '{me}'" in entry:
            return entry
    return ''


def _versions(product_dir, file):
    """An SRS's current version and its older snapshots, from TEMPLATES:
    ('v0.2', [('v0.1', 'srs/versions/…-v0.1.html')]); ('', []) when it has none."""
    entry = _index_entry(product_dir, file)
    older = re.findall(r"\{\s*version:\s*'([^']+)',\s*file:\s*'([^']+)'\s*\}", entry)
    cur = re.search(r"\bversion:\s*'([^']+)'", entry.split('versions:')[0])
    return (cur.group(1) if cur else ''), older


def _toc_html(items):
    """items: (href, label, level 0/1/2) -> the right column's nested list."""
    out, open1, open2 = [], False, False
    for href, label, level in items:
        a = f'<a href="#{href}">{label}</a>'
        if level == 0:
            if open2:
                out.append('</ul></li>'); open2 = False
            if open1:
                out.append('</ul>'); open1 = False
            if out:
                out.append('</li>')
            out.append(f'<li>{a}')
        elif level == 1:
            if open2:
                out.append('</ul></li>'); open2 = False
            if not open1:
                out.append('<ul class="sub">'); open1 = True
            else:
                out.append('</li>') if out[-1].startswith('<li><a') and not out[-1].endswith('</li>') else None
            out.append(f'<li>{a}')
            out.append('</li>')
        else:
            if not open1:
                out.append('<ul class="sub">'); open1 = True
            if not open2:
                if out and out[-1] == '</li>':
                    out.pop()               # the FRs sit under the last sub-section
                out.append('<ul class="sub">'); open2 = True
            out.append(f'<li>{a}</li>')
    if open2:
        out.append('</ul></li>')
    if open1:
        out.append('</ul>')
    if out:
        out.append('</li>')
    return ''.join(x for x in out if x)


def compose(product_dir, me, body, srs_css, fonts, toc_items, rail_extra='', tail='', title='', shown='', actions=''):
    """The page: the guides' chrome around the SRS body (the .wrap's content).
    shown: the version on the page when it is an older one (its own page,
    version_page()); the latest otherwise."""
    _bg.configure(_bg.Path(product_dir) / 'user-guide')
    product = _bg.Product(product_dir)
    if os.environ.get('SRS_TEMPLATE_PREVIEW'):
        # The skill's template preview (build_template_preview.py): the template
        # alone, in a neutral product.
        docs = [{'file': me, 'label': title or 'Template', 'category': 'Template',
                 'description': '', 'page': True}]
    else:
        docs = _bp.documents(_bg.Path(product_dir) / 'index.html', 'srs')

    def href(d):
        # A page of its own (page: true in TEMPLATES) opens itself; the others open in the hub.
        return os.path.basename(d['file']) if d.get('page') else '../index.html#' + d['file'].replace('/', '%2F')

    nav, cat = [], None
    for d in docs:
        if d['category'] != cat:
            cat = d['category']
            nav.append(f'<p class="nav-section">{_html.escape(cat)}</p>')
        on = ' class="on" aria-current="page"' if d['file'] == me else ''
        link = f'<a href="{href(d)}"{on}>{_html.escape(d["label"])}</a>'
        # An SRS with versions: the name opens the latest; the arrow shows every version.
        current, older = _versions(product_dir, d['file'])
        if current:
            mine = d['file'] == me
            vers = [(current + ' (latest)', href(d), mine and not shown)] + [
                (v, version_page(d['file'], v), mine and shown == v) for v, f in reversed(older)]
            kids = ''.join(f'<a href="{u}"{' class="on" aria-current="page"' if on_ else ''}>{_html.escape(t)}</a>'
                           for t, u, on_ in vers)
            link = (f'<div class="nav-parent{" open" if mine else ""}">{link}'
                    f'<button type="button" class="nav-toggle" aria-expanded="{str(mine).lower()}" '
                    f'aria-label="Show or hide its versions"></button></div>'
                    f'<div class="nav-kids"{"" if mine else " hidden"}>{kids}</div>')
        nav.append(link)
    label = next((d['label'] for d in docs if d['file'] == me), title)
    category = next((d['category'] for d in docs if d['file'] == me), '')

    search = json.dumps([{'t': d['label'], 'u': href(d), 's': d['description'], 'h': []} for d in docs],
                        ensure_ascii=False).replace('</', '<\\/')

    # The SRS's variables are also set globally (before the guides', which win on
    # a shared name), for its parts outside the document: the revision panel.
    root = re.search(r':root\{[^}]*\}', srs_css)
    srs_vars = root.group(0) if root else ''
    scoped = srs_css.replace(':root{', ':scope{', 1)
    scoped = re.sub(r'(?m)^body\{', ':scope{', scoped, count=1)
    guide_css = _bg.CSS
    root_end = guide_css.index('}', guide_css.index(':root{')) + 1
    guide_root, guide_rest = guide_css[:root_end], guide_css[root_end:]
    html_rule = re.search(r'(?m)^html\{[^}]*\}', guide_rest)
    if html_rule:
        guide_root += '\n' + html_rule.group(0)
        guide_rest = guide_rest.replace(html_rule.group(0), '', 1)
    guide_rest = re.sub(r'(?m)^body\{', ':scope{', guide_rest, count=1)

    toc = _toc_html(toc_items)
    body = byline(body)
    body = copy_title(body)
    if shown:
        latest = _versions(product_dir, me)[0]
        note = (f'<p class="old-ver">You are reading {_html.escape(shown)}, an older version. '
                f'<a href="{os.path.basename(me)}">Go to the latest ({_html.escape(latest)})</a></p>')
        # Inside the title block, so it sits just above the title, not a section's gap away.
        body = re.sub(r'(<header class="masthead"[^>]*>)', lambda m: m.group(1) + note, body, count=1)
    hub_name = product.setting('hub', 'name') or ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_html.escape(label)} | SRS | {_html.escape(hub_name)}</title>
<!-- Built by the SRS generator with toolkit/srs/. Edit the generator, not this page. -->
{_bg.ICON}{fonts}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
<style>{srs_vars}
{guide_root}
@scope (body) to (.srs-scope) {{{guide_rest}}}</style>
<style>@scope (.srs-scope) {{{scoped}}}</style>
<style>{LAYOUT_CSS}</style>
<script>try{{if(window.self!==window.top)document.documentElement.classList.add('embedded');}}catch(e){{document.documentElement.classList.add('embedded');}}</script>
</head>
<body>
{_bg.topbar_html('')}
{_bg.tabs_html(product, current='srs')}
<div class="layout">
<nav class="side" aria-label="Software requirement specifications">{''.join(nav)}</nav>
<main class="srs-main srs-scope">
<div class="crumbs-row"><p class="crumbs"><span>SRS</span><span>{_html.escape(category)}</span></p>{actions}</div>
<div class="wrap">{body}</div>
<p class="srs-foot"><b>Confidential.</b> For TimeTec internal use only. Do not share it outside TimeTec.</p>
</main>
<aside class="rail"><nav class="toc" aria-label="On this page"><p>{TOC_ICON}On this page</p><ul>{toc}</ul></nav>
{rail_extra}</aside>
</div>
<script>var GUIDES={search};{_bg.SEARCH_JS}{TOC_JS}</script>
{tail}
{_bg.OTUS}</body>
</html>'''


# Lucide's copy and check icons (toolkit/lucide.py), as on the notification pages.
_COPY = ('<svg class="copy-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="14" height="14" '
         'x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>'
         '<svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')


def copy_title(body):
    """A copy button at the end of the document's title, which copies the title."""
    def add(m):
        text = _html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        return (f'{m.group(1)}{m.group(2)}<button type="button" class="title-cp" data-copy="{_html.escape(text)}" '
                f'title="Copy title" aria-label="Copy title">{_COPY}</button></h1>')
    return re.sub(r'(<h1[^>]*>)(.*?)</h1>', add, body, count=1, flags=re.S)


def byline(body):
    """The masthead's byline as Last Updated and the author only:
    'Prepared (by A) d; Last Updated D, T. Sources: …' -> 'Last Updated D, T · A'."""
    def short(m):
        text = m.group(1)
        who = re.search(r'Prepared \(by ([^)]+)\)', text)
        # A draft's date is still last_updated's placeholder here; it is stamped later.
        when = re.search(r'Last Updated (\d{2}/\d{2}/\d{4}, \d{1,2}:\d{2} [AP]M|@@LAST_UPDATED@@)', text)
        if not when:
            return m.group(0)
        return (f'<p class="meta-line">Last Updated {when.group(1)}'
                + (f' &middot; {who.group(1)}' if who else '') + '</p>')
    return re.sub(r'<p class="meta-line">(.*?)</p>', short, body, count=1, flags=re.S)


def _toc_from(content):
    """The in-document table of contents, as (href, label, level)."""
    m = re.search(r'<nav class="(?:doc-)?toc"[^>]*>(.*?)</nav>', content, re.S)
    if not m:
        return []
    items = []
    # A heading's number (<span class="k">) is optional.
    for a in re.finditer(r'<a href="#([^"]+)"(?: class="(sub2?)")?>(?:<span class="k">([^<]*)</span>)?(.*?)</a>', m.group(1)):
        href, cls, k, t = a.groups()
        items.append((href, f'{k or ""} {t}'.strip(), {'': 0, None: 0, 'sub': 1, 'sub2': 2}[cls]))
    return items


def version_page(file, version):
    """The page an older version is shown on, beside the latest:
    srs/org-admin-users-srs.html, v0.1 -> org-admin-users-srs.v0.1.html."""
    return os.path.splitext(os.path.basename(file))[0] + f'.{version}.html'


def _lift(html, out, me, shown=''):
    """A finished SRS (its own shell) in the page layout. Its document, styles
    and scripts are kept; the shell's floating extras are hidden."""
    start = html.index('<div class="wrap">')
    head, rest = html[:start], html[start + len('<div class="wrap">'):]
    bar = rest.find('<div class="toc-bar"')
    if bar < 0:
        raise SystemExit(f'{out}: no contents bar found; page_layout does not know this shell')
    body, tail = rest[:bar], rest[bar:]
    tail = tail[tail.index('</div></div>') + len('</div></div>'):]      # drop the contents bar
    if tail.lstrip().startswith('</div>'):
        tail = tail.lstrip()[len('</div>'):]                              # .wrap closes after the bar
    else:
        cut = body.rstrip().rfind('</div>')                               # or before it
        body = body[:cut]
    tail = re.sub(r'</body>\s*</html>\s*$', '', tail)

    fonts = ''.join(re.findall(r'<link rel="(?:preconnect|stylesheet)"[^>]*>', head))
    styles = re.findall(r'<style[^>]*>(.*?)</style>', head, re.S)
    # The shell's stylesheet is the largest; the revision log's may come before it.
    main_css = max(styles, key=len) if styles else ''
    srs_css = main_css
    extra_head_css = ''.join(f'<style>{x}</style>' for x in styles if x is not main_css)
    g0 = head.find('<div class="gloss-fab">')
    rail_extra = ''
    if g0 >= 0:
        g1 = head.index('<script>', g0)
        g2 = head.index('</script>', g1) + len('</script>')
        rail_extra = ''   # the glossary is left off for now
    rev = re.search(r'<button[^>]*id="revBtn".*?</button>', head, re.S)
    actions = f'<span class="srs-scope crumb-acts">{rev.group(0)}</span>' if rev else ''
    other_scripts = ''.join(re.findall(r'<script\b(?:(?!</script>).)*</script>', head[:g0] if g0 >= 0 else head, re.S))
    product_dir = os.path.dirname(os.path.dirname(os.path.abspath(out)))
    title = re.search(r'<title>(.*?)</title>', head, re.S)
    return compose(product_dir, me, body, srs_css, fonts, _toc_from(body), rail_extra,
                   extra_head_css + other_scripts + f'<div class="srs-scope">{tail}</div>',
                   _html.unescape(title.group(1)) if title else '', shown=shown, actions=actions)


def wrap(html, out):
    """A confirmed SRS's finished page in the layout, with a page beside it for
    each older version (from its snapshot in srs/versions/), so the version
    picker changes the document and keeps the layout."""
    if '<main class="srs-main' in html:
        return html
    me = 'srs/' + os.path.basename(out)
    product_dir = os.path.dirname(os.path.dirname(os.path.abspath(out)))
    for v, f in _versions(product_dir, me)[1]:
        snap = os.path.join(product_dir, f)
        if os.path.exists(snap):
            page = _lift(open(snap, encoding='utf-8').read(), out, me, shown=v)
            open(os.path.join(os.path.dirname(out), version_page(me, v)), 'w', encoding='utf-8').write(page)
            print(f'  wrote {version_page(me, v)} ({v} in the page layout)')
    return _lift(html, out, me)
