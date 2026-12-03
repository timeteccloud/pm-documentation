#!/usr/bin/env python3
"""
Build the i-Neighbour 2.0 user guides.

Each guide is written in Markdown under src/<slug>.md and built into
<slug>.html beside this file, with index.html, the home page that lists every
guide. Never edit a built .html by hand: the next build overwrites it.

    python build_guides.py            # every guide, and the home page
    python build_guides.py <slug>     # one guide, and the home page

The writing rules are in references/style-guide.md beside this file. Its
```style-gate block lists the banned words: a guide with one is not written,
and the build exits non-zero.

Only a small Markdown subset is read, the one the guide template uses:
front matter, ## to #### headings, numbered and bulleted lists (nested by
indentation), > callouts, ![alt](src) images on their own line, **bold**,
*italic*, `code`, [links](href), ``` fences and pipe tables. Pillow is
optional; with it, screenshots are sized on the page (a phone screenshot at
most 300 px wide, a wide image at half its width).
"""
import datetime
import html
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / 'src'
# The writing rules, with the banned-word list the build enforces. Looked for
# in the places the skill package and this repo keep them.
STYLE_GUIDE = next((p for p in (HERE / '_template' / 'references' / 'style-guide.md',
                                HERE / 'references' / 'style-guide.md',
                                HERE / 'style-guide.md') if p.exists()), None)
ALLOW = '<!-- guide-style: ok -->'

# The left list's sections, in reading order. A guide's `section:` must be
# one of these; SKILL.md explains each one.
SECTIONS = [
    'Getting started',
    'Your unit',
    'Visitors',
    'Payments and requests',
    'Community',
    'Safety',
    'Property handover',
]


# ---------------------------------------------------------------- style gate
def load_rules():
    if STYLE_GUIDE is None:
        return []
    text = STYLE_GUIDE.read_text(encoding='utf-8')
    m = re.search(r'```style-gate\r?\n(.*?)```', text, re.S)
    if not m:
        sys.exit(f'No ```style-gate block in {STYLE_GUIDE}')
    return [tuple(p.strip() for p in line.split(' :: '))
            for line in m.group(1).splitlines() if line.strip()]


def style_check(path, lines, first_body_line):
    """Lines of the guide outside fences and comments; returns problems."""
    rules = load_rules()
    problems, in_fence = [], False
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith('```'):
            in_fence = not in_fence
            continue
        if in_fence or ALLOW in line:
            continue
        # Front matter keys are not prose; their values are.
        text = re.sub(r'^\w+:\s*', '', line) if n < first_body_line else line
        # Image and link targets are paths, not prose.
        text = re.sub(r'\]\([^)]*\)', ']', text)
        for name, pattern, fix in rules:
            m = re.search(pattern, text, re.I)
            if m:
                problems.append((n, name, m.group(0), fix, line.strip()[:96]))
    return problems


# ---------------------------------------------------------------- markdown
def inline(text):
    """Inline Markdown on one escaped run of text."""
    codes = []

    def keep_code(m):
        codes.append('<code>' + html.escape(m.group(1)) + '</code>')
        return f'\x00{len(codes) - 1}\x00'

    text = re.sub(r'`([^`]+)`', keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',
                  lambda m: f'<a href="{html.escape(m.group(2))}"'
                  + (' download' if m.group(2).endswith('.csv') else '')
                  + f'>{m.group(1)}</a>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', text)
    text = text.replace('›', '<span class="path">›</span>')
    return re.sub(r'\x00(\d+)\x00', lambda m: codes[int(m.group(1))], text)


# Callout icons, one per kind (Verkada/GitBook-style hints).
CALLOUT_ICONS = {
    'Note': '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="currentColor"/>'
            '<path d="M10 9v5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="6.2" r="1.1" fill="#fff"/></svg>',
    'Important': '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="currentColor"/>'
                 '<path d="M10 5.5v5.5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="14" r="1.1" fill="#fff"/></svg>',
    'Warning': '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.8 19 17.5H1z" fill="currentColor" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'
               '<path d="M10 7.5v4.5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="14.6" r="1.1" fill="#fff"/></svg>',
}

FILE_ITEM_RE = re.compile(r'^\[([^\]]+)\]\((files/[^)\s]+)\)(?:\s+[-–—]\s+(.+))?$')
FILE_ICON = ('<svg class="fi" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 2h7l4 4v12H5z" fill="none" '
             'stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="M12 2v4h4" fill="none" '
             'stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>')
DOWNLOAD_ICON = ('<svg class="dl" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v10M6 9l4 4 4-4M4 16h12" '
                 'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

LIST_RE = re.compile(r'^(\s*)(\d+\.|[-*])\s+(.*)$')
IMG_RE = re.compile(r'^!\[([^\]]*)\]\(([^)\s]+)\)\s*$')
PLACEHOLDER_RE = re.compile(r'^\[Screenshot:\s*(.*)\]\s*$')
warnings = []
used_ids = set()


def dedent(lines, n):
    return [l[n:] if l[:n].strip() == '' else l.lstrip() for l in lines]


def blocks(lines):
    """Markdown lines -> HTML string."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s or (s.startswith('<!--') and s.endswith('-->')):
            i += 1
            continue

        if s.startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith('```'):
                j += 1
            body = '\n'.join(dedent(lines[i + 1:j], len(line) - len(line.lstrip())))
            out.append(f'<pre><code>{html.escape(body)}</code></pre>')
            i = j + 1
            continue

        m = re.match(r'^(#{2,4})\s+(.*)$', s)
        if m:
            level = len(m.group(1))
            text = m.group(2)
            slug = base = re.sub(r'[^a-z0-9]+', '-', re.sub(r'\*|`', '', text).lower()).strip('-')
            n = 2
            while slug in used_ids:
                slug, n = f'{base}-{n}', n + 1
            used_ids.add(slug)
            out.append(f'<h{level} id="{slug}">{inline(text)}</h{level}>')
            i += 1
            continue

        m = IMG_RE.match(s)
        if m:
            alt, src = m.groups()
            size = ''
            if not (HERE / src).exists():
                warnings.append(f'missing screenshot: {src}')
            else:
                # Never stretched to fill the column: a phone screenshot
                # shows at most 300 px wide, whatever resolution it was
                # taken at; a wide image (a slide) at half its width.
                try:
                    from PIL import Image
                    im = Image.open(HERE / src)
                    w, h = im.size
                    dw = min(w, 300) if h > w * 1.5 else w // 2
                    size = f' width="{dw}" height="{h * dw // w}"'
                    # A phone cut out with its frame: no box around it.
                    if im.mode == 'RGBA':
                        size += ' class="device"'
                except ImportError:
                    pass
            out.append(f'<figure><img src="{html.escape(src)}"{size} alt="{html.escape(alt)}">'
                       f'<figcaption>{inline(alt)}</figcaption></figure>')
            i += 1
            continue

        m = PLACEHOLDER_RE.match(s)
        if m:
            warnings.append(f'screenshot placeholder: {m.group(1)}')
            out.append(f'<div class="shot-todo">Screenshot to capture: {inline(m.group(1))}</div>')
            i += 1
            continue

        if s.startswith('>'):
            j = i
            quote = []
            while j < len(lines) and lines[j].strip().startswith('>'):
                quote.append(re.sub(r'^\s*>\s?', '', lines[j]))
                j += 1
            first = quote[0]
            m2 = re.match(r'\*\*(Note|Important|Warning):\*\*\s*', first)
            kind = m2.group(1) if m2 else 'Note'
            if m2:
                quote[0] = first[m2.end():]
            out.append(f'<aside class="callout {kind.lower()}" role="note" aria-label="{kind}">'
                       f'{CALLOUT_ICONS[kind]}<div>{blocks(quote)}</div></aside>')
            i = j
            continue

        if s.startswith('|'):
            j = i
            rows = []
            while j < len(lines) and lines[j].strip().startswith('|'):
                rows.append([c.strip() for c in lines[j].strip().strip('|').split('|')])
                j += 1
            head, body = rows[0], [r for r in rows[1:] if not re.match(r'^:?-+:?$', r[0])]
            out.append('<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head)
                       + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>'
                                 for r in body)
                       + '</tbody></table>')
            i = j
            continue

        m = LIST_RE.match(line)
        if m:
            indent = len(m.group(1))
            ordered = m.group(2)[0].isdigit()
            tag = 'ol' if ordered else 'ul'
            items = []
            first_no = m.group(2)[:-1] if ordered else '1'
            firsts = []
            while i < len(lines):
                # A blank line between items (after a screenshot inside a
                # step) does not end the list.
                k = i
                while k < len(lines) and lines[k].strip() == '':
                    k += 1
                m = LIST_RE.match(lines[k]) if k < len(lines) else None
                if not m or len(m.group(1)) != indent or m.group(2)[0].isdigit() != ordered:
                    break
                i = k
                content_col = len(m.group(1)) + len(m.group(2)) + 1
                item = [m.group(3)]
                i += 1
                # Continuation: blank lines, or lines indented past the marker.
                while i < len(lines):
                    nxt = lines[i]
                    if nxt.strip() == '':
                        k = i
                        while k < len(lines) and lines[k].strip() == '':
                            k += 1
                        if k < len(lines) and len(lines[k]) - len(lines[k].lstrip()) > indent:
                            item.extend(lines[i:k])
                            i = k
                            continue
                        break
                    if len(nxt) - len(nxt.lstrip()) > indent:
                        item.append(nxt)
                        i += 1
                        continue
                    break
                first, rest = item[0], dedent(item[1:], content_col)
                firsts.append((first, rest))
                # A result line right after the action stays in the step.
                body = f'<p>{inline(first)}</p>' + blocks(rest)
                items.append(f'<li>{body}</li>')
            # A bullet list of nothing but file links becomes download cards:
            #   - [users_template.csv](files/users_template.csv) - What it is for
            cards = [FILE_ITEM_RE.match(f) for f, r in firsts]
            if not ordered and all(cards) and not any(r for f, r in firsts):
                out.append('<ul class="files">' + ''.join(
                    f'<li><a href="{html.escape(c.group(2))}" download>{FILE_ICON}'
                    f'<span><b>{html.escape(c.group(1))}</b>'
                    + (f'<small>{inline(c.group(3))}</small>' if c.group(3) else '')
                    + f'</span>{DOWNLOAD_ICON}</a></li>' for c in cards) + '</ul>')
                continue
            start = (f' start="{first_no}" style="--start:{first_no}"'
                     if first_no != '1' else '')
            out.append(f'<{tag}{start}>' + ''.join(items) + f'</{tag}>')
            continue

        # Paragraph: consecutive plain lines.
        j = i
        para = []
        while j < len(lines):
            t = lines[j].strip()
            if (not t or t.startswith(('#', '>', '```', '|')) or LIST_RE.match(lines[j])
                    or IMG_RE.match(t) or PLACEHOLDER_RE.match(t)):
                break
            para.append(t)
            j += 1
        text = ' '.join(para)
        cls = ' class="result"' if re.fullmatch(r'\*[^*].*\*', text) else ''
        out.append(f'<p{cls}>{inline(text)}</p>')
        i = j
    return ''.join(out)


# ---------------------------------------------------------------- page
def last_updated(path):
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', str(path)],
                             capture_output=True, text=True, cwd=HERE).stdout.strip()
        if out:
            return datetime.date.fromisoformat(out)
    except (OSError, ValueError):
        pass
    return datetime.date.fromtimestamp(path.stat().st_mtime)


CSS = """
:root{--bg:#fff;--ink:#1d2330;--muted:#5d6472;--line:#e6e8ec;--soft:#f6f7f9;
--brand:#0B7BC1;--brand-soft:#eef6fc;--brand-line:#cfe5f4;--brand-mid:#dcecf8;--imp:#8a6d00;--imp-soft:#fbf8e6;--imp-line:#efe6b4;--warn:#b42318;--warn-soft:#fdf0ef;--todo:#ed5145}
*{box-sizing:border-box}
html{background:var(--bg);scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:15.5px/1.7 'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif}
.layout{display:grid;grid-template-columns:248px minmax(0,780px) 248px;gap:56px;justify-content:center;padding:32px 40px 96px}
.side{position:sticky;top:32px;align-self:start;height:calc(100vh - 64px);overflow-y:auto;font-size:13.5px;padding-right:24px}
.side a{display:block;color:#737985;padding:5px 0;line-height:1.4}
.side a:hover{color:var(--ink);text-decoration:none}
.side a.on{color:var(--brand);font-weight:500}
.side a.nav-home{font-size:14px;font-weight:700;color:var(--ink)!important;margin:0 0 8px}
.side a.nav-home.on{color:var(--brand)!important}
.crumbs a{color:var(--muted)}
.crumbs a+span::before,.crumbs span+span::before{content:'›';margin:0 8px;color:#a0a6b0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:12px 0 8px}
.card{display:flex;flex-direction:column;gap:4px;padding:16px 18px;border:1px solid var(--line);border-radius:12px;color:var(--ink);transition:border-color .15s,background .15s}
.card:hover{border-color:var(--brand-line);background:var(--brand-soft);text-decoration:none}
.card b{font-size:15px}
.card span{font-size:13.5px;line-height:1.5;color:var(--muted)}
.nav-portal{font-size:14px;color:var(--ink);margin:0 0 18px}
.nav-portal:not(:first-child){margin-top:28px}
.nav-section{font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.07em;color:var(--ink);margin:18px 0 6px}
.nav-section:first-child{margin-top:4px}
.rail{position:sticky;top:32px;align-self:start;min-height:calc(100vh - 64px);max-height:calc(100vh - 64px);overflow-y:auto;overflow-x:hidden;padding-right:8px}
.crumbs{font-size:13px;color:var(--muted);margin:0 0 14px}
.crumbs span+span::before{content:'›';margin:0 8px;color:#a0a6b0}
h1{font-size:32px;line-height:1.2;letter-spacing:-.01em;margin:0 0 12px}
.summary{color:#7b818d;margin:0 0 32px;font-size:17px}
.updated{color:var(--muted);font-size:13px;margin:48px 0 0;padding-top:16px;border-top:1px solid var(--line)}
h2{font-size:24px;margin:48px 0 8px;padding-top:32px;border-top:1px solid var(--line);scroll-margin-top:8px}
h3{font-size:19px;margin:36px 0 10px;scroll-margin-top:24px}
h2+h3{margin-top:20px}
li h3,li h4{font-size:15.5px;margin:16px 0 6px}
h4{font-size:15.5px;margin:22px 0 6px}
p{margin:0 0 12px}
ul{margin:0 0 14px;padding-left:22px}
ul>li{margin:6px 0}
ol{margin:0 0 14px;padding:0;list-style:none;counter-reset:step}
ol[start]{counter-reset:step calc(var(--start) - 1)}
ol>li{counter-increment:step;position:relative;padding:0 0 0 48px;margin:0;padding-bottom:20px}
ol>li::before{content:counter(step);position:absolute;left:0;top:0;width:30px;height:30px;border-radius:50%;
background:var(--brand);color:#fff;font-weight:600;font-size:14px;display:flex;align-items:center;justify-content:center}
ol>li::after{content:'';position:absolute;left:14.5px;top:36px;bottom:4px;border-left:1.5px dotted #a9cfe9}
ol>li:last-child::after{display:none}
ol ol{margin:8px 0 4px}
ol ol>li{padding:0 0 10px 34px}
ol ol>li::before{width:22px;height:22px;font-size:12px;top:3px;background:var(--brand-soft);color:var(--brand)}
ol ol>li::after{display:none}
li>p{margin:0 0 4px}
p.result{color:var(--muted)}
b{font-weight:600}
.path{color:var(--muted);padding:0 1px}
a{color:var(--brand);text-decoration:none}
a:hover{text-decoration:underline}
code{font:13px/1.4 ui-monospace,Consolas,monospace;background:var(--soft);border-radius:4px;padding:1px 5px}
pre{background:var(--soft);border-radius:8px;padding:12px 14px;overflow-x:auto}
pre code{background:none;padding:0}
figure{margin:16px 0 22px}
figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;box-shadow:0 1px 3px rgba(16,24,40,.06)}
figure img.device{border:0;border-radius:0;box-shadow:none}
figcaption{font-size:13px;color:var(--muted);margin-top:8px}
.shot-todo{border:2px dashed var(--todo);color:var(--todo);border-radius:10px;padding:18px;margin:12px 0;text-align:center;font-size:13px}
.files{list-style:none;margin:12px 0 16px;padding:0;display:grid;gap:8px}
.files li{margin:0}
.files a{display:flex;align-items:center;gap:12px;padding:10px 14px;border:1px solid var(--line);border-radius:10px;color:var(--ink);text-decoration:none;transition:border-color .15s,background .15s}
.files a:hover{border-color:var(--brand-line);background:var(--brand-soft);text-decoration:none}
.files .fi{width:20px;height:20px;flex:none;color:var(--brand)}
.files span{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.35}
.files b{font-weight:600;font-size:14px}
.files small{color:var(--muted);font-size:13px}
.files .dl{width:18px;height:18px;flex:none;color:var(--muted)}
.files a:hover .dl{color:var(--brand)}
.callout{display:flex;gap:12px;align-items:flex-start;border:1px solid var(--brand-line);background:var(--brand-soft);border-radius:10px;padding:14px 18px;margin:18px 0;color:var(--ink)}
.callout .ic{width:18px;height:18px;flex:none;margin-top:4px;color:var(--brand)}
.callout>div{min-width:0}
.callout.important{border-color:var(--imp-line);background:var(--imp-soft)}
.callout.important .ic{color:var(--imp)}
.callout.warning{border-color:#f5c9c4;background:var(--warn-soft)}
.callout.warning .ic{color:#d92d20}
.callout p:last-child{margin:0}
.callout ul{margin:0;padding-left:18px}
table{border-collapse:collapse;width:100%;margin:8px 0 16px;font-size:14px}
th,td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}
th{font-size:12.5px;color:var(--muted);font-weight:600;border-bottom-width:2px}
.toc{font-size:13.5px}
.rail,.side{scrollbar-width:thin;scrollbar-color:transparent transparent}
.rail:hover,.side:hover{scrollbar-color:#cfd3da transparent}
.rail::-webkit-scrollbar,.side::-webkit-scrollbar{width:4px}
.rail::-webkit-scrollbar-track,.side::-webkit-scrollbar-track{background:transparent}
.rail::-webkit-scrollbar-thumb,.side::-webkit-scrollbar-thumb{background:transparent;border-radius:4px}
.rail:hover::-webkit-scrollbar-thumb,.side:hover::-webkit-scrollbar-thumb{background:#cfd3da}
.toc p{display:flex;align-items:center;gap:6px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.07em;color:#5d6472;margin:0 0 12px}
.toc p svg{width:13px;height:13px;flex:none}
.toc ul{list-style:none;margin:0;padding:0}
.toc li{margin:0}
.toc a{display:block;padding:4px 0;line-height:1.35;color:#5d6472}
.toc ul.sub{margin:2px 0 8px 2px;padding-left:12px;border-left:1px solid var(--line)}
.toc ul.sub{font-size:13px}
.toc ul.sub a{color:#737985;padding:4px 0}
.toc a:hover{color:var(--ink);text-decoration:none}
.toc a.on{color:var(--brand);font-weight:500}
.feedback{margin-top:20px;padding-top:20px;border-top:1px solid var(--line)}
.feedback p{color:#5d6472;font-size:13.5px;margin:0 0 10px}
.faces{display:inline-flex;gap:4px;padding:4px 6px;border:1px solid var(--line);border-radius:999px}
.faces button{width:32px;height:32px;border:0;border-radius:50%;background:none;color:#9aa0aa;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background .15s,color .15s}
.faces button:hover{background:var(--soft);color:var(--ink)}
.faces button[aria-pressed="true"]{background:var(--brand-mid);color:var(--brand)}
.faces svg{width:20px;height:20px}
.feedback .thanks{display:none;margin:12px 0 0;font-size:13.5px;color:var(--brand)}
.feedback.done .thanks{display:block}
.comment{display:none;position:relative;margin-top:12px}
.feedback.voted .comment{display:block}
.comment textarea{display:block;width:100%;min-height:112px;resize:vertical;border:1px solid var(--line);border-radius:12px;
padding:12px 14px 48px;font:inherit;font-size:14px;line-height:1.5;color:var(--ink);background:#fff}
.comment textarea::placeholder{color:#a0a6b0}
.comment textarea:focus{outline:none;border-color:var(--brand);box-shadow:0 0 0 3px var(--brand-soft)}
.comment button{position:absolute;right:10px;bottom:10px;border:0;border-radius:8px;padding:6px 12px;font:inherit;font-size:13px;font-weight:500;
background:var(--brand);color:#fff;cursor:pointer}
.comment button:disabled{background:var(--brand-soft);color:#8fb9d8;cursor:default}
.embedded .side{display:none}
.embedded .layout{grid-template-columns:minmax(0,780px) 248px}
@media (max-width:1200px){.layout{grid-template-columns:220px minmax(0,1fr)}.rail{position:static;grid-column:2;min-height:0;max-height:none;padding:0;border:0}.toc{display:none}.feedback{margin-top:8px}}
@media (max-width:1200px){.embedded .layout{grid-template-columns:minmax(0,1fr)}.embedded .rail{grid-column:1}}
@media (max-width:820px){.layout{grid-template-columns:minmax(0,1fr)}.side{display:none}.rail{grid-column:1}}
@media (max-width:600px){.layout{padding:24px 16px 64px}h1{font-size:26px}}
"""

TOC_JS = """
(function(){
  var links=[].slice.call(document.querySelectorAll('.toc a'));
  if(!links.length||!('IntersectionObserver' in window))return;
  var byId={};links.forEach(function(a){byId[a.getAttribute('href').slice(1)]=a;});
  links[0].classList.add('on');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting){links.forEach(function(a){a.classList.remove('on');});
      var a=byId[e.target.id];if(a)a.classList.add('on');}});},{rootMargin:'0px 0px -70% 0px'});
  document.querySelectorAll('main > h2[id], main > h3[id]').forEach(function(h){io.observe(h);});
})();

(function(){
  // Feedback: a face, then an optional comment. Kept in this browser
  // only (localStorage); nothing is sent anywhere yet.
  var box=document.querySelector('.feedback');if(!box)return;
  var key='inb-guide-feedback:'+location.pathname;
  var faces=box.querySelectorAll('.faces button'), form=box.querySelector('.comment'),
      text=form.querySelector('textarea'), send=form.querySelector('button');
  var state={};
  try{state=JSON.parse(localStorage.getItem(key))||{};}catch(e){}
  function save(){try{localStorage.setItem(key,JSON.stringify(state));}catch(e){}}
  function render(){
    faces.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.v===state.vote));});
    box.classList.toggle('voted',!!state.vote&&!state.sent);
    box.classList.toggle('done',!!state.sent);
    send.disabled=!text.value.trim();
  }
  faces.forEach(function(b){b.addEventListener('click',function(){
    state.vote=b.dataset.v;state.sent=false;save();render();text.focus();});});
  text.addEventListener('input',render);
  form.addEventListener('submit',function(e){e.preventDefault();
    if(!text.value.trim())return;state.comment=text.value.trim();state.sent=true;save();render();});
  render();
})();
"""


def read_meta(path):
    """(front matter dict, index of the first body line, all lines)."""
    lines = path.read_text(encoding='utf-8').split('\n')
    meta, body_start = {}, 0
    if lines and lines[0].strip() == '---':
        end = lines.index('---', 1) if '---' in lines[1:] else -1
        if end < 0:
            sys.exit(f'{path.name}: front matter has no closing ---')
        for l in lines[1:end]:
            if ':' in l:
                k, v = l.split(':', 1)
                meta[k.strip()] = v.strip()
        body_start = end + 1
    for key in ('title', 'portal', 'section', 'summary'):
        if not meta.get(key):
            sys.exit(f'{path.name}: front matter is missing "{key}"')
    if meta['section'] not in SECTIONS:
        sys.exit(f'{path.name}: section "{meta["section"]}" is not one of: '
                 + ', '.join(SECTIONS))
    meta['slug'] = path.stem
    return meta, body_start, lines


def nav_html(guides, current):
    """The left list: every guide, under its section, in SECTIONS order."""
    home = ' class="nav-home on" aria-current="page"' if current == 'index' else ' class="nav-home"'
    out, portal, section = [f'<a href="index.html"{home}>{html.escape(HOME_TITLE)}</a>'], None, None
    for g in guides:
        if g['portal'] != portal:
            portal, section = g['portal'], None
        if g['section'] != section:
            section = g['section']
            out.append(f'<p class="nav-section">{html.escape(section)}</p>')
        cls = ' class="on" aria-current="page"' if g['slug'] == current else ''
        out.append(f'<a href="{g["slug"]}.html"{cls}>{html.escape(g["title"])}</a>')
    return ''.join(out)


FEEDBACK = """<section class="feedback" aria-label="Feedback"><p>Was this helpful?</p><div class="faces"><button type="button" data-v="yes" aria-label="Yes" title="Yes"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".14"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/><path d="M8.5 14.5c1 1.3 2.2 2 3.5 2s2.5-.7 3.5-2"/></svg></button><button type="button" data-v="meh" aria-label="Somewhat" title="Somewhat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".14"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/><path d="M9 15h6"/></svg></button><button type="button" data-v="no" aria-label="No" title="No"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".14"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/><path d="M8.5 16.5c1-1.3 2.2-2 3.5-2s2.5.7 3.5 2"/></svg></button></div><form class="comment"><textarea aria-label="Anything you'd like to add?" placeholder="Anything you'd like to add?"></textarea><button type="submit" disabled>Submit</button></form><p class="thanks">Thanks for your feedback.</p></section>"""


def page_html(title, description, source, nav, crumbs, h1, summary, content, toc, feedback):
    """The page shell every built page shares."""
    feedback_html = FEEDBACK if feedback else ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(description)}">
<!-- Built by docs/user-guide-inb/build_guides.py from {source}. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
<style>{CSS}</style>
<script>
// Inside the docs hub the hub's own sidebar lists the guides, so the
// left list shows only when the guide is opened in its own tab.
try{{if(window.self!==window.top)document.documentElement.classList.add('embedded');}}catch(e){{document.documentElement.classList.add('embedded');}}
</script>
</head>
<body>
<div class="layout">
<nav class="side" aria-label="User guides">{nav}</nav>
<main>
<p class="crumbs">{crumbs}</p>
<h1>{h1}</h1>
<p class="summary">{summary}</p>
{content}
</main>
<aside class="rail"><nav class="toc" aria-label="On this page"><p><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M2 4h1M2 8h1M2 12h1M6 4h8M6 8h8M6 12h8"/></svg>On this page</p><ul>{toc}</ul></nav>
{feedback_html}</aside>
</div>
<script>{TOC_JS}</script>
</body>
</html>
"""


def build(path, guides):
    meta, body_start, lines = read_meta(path)

    problems = style_check(path, lines, body_start + 1)
    if problems:
        print(f'\nSTYLE ERRORS in {path.name} ({len(problems)}) - the page was NOT written.\n',
              file=sys.stderr)
        for n, name, word, fix, text in problems:
            print(f'  {n:>4}  {name}: "{word}"  ->  {fix}', file=sys.stderr)
            print(f'        {text}', file=sys.stderr)
        print(f'\n  Rules: {STYLE_GUIDE}', file=sys.stderr)
        print(f'  A deliberate exception takes a trailing  {ALLOW}\n', file=sys.stderr)
        return False

    warnings.clear()
    used_ids.clear()
    content = blocks(lines[body_start:])
    d = last_updated(path)
    updated = f'{d.day} {d:%B %Y}'  # month in words: 03/04 reads two ways
    title = html.escape(meta['title'])
    # Top-level sections only; the Option subheadings sit inside steps.
    # Two levels, like the page: task groups (h2) and the tasks in them
    # (h3). Headings inside steps are h4 and stay out of the list.
    toc, open_sub = [], False
    for level, i, t in re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', content):
        t = re.sub(r'<[^>]+>', '', t)
        if level == '2':
            if open_sub:
                toc.append('</ul>')
            if toc:
                toc.append('</li>')
            toc.append(f'<li><a href="#{i}">{t}</a>')
            open_sub = False
        else:
            if not open_sub:
                toc.append('<ul class="sub">')
                open_sub = True
            toc.append(f'<li><a href="#{i}">{t}</a></li>')
    if open_sub:
        toc.append('</ul>')
    if toc:
        toc.append('</li>')
    toc = ''.join(toc)
    crumbs = ('<a href="index.html">User Guide</a>'
              f'<span>{html.escape(meta["portal"])}</span><span>{html.escape(meta["section"])}</span>')
    page = page_html(title, meta['summary'], f'src/{path.name}', nav_html(guides, meta['slug']),
                     crumbs, inline(meta['title']), inline(meta['summary']),
                     content + f'\n<p class="updated">Last updated {updated}</p>', toc, feedback=True)
    out = HERE / (path.stem + '.html')
    out.write_text(page, encoding='utf-8', newline='\n')
    print(f'  wrote {out.name}')
    for w in warnings:
        print(f'    warning: {w}')
    return True


HOME_TITLE = 'i-Neighbour 2.0 User Guide'
HOME_SUMMARY = ('Step-by-step help for residents using the i-Neighbour 2.0 app: activate your '
                'account, manage your unit and visitors, pay bills, send requests and more.')


def build_index(guides):
    """index.html: every guide as a card, under its section."""
    content, toc, section = [], [], None
    for g in guides:
        if g['section'] != section:
            if section is not None:
                content.append('</div>')
            section = g['section']
            sid = re.sub(r'[^a-z0-9]+', '-', section.lower()).strip('-')
            content.append(f'<h2 id="{sid}">{html.escape(section)}</h2><div class="cards">')
            toc.append(f'<li><a href="#{sid}">{html.escape(section)}</a></li>')
        content.append(f'<a class="card" href="{g["slug"]}.html"><b>{html.escape(g["title"])}</b>'
                       f'<span>{inline(g["summary"])}</span></a>')
    content.append('</div>')
    page = page_html(HOME_TITLE, HOME_SUMMARY, 'the front matter of src/*.md', nav_html(guides, 'index'),
                     '<span>User Guide</span><span>Resident App</span>', html.escape(HOME_TITLE),
                     inline(HOME_SUMMARY), ''.join(content), ''.join(toc), feedback=False)
    out = HERE / 'index.html'
    out.write_text(page, encoding='utf-8', newline='\n')
    print(f'  wrote {out.name}')


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    files = sorted(SRC.glob('*.md'))
    if only:
        files = [f for f in files if f.stem == only]
        if not files:
            sys.exit(f'No guide src/{only}.md')
    if not files:
        print('No guides in src/ yet.')
        return
    # Every page lists every guide, so the list is read from all of them.
    guides = sorted((read_meta(f)[0] for f in sorted(SRC.glob('*.md'))),
                    key=lambda g: (g['portal'], SECTIONS.index(g['section']),
                                   int(g.get('order', 999)), g['title']))
    if STYLE_GUIDE is None:
        print('  warning: no style-guide.md found, so the banned-word check is skipped')
    ok = all([build(f, guides) for f in files])
    build_index(guides)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
