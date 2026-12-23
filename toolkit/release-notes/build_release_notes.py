#!/usr/bin/env python3
"""
Build a product's Release Notes pages for its docs hub from the release notes data.

    python toolkit/release-notes/build_release_notes.py products/sentritec
    python toolkit/release-notes/build_release_notes.py products/sentritec --data toolkit/release-notes/example-data

The data (its format: products/<product>/release-notes/data-format.md) is the
developers': one file per SIT build and per LIVE release, read from the address or
folder under `release_notes: data:` in product.yml, or from --data. The client email is
ours: products/<product>/release-notes/client/<version>.json names the changes clients
see and their wording ({"items": {"TKT-174": "…"}}); a LIVE release without one shows
no client email yet.

Writes into products/<product>/release-notes/: sit.html and live.html (every build and
release), sit-<version>.html and live-<version>.html, and release-notes.css in the
product's colours. Then lists them in the hub's TEMPLATES (between the Release Notes
markers), each build under its month, and runs toolkit/hub/build_pages.py.
"""
import argparse
import datetime
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLKIT = HERE.parent
sys.path.insert(0, str(TOOLKIT))
from product import Product  # noqa: E402

KIND = {'new': ('New', 'ok'), 'fix': ('Fix', 'info'), 'revert': ('Taken back', 'warn'),
        'internal': ('Internal', 'muted')}
ORDER = ['new', 'fix', 'revert', 'internal']
NOT_GIVEN = '<span class="c-no">Not given</span>'
START = '      // --- Release Notes (built by toolkit/release-notes/build_release_notes.py; do not edit by hand) ---\n'
END = '      // --- end Release Notes ---\n'


# ---------- the data ----------

def reader(source):
    """A function that reads one data file by its path inside the data (sit/index.json)."""
    if re.match(r'https?://', source):
        base = source.rstrip('/') + '/'

        def get(rel):
            try:
                with urllib.request.urlopen(base + rel, timeout=30) as r:
                    return json.loads(r.read().decode('utf-8'))
            except Exception as e:
                raise SystemExit(f'Cannot read {base + rel}: {e}')
        return get
    root = Path(source).resolve()

    def read(rel):
        path = root / rel
        if not path.exists():
            raise SystemExit(f'Cannot read {path}: no such file')
        return json.loads(path.read_text(encoding='utf-8'))
    return read


def newest_first(rows):
    key = lambda r: tuple(int(x) for x in r['version'].split('.'))
    return sorted(rows, key=key, reverse=True)


# ---------- wording helpers ----------

e = html.escape


def clean_title(title):
    """A PR title without its "[TKT-113]" tag and "fix(scope): " prefix, starting with a capital."""
    t = re.sub(r'^\s*\[[A-Za-z]+-\d+\]\s*', '', title or '')
    t = re.sub(r'^[a-z]+(\([^)]*\))?!?:\s*', '', t, flags=re.I).strip() or (title or '')
    return t[:1].upper() + t[1:]


def day(iso):
    return datetime.date.fromisoformat(iso)


def short_date(iso):                         # 22 Dec 2026
    d = day(iso)
    return f'{d.day} {d:%b %Y}'


def long_date(iso):                          # 22 December 2026
    d = day(iso)
    return f'{d.day} {d:%B %Y}'


def month(iso):                              # December 2026
    return f'{day(iso):%B %Y}'


def breakdown(kinds):
    """'1 new, 1 fix, 1 internal' in the table's order."""
    words = {'new': 'new', 'fix': 'fix', 'revert': 'taken back', 'internal': 'internal'}
    parts = []
    for k in ORDER:
        n = kinds.count(k)
        if n:
            parts.append(f'{n} {words[k]}{"es" if k == "fix" and n > 1 else ""}')
    return ', '.join(parts)


def chip(kind):
    name, tone = KIND.get(kind, KIND['internal'])
    return f'<span class="chip {tone}">{e(name)}</span>'


def risk(value):
    if not value:
        return NOT_GIVEN
    tone = {'low': 'low', 'medium': 'medium', 'high': 'high'}.get(value.lower(), 'low')
    return f'<span class="risk {tone}">{e(value.capitalize())}</span>'


def migration(value):
    if value is None:
        return NOT_GIVEN
    return 'Yes' if value else 'No'


def pr_link(p):
    return f'<a href="{e(p["url"])}" target="_blank" rel="noopener">#{p["number"]}</a>'


def stat(label, value, note=''):
    note = f'<span class="stat-note">{e(note)}</span>' if note else ''
    return f'<div class="stat"><span class="stat-label">{e(label)}</span><span class="stat-value">{e(str(value))}</span>{note}</div>'


def by_kind(rows):
    return sorted(rows, key=lambda r: ORDER.index(r.get('kind')) if r.get('kind') in ORDER else len(ORDER))


# ---------- the pages ----------

class Pages:
    def __init__(self, product):
        self.product = product
        self.name = product.setting('hub', 'name') or product.setting('name') or ''
        self.shell = (HERE / 'page.html').read_text(encoding='utf-8')
        logo = product.setting('user_guide_header', 'logo')
        svg = (product.dir / logo).read_text(encoding='utf-8') if logo else ''
        svg = re.sub(r'<\?xml[^>]*\?>\s*', '', svg).strip()
        # The wordmark takes the text colour, so it shows in dark mode too; its size is the CSS's.
        svg = re.sub(r'fill="#(?!fff\b|FFF\b)[0-9A-Fa-f]{3,6}"', 'fill="currentColor"', svg)
        svg = re.sub(r'<svg\b[^>]*>', lambda m: re.sub(r'\s(width|height)="[^"]*"', '', m.group(0)), svg, count=1)
        self.logo = svg.replace('<svg', '<svg class="logo" aria-hidden="true"', 1)

    def page(self, title, crumbs, main, scripts=''):
        nav = '<span class="sep" aria-hidden="true">›</span>'.join(
            f'<a href="{href}">{e(t)}</a>' if href else f'<span>{e(t)}</span>' for t, href in crumbs)
        main = f'<nav class="crumbs" aria-label="Breadcrumb">{nav}</nav>\n\n{main}'
        return (self.shell.replace('{{title}}', e(title)).replace('{{product}}', e(self.name))
                .replace('{{logo}}', self.logo).replace('{{main}}', main).replace('{{scripts}}', scripts))

    # A SIT build

    def sit_build(self, b):
        prs = b.get('prs')
        kinds = [p.get('kind') for p in prs or []]
        known = [p for p in prs or [] if p.get('migration') is not None]
        db = str(sum(1 for p in known if p['migration'])) if prs and len(known) == len(prs) else 'Not given'
        stats = ('<div class="rn-stats">\n'
                 + stat('Built on', short_date(b['date'])) + '\n'
                 + stat('Previous build', b.get('from') or 'None') + '\n'
                 + stat('Changes in this build', b.get('count', len(prs or [])), breakdown(kinds)) + '\n'
                 + stat('Database changes', db) + '\n</div>\n')
        if prs is None:
            table = '<p class="empty">The data for this build does not list its changes yet.</p>'
        elif not prs:
            table = '<p class="empty">No pull request was merged since the previous build.</p>'
        else:
            rows = ''.join(self.sit_row(p) for p in by_kind(prs))
            table = ('<div class="rn-table">\n<div class="rn-head"><span>Ticket</span><span>Type</span><span>Change</span>'
                     '<span>PIC</span><span>Risk</span><span>Migration</span><span>PR</span><span></span></div>\n'
                     + rows + '</div>')
        main = (f'<h1>SIT {e(b["version"])}</h1>\n<p class="lead">{e(sit_summary(b))}</p>\n'
                + stats + '\n<h2>Changes</h2>\n' + table)
        return self.page(f'SIT {b["version"]}', [('Release notes', None), ('SIT', 'sit.html'), (b['version'], None)], main)

    def sit_row(self, p):
        mig = migration(p.get('migration'))
        mig_cls = ' yes' if p.get('migration') else ''
        detail = [f'<p><b>In short:</b> {e(p["summary"]) if p.get("summary") else NOT_GIVEN}</p>']
        if p.get('beforeAfter'):
            rows = ''.join(f'<tr><td>{e(r.get("before", ""))}</td><td>{e(r.get("after", ""))}</td></tr>' for r in p['beforeAfter'])
            detail.append(f'<table class="ba"><thead><tr><th>Before</th><th>After</th></tr></thead><tbody>{rows}</tbody></table>')
        detail.append('<h4>Smoke test on SIT</h4>')
        steps = p.get('smokeTest') or []
        if not steps:
            detail.append(f'<p>{NOT_GIVEN}</p>')
        elif len(steps) == 1 and not re.search(r'\bExpect:', steps[0]):
            detail.append(f'<p>{e(steps[0])}</p>')
        else:
            detail.append('<ol>' + ''.join(f'<li>{smoke_step(s)}</li>' for s in steps) + '</ol>')
        detail.append(f'<p class="meta">{e(p.get("branch") or "")}</p>')
        return ('<details class="rn-row">\n<summary>'
                f'<span class="c-ticket">{e(p.get("ticket") or "PR #" + str(p["number"]))}</span>'
                f'<span class="c-kind">{chip(p.get("kind"))}</span>'
                f'<span class="c-change">{e(clean_title(p.get("title")))}</span>'
                f'<span class="c-pic">{e(p["pic"]) if p.get("pic") else NOT_GIVEN}</span>'
                f'<span class="c-risk">{risk(p.get("risk"))}</span>'
                f'<span class="c-mig{mig_cls}">{mig}</span>'
                f'<span class="c-pr">{pr_link(p)}</span><span class="c-open" aria-hidden="true"></span></summary>\n'
                '<div class="rn-detail">\n' + '\n'.join(detail) + '\n</div>\n</details>\n')

    def sit_list(self, builds):
        def counts(b):                       # New, Fixes and Migrations, from the build's changes
            prs = b.get('prs')
            if prs is None:
                return '—', '—', '—'
            mig = (sum(1 for p in prs if p.get('migration'))
                   if all(p.get('migration') is not None for p in prs) else '—')
            return sum(1 for p in prs if p.get('kind') == 'new'), sum(1 for p in prs if p.get('kind') == 'fix'), mig
        rows = ''.join(
            f'<tr><td><a href="sit-{e(b["version"])}.html">{e(b["version"])}</a></td><td>{e(b["date"])}</td>'
            f'<td>{e(b.get("from") or "None")}</td><td>{b.get("count", 0)}</td>'
            + ''.join(f'<td>{n}</td>' for n in counts(b)) + '</tr>\n' for b in builds)
        body = (('<table class="rn-builds">\n<thead><tr><th>Version</th><th>Date</th><th>Since</th><th>Changes</th>'
                 '<th>New</th><th>Fixes</th><th>Migrations</th></tr></thead>\n'
                 f'<tbody>\n{rows}</tbody>\n</table>') if builds else '<p class="empty">No SIT notes yet.</p>')
        main = f'<h1>SIT builds</h1>\n<p class="lead">{e(SIT_LIST)}</p>\n' + body
        return self.page('SIT builds', [('Release notes', None), ('SIT', None)], main)

    # A LIVE release

    def live_release(self, r, client):
        items = r.get('items')
        shown = client.get('items', {}) if client else {}
        kinds = [i.get('kind') for i in items or []]
        stats = ('<div class="rn-stats">\n'
                 + stat('Released on', short_date(r['date'])) + '\n'
                 + stat('Previous LIVE', r.get('from') or 'None') + '\n'
                 + stat('Changes in this release', r.get('count', len(items or [])), breakdown(kinds)) + '\n'
                 + stat('Shown to clients', len([i for i in items or [] if i['id'] in shown]) if client else 'Not chosen') + '\n</div>\n')
        views = ('<div class="rn-views" role="tablist" aria-label="Show this release as">'
                 '<button type="button" role="tab" data-view="internal" aria-selected="true">All changes</button>'
                 '<button type="button" role="tab" data-view="client" aria-selected="false">Client email</button></div>\n')
        if items is None:
            table = '<p class="empty">The data for this release does not list its changes yet.</p>'
        else:
            rows = ''.join(self.live_row(i, shown) for i in by_kind(items))
            table = ('<div class="rn-table rn-live">\n<div class="rn-head"><span>Ticket</span><span>Type</span><span>Change</span>'
                     '<span>PIC</span><span>For clients</span><span>PR</span><span></span></div>\n' + rows + '</div>')
        internal = f'<section class="rn-view" data-view="internal">\n<h2>Changes</h2>\n{table}\n</section>\n'
        main = (f'<h1>LIVE {e(r["version"])}</h1>\n<p class="lead">{e(live_summary(r))}</p>\n'
                + stats + views + internal + self.client_view(r, items or [], shown if client else None))
        return self.page(f'LIVE {r["version"]}', [('Release notes', None), ('LIVE', 'live.html'), (r['version'], None)],
                         main, SWITCH_JS)

    def live_row(self, i, shown):
        prs = i.get('prs') or []
        pics = list(dict.fromkeys(p['pic'] for p in prs if p.get('pic')))
        text = shown.get(i['id'])
        yes = '<span class="risk low">Yes</span>' if text else '<span class="c-no">No</span>'
        client = e(text) if text else '<span class="c-no">Not shown to clients.</span>'
        branches = ' · '.join(e(p.get('branch') or '') for p in prs)
        return ('<details class="rn-row">\n<summary>'
                f'<span class="c-ticket">{e(i["id"])}</span><span class="c-kind">{chip(i.get("kind"))}</span>'
                f'<span class="c-change">{e(clean_title(i.get("title")))}</span>'
                f'<span class="c-pic">{e(", ".join(pics)) if pics else NOT_GIVEN}</span>'
                f'<span class="c-client">{yes}</span>'
                f'<span class="c-pr">{" ".join(pr_link(p) for p in prs)}</span><span class="c-open" aria-hidden="true"></span></summary>\n'
                f'<div class="rn-detail">\n<p><b>Client text:</b> {client}</p>\n<p class="meta">{branches}</p>\n</div>\n</details>\n')

    def client_view(self, r, items, shown):
        head = '<section class="rn-view" data-view="client" hidden>\n'
        if shown is None:
            return head + ('<p class="empty">The client email is not written yet. It is written in '
                           f'release-notes/client/{e(r["version"])}.json.</p>\n</section>')
        subject = f'{self.name} update: {long_date(r["date"])}'
        body = self.email(r, items, shown)
        copy = lambda what, label: (f'<button class="btn icon" type="button" data-copy="{what}" aria-label="{label}" '
                                    f'title="{label}">{COPY_ICON}</button>')
        return (head + '<p class="lead">Suggested email content for clients.</p>\n<div class="rn-email">\n'
                f'<div class="rn-email-row"><span class="rn-email-label">Subject</span><span class="rn-email-subject" id="subject">{e(subject)}</span>{copy("subject", "Copy the subject")}</div>\n'
                f'<div class="rn-email-row rn-email-head"><span class="rn-email-label">Text</span>{copy("plain", "Copy the text")}</div>\n'
                f'<pre class="rn-email-body" id="plain">{e(body)}</pre>\n</div>\n</section>')

    def email(self, r, items, shown):
        """The email's text, as it is pasted: plain, so it reads the same in any mail program."""
        support = self.product.setting('user_guide_header', 'support') or ''
        sign_off = self.product.setting('release_notes', 'sign_off') or f'The {self.name} team'
        groups = [('New features', [i for i in items if i.get('kind') == 'new' and i['id'] in shown]),
                  ('Fixes and improvements', [i for i in items if i.get('kind') != 'new' and i['id'] in shown])]
        lines = ['Dear customer,', '',
                 f'{self.name} was updated on {long_date(r["date"])} (release {r["version"]}). '
                 'Please find a summary of the changes below.', '']
        for name, rows in groups:
            if rows:
                lines += [name] + [f'- {shown[i["id"]]}' for i in rows] + ['']
        if support:
            lines += [f'If you have any questions about this release, please contact us at {support}.', '']
        lines += ['Best regards,', sign_off]
        return '\n'.join(lines)

    def live_list(self, releases, clients):
        rows = ''
        for r in releases:
            c = clients.get(r['version'])
            n = '—' if c is None else str(len(c.get('items', {})))
            review = '<span class="risk low">Written</span>' if c else '<span class="c-no">Not written</span>'
            rows += (f'<tr><td><a href="live-{e(r["version"])}.html">{e(r["version"])}</a></td><td>{e(r["date"])}</td>'
                     f'<td>{e(r.get("from") or "None")}</td><td>{r.get("count", 0)}</td><td>{n}</td><td>{review}</td></tr>\n')
        body = (('<table class="rn-builds">\n<thead><tr><th>Version</th><th>Released on</th><th>Previous LIVE</th>'
                 '<th>Changes</th><th>For clients</th><th>Client email</th></tr></thead>\n'
                 f'<tbody>\n{rows}</tbody>\n</table>') if releases else '<p class="empty">No LIVE notes yet.</p>')
        main = f'<h1>LIVE releases</h1>\n<p class="lead">{e(LIVE_LIST)}</p>\n' + body
        return self.page('LIVE releases', [('Release notes', None), ('LIVE', None)], main)


def smoke_step(s):
    """A smoke test step; its "Expect: …" goes on its own line."""
    m = re.search(r'\s*\bExpect:', s)
    if not m:
        return e(s)
    return f'{e(s[:m.start()])} <span class="expect">{e(s[m.start():].strip())}</span>'


def sit_summary(b):
    return f'Pull requests merged since SIT {b["from"]}.' if b.get('from') else 'Pull requests in this SIT build.'


def live_summary(r):
    return (f'Everything that changed since LIVE {r["from"]}, and the version for clients.' if r.get('from')
            else 'Everything in this LIVE release, and the version for clients.')


SIT_LIST = 'One page per SIT build.'
LIVE_LIST = 'One entry per version that went LIVE, each with an internal and a client version.'
COPY_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
             'stroke-linejoin="round" aria-hidden="true"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/>'
             '<path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>')
# The LIVE page's switch: All changes or Client email; an address ending in #client opens the email.
SWITCH_JS = ("<script>(function(){var tabs=document.querySelectorAll('.rn-views [data-view]');"
             "function show(v){tabs.forEach(function(b){b.setAttribute('aria-selected',String(b.dataset.view===v));});"
             "document.querySelectorAll('.rn-view').forEach(function(s){s.hidden=s.dataset.view!==v;});}"
             "tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.view);});});"
             "if(location.hash==='#client')show('client');})();</script>\n")


# ---------- the hub's list ----------

def js(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def entry(fields):
    return '      {\n' + ''.join(f'        {k}: {v},\n' for k, v in fields) + '      },\n'


def hub_entries(builds, releases):
    out = [entry([('folder', "'release-notes'"), ('category', "'SIT'"), ('file', "'release-notes/sit.html'"),
                  ('heading', 'true'), ('label', "'SIT builds'"), ('description', js(SIT_LIST))])]
    for b in builds:
        out.append(entry([('folder', "'release-notes'"), ('category', "'SIT'"),
                          ('file', js(f'release-notes/sit-{b["version"]}.html')), ('parent', "'release-notes/sit.html'"),
                          ('group', js(month(b['date']))), ('label', js(f'SIT {b["version"]}')),
                          ('description', js(sit_summary(b)))]))
    out.append(entry([('folder', "'release-notes'"), ('category', "'LIVE'"), ('file', "'release-notes/live.html'"),
                      ('heading', 'true'), ('label', "'LIVE releases'"), ('description', js(LIVE_LIST))]))
    for r in releases:
        out.append(entry([('folder', "'release-notes'"), ('category', "'LIVE'"),
                          ('file', js(f'release-notes/live-{r["version"]}.html')), ('parent', "'release-notes/live.html'"),
                          ('group', js(month(r['date']))), ('label', js(f'LIVE {r["version"]}')),
                          ('description', js(live_summary(r)))]))
    return START + ''.join(out) + END


def list_in_hub(index, block):
    """Put the Release Notes entries in the hub's TEMPLATES, between the markers (added before
    the Others entries the first time)."""
    text = index.read_text(encoding='utf-8')
    if START in text:
        a = text.index(START)
        b = text.index(END, a) + len(END)
        text = text[:a] + block + text[b:]
    else:
        tpl = text.index('const TEMPLATES = [')
        anchor = text.find('      // --- Others', tpl)
        if anchor < 0:
            anchor = text.index('\n    ];', tpl) + 1
        text = text[:anchor] + block + '\n' + text[anchor:]
    index.write_text(text, encoding='utf-8', newline='\n')


# ---------- main ----------

def themed_css(product):
    """The shared look in the product's colours (theme: brand, link, hub-soft)."""
    css = (HERE / 'release-notes.css').read_text(encoding='utf-8')
    brand = product.setting('theme', 'brand')
    link = product.setting('theme', 'link') or brand
    soft = product.setting('theme', 'hub-soft')
    if brand:
        css = re.sub(r'--brand: #[0-9A-Fa-f]{6};', f'--brand: {brand.strip(chr(34))};', css, count=1)
    if link:
        link = link.strip('"')
        css = re.sub(r'--link: #[0-9A-Fa-f]{6};', f'--link: {link};', css, count=1)
        css = re.sub(r'--info: #[0-9A-Fa-f]{6};', f'--info: {link};', css, count=1)
    if soft:
        soft = soft.strip('"')
        css = re.sub(r'--brand-soft: #[0-9A-Fa-f]{6};', f'--brand-soft: {soft};', css, count=1)
        css = re.sub(r'--info-soft: #[0-9A-Fa-f]{6};', f'--info-soft: {soft};', css, count=1)
    return css


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument('product', help='products/<product>')
    ap.add_argument('--data', help='the data: an address or a folder (default: release_notes: data: in product.yml)')
    a = ap.parse_args()
    product = Product(a.product)
    source = a.data or product.setting('release_notes', 'data')
    if not source:
        raise SystemExit(f'{product.yml_path} has no release_notes: data: (the address of the release notes data). '
                         'Set it, or pass --data.')
    get = reader(source)
    out = product.dir / 'release-notes'
    out.mkdir(exist_ok=True)

    builds = newest_first(get('sit/index.json'))
    releases = newest_first(get('live/index.json'))
    clients = {}
    for f in (out / 'client').glob('*.json') if (out / 'client').exists() else []:
        clients[f.stem] = json.loads(f.read_text(encoding='utf-8'))

    pages = Pages(product)
    keep = {'sit.html', 'live.html'}
    write = lambda name, text: (out / name).write_text(text, encoding='utf-8', newline='\n')
    for b in builds:
        b.update(get(f'sit/{b["version"]}.json'))   # the list's columns count its changes too
        write(f'sit-{b["version"]}.html', pages.sit_build(b))
        keep.add(f'sit-{b["version"]}.html')
    for r in releases:
        data = get(f'live/{r["version"]}/meta.json')
        write(f'live-{r["version"]}.html', pages.live_release({**r, **data}, clients.get(r['version'])))
        keep.add(f'live-{r["version"]}.html')
    write('sit.html', pages.sit_list(builds))
    write('live.html', pages.live_list(releases, clients))
    write('release-notes.css', themed_css(product))
    for old in out.glob('*.html'):
        if old.name not in keep:
            old.unlink()
            print(f'  removed release-notes/{old.name}')
    print(f'  wrote {len(builds)} SIT and {len(releases)} LIVE pages in release-notes/ from {source}')

    list_in_hub(product.dir / 'index.html', hub_entries(builds, releases))
    sys.path.insert(0, str(TOOLKIT / 'hub'))
    sys.argv = ['build_pages.py', str(product.dir)]
    import build_pages
    build_pages.main()


if __name__ == '__main__':
    main()
