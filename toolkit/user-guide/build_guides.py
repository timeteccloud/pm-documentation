#!/usr/bin/env python3
"""
Build the user guides.

Shared by every product. Each product's guides are written in Markdown
under products/<product>/user-guide/src/<slug>.md and built into <slug>.html
in that folder, which the product's docs hub opens. Never edit a built .html
by hand: the next build overwrites it.

    python toolkit/user-guide/build_guides.py products/sentritec/user-guide
    python products/sentritec/user-guide/build_guides.py add-a-user   # same, via the product's wrapper

The look is in user-guide.css beside this file, in the product's theme colour
(theme: brand in its product.yml). The writing rules are shared, in the
write-user-guide skill (.claude/skills/write-user-guide/references/); each
product adds its own values in its house-style/user-guide.md. The banned words
are read from the ```style-gate blocks in the skill's writing-rules.md and the
product's house-style/user-guide.md; a guide with a banned word is not written,
and the build exits non-zero.

Only a small Markdown subset is read, the one the guide template uses:
front matter, ## and ### headings, numbered and bulleted lists (nested by
indentation), > callouts, ![alt](src) images on their own line, **bold**,
*italic*, `code`, [links](href), ``` fences and pipe tables. No third-party
package is needed.
"""
import datetime
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ALLOW = '<!-- guide-style: ok -->'

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import Product  # noqa: E402  the shared product.yml reader
from lucide import icon  # noqa: E402  the Lucide icons the live app uses
from lightbox import LIGHTBOX  # noqa: E402  click a picture to see it big
import internal_notice  # noqa: E402  the internal-use footer

RULES_DIR = Path(__file__).resolve().parents[2] / '.claude' / 'skills' / 'write-user-guide' / 'references'

# Set by configure() for the product being built.
HERE = SRC = None
SECTIONS = []
LISTS = []        # the left lists (user_guide_lists: in product.yml), each {id, name, portal, summary,
                  # sections}; empty: every guide is in one list
BRAND = ''        # the product's theme colour, #rrggbb
TOP_ROLE = ''     # the role with every permission (top_admin_role: in product.yml)
ICON = ''         # the browser tab's icon, a <link> tag (hub: icon or logo in product.yml)
TABS = ''         # the docs hub's tabs row, so a guide looks the same in the hub and on its own
OTUS = ''         # the Otus panel the Ask button opens (user_guide_header: ask: otus)
NOTICE = internal_notice.footer()  # the internal-use footer; the public build sets it to ''
CHECKED_ONLY = False  # list only guides whose front matter has checked: (user_guide_list: checked)
MARK_UNCHECKED = False  # list every guide, labelling those without checked: (user_guide_list: mark)
HEADER = {}           # the top bar: logo, name, login, ask and support links (user_guide_header: in product.yml)
SEARCH = {}           # each list's guides' titles, summaries and headings, for the top bar's search, by list id
OUT = None            # where the pages are written: HERE, or the public site's user-guide/ (build_public.py)
PUBLISHED = None      # in the public build, the guides it publishes; a link to any other is plain text
LIST_DIRS = False     # in the public build, each list is written to its own folder, named by its id
LIST_SWITCH = True    # the switch between the lists above the left list; the public build leaves it out
# The banned words come from the shared style guide and the product's house style.
GATE_FILES = []


def configure(guide_dir):
    """Point the builder at one product's user-guide folder.

    The folder holds src/, ui/ and files/. The product folder one level up
    holds house-style/user-guide.md (its own banned words, added to the shared
    ones in the skill's writing-rules.md) and product.yml, which gives:
      user_guide_sections:   the left list's sections, in reading order
      user_guide_lists:      more than one left list, one per portal (front
                             matter portal:); each its own address on the
                             public site; leave it out for one list
      theme: brand:          the product's theme colour (required)
      theme: link:           links and the current page in the lists; worked
                             out from brand when not set
      hub: icon:             the browser tab's icon (a file in the product
                             folder); hub: logo when not set
      user_guide_list:       `checked` lists only the guides whose front matter
                             has `checked:`; leave it out to list every guide
      otus_suggestions:      the questions the Otus panel suggests (ask: otus)
      user_guide_header:     the top bar: logo (a file in the product folder),
                             label (text beside it, optional; the product's
                             name when there is no logo), login and ask
                             (links; a button shows only when set; ask: otus
                             opens the Otus panel, toolkit/assistant/)
    """
    global HERE, SRC, SECTIONS, LISTS, CSS, GATE_FILES, BRAND, TOP_ROLE, ICON, TABS, OTUS, CHECKED_ONLY, MARK_UNCHECKED, HEADER
    global OUT, PUBLISHED, LIST_DIRS, LIST_SWITCH
    HERE = Path(guide_dir).resolve()
    OUT, PUBLISHED, LIST_DIRS, LIST_SWITCH = HERE, None, False, True
    SRC = HERE / 'src'
    GATE_FILES = [RULES_DIR / 'writing-rules.md']
    if (HERE.parent / 'house-style' / 'user-guide.md').exists():
        GATE_FILES.append(HERE.parent / 'house-style' / 'user-guide.md')
    product = Product(HERE.parent)
    yml_path = product.yml_path

    def _yml_block(_text, key):
        return product.block(key)
    yml = product.yml
    # A comment is "#" after a space, so a colour such as "#6B4E9E" is kept.
    def clean(line):
        return re.sub(r'\s+#.*$', '', line).strip()

    SECTIONS = [clean(l)[2:].strip() for l in _yml_block(yml, 'user_guide_sections')
                if l.strip().startswith('- ')]
    if not SECTIONS:
        sys.exit(f'{yml_path}: add a user_guide_sections: list')
    # Each list: its id (the public site's folder), then name, portal, summary and
    # sections (comma-separated; user_guide_sections when not set) under it.
    LISTS = []
    lines = product.block('user_guide_lists')
    top = min((len(l) - len(l.lstrip()) for l in lines), default=0)
    for line in lines:
        key, _, value = clean(line).partition(':')
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if len(line) - len(line.lstrip()) == top:
            LISTS.append({'id': key, 'name': key, 'portal': '', 'summary': '', 'sections': SECTIONS})
        elif key == 'sections':
            LISTS[-1]['sections'] = [s.strip() for s in value.split(',') if s.strip()]
        else:
            LISTS[-1][key] = value
    for lst in LISTS:
        if not lst['portal']:
            sys.exit(f'{yml_path}: user_guide_lists: {lst["id"]} needs a portal: (the guides\' front matter portal:)')
    theme = {}
    for line in _yml_block(yml, 'theme'):
        key, _, value = clean(line).partition(':')
        if value.strip():
            theme[key.strip()] = value.strip().strip('"').strip("'")
    # Every product's guides take the product's own theme colour, so a product
    # that has not set one is stopped rather than left on the shared default.
    brand = theme.get('brand', '')
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', brand):
        sys.exit(f'{yml_path}: set the product\'s theme colour, for example\n'
                 f'  theme:\n    brand: "#616794"\n'
                 f'Use the primary colour from the product\'s prototype (six-digit #rrggbb).'
                 + (f' "{brand}" is not one.' if brand else ''))
    CSS = apply_theme(CSS_BASE, theme)
    icon = product.setting('hub', 'icon') or product.setting('hub', 'logo')
    TABS = tabs_html(product)
    OTUS = ''
    if product.setting('user_guide_header', 'ask') == 'otus':
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'assistant'))
        import otus_panel
        OTUS = otus_panel.panel(otus_panel.suggestions(product))
    ICON = f'<link rel="icon" type="image/svg+xml" href="../{html.escape(icon)}">\n' if icon else ''
    BRAND = brand
    TOP_ROLE = product.setting('top_admin_role') or ''
    CHECKED_ONLY = product.setting('user_guide_list') == 'checked'
    MARK_UNCHECKED = product.setting('user_guide_list') == 'mark'
    # Text beside the logo only when label: sets it; with no logo, the product's name.
    HEADER = {'name': product.setting('user_guide_header', 'label') or ''}
    for key in ('home', 'login', 'ask', 'support'):
        HEADER[key] = product.setting('user_guide_header', key) or ''
    logo = product.setting('user_guide_header', 'logo')
    if logo and not (HERE.parent / logo).exists():
        logo = None  # e.g. the template preview, built from a copy without the product's files
    if not logo:
        HEADER['name'] = HEADER['name'] or product.setting('name') or ''
    if logo:
        svg = (HERE.parent / logo).read_text(encoding='utf-8')
        # Sized by the stylesheet, so the file's own width and height go.
        svg = re.sub(r'<metadata>.*?</metadata>|<\?xml.*?\?>|<!--.*?-->', '', svg, flags=re.S)
        HEADER['logo'] = re.sub(r'<svg[^>]*>', lambda m: re.sub(r'\s(width|height)="[^"]*"', '', m.group(0)),
                                svg.strip(), count=1)


# Each tint is the brand colour mixed with white: the share of white.
TINTS = {'brand-soft': 0.93, 'brand-mid': 0.83, 'brand-line': 0.80,
         'brand-dot': 0.60, 'brand-faint': 0.45}


def tint(hex_colour, white):
    """The colour mixed with `white` (0 to 1) parts of white, as #rrggbb."""
    h = hex_colour.lstrip('#')
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{round(c + (255 - c) * white):02x}' for c in rgb)


def link_colour(brand):
    """Links and the current page's entry: the brand's hue, brighter, so they
    read as links next to near-black text. A product can set theme: link."""
    import colorsys
    r, g, b = (int(brand.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, _, _ = colorsys.rgb_to_hls(r, g, b)
    return '#' + ''.join(f'{round(c * 255):02x}' for c in colorsys.hls_to_rgb(h, .5, .5))


def apply_theme(css, theme):
    """Use the product's theme colour (theme: brand in product.yml).

    The lighter tints are worked out from it, so a product sets one colour.
    A tint the product sets itself (e.g. brand-soft) wins over the worked-out one.
    """
    brand = theme.get('brand')
    values = {}
    if brand:
        values['brand'] = brand
        values['link'] = theme.get('link') or link_colour(brand)
        values.update({name: tint(brand, white) for name, white in TINTS.items()})
    values.update({k: v for k, v in theme.items() if k in TINTS})
    for name, value in values.items():
        css = re.sub(rf'--{name}:[^;]+;', f'--{name}:{value};', css, count=1)
    return css


# ---------------------------------------------------------------- style gate
def load_rules():
    """Banned-word rules: the shared style guide's, then the product's own."""
    rules = []
    for path in GATE_FILES:
        text = path.read_text(encoding='utf-8')
        m = re.search(r'```style-gate\r?\n(.*?)```', text, re.S)
        if m:
            rules += [tuple(p.strip() for p in line.split(' :: '))
                      for line in m.group(1).splitlines() if line.strip()]
        elif path.parent == RULES_DIR:
            sys.exit(f'No ```style-gate block in {path}')
    return rules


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


# A sentence longer than this is a build warning, not an error: split it,
# or turn its list into bullets (writing-rules.md, Voice and tense).
MAX_WORDS = 25


def long_sentences(lines, first_body_line):
    """(line number, word count, start of sentence) for each sentence in the
    guide's prose that is longer than MAX_WORDS."""
    found, in_fence = [], False
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith('```'):
            in_fence = not in_fence
            continue
        if (n < first_body_line or in_fence or not s
                or s.startswith(('#', '|', '![', '<!--', '[Screenshot:'))):
            continue
        s = re.sub(r'^>\s*', '', s)                            # callout marker
        s = re.sub(r'^([-*]|\d+\.)\s+', '', s)                 # list marker
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)        # link: keep its text
        s = re.sub(r'\*\*?|`', '', s)
        for sentence in re.split(r'(?<=[.!?])\s+', s):
            words = sentence.split()
            if len(words) > MAX_WORDS:
                found.append((n, len(words), ' '.join(words[:8])))
    return found


MAX_YOU = 2  # "you" and "your" in one paragraph or step


def many_yous(lines, first_body_line):
    """(line number, count) for each paragraph or step that names the reader
    as "you" or "your" more than MAX_YOU times. Bold UI labels are not counted."""
    found, in_fence = [], False
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith('```'):
            in_fence = not in_fence
            continue
        if n < first_body_line or in_fence or s.startswith(('#', '|', '![', '<!--')):
            continue
        s = re.sub(r'\*\*[^*]*\*\*|\[[^\]]*\]\([^)]*\)', '', s)   # labels and link text are the screen's words
        count = len(re.findall(r"\byou(?:r|rs|rself|'re|'ll|'ve)?\b", s, re.I))
        if count > MAX_YOU:
            found.append((n, count))
    return found


def overview_sentences(lines, first_body_line):
    """How many sentences of prose the guide's overview has: the text before the
    first ## heading, leaving out callouts, lists, tables, figures and comments.
    The format rules allow one or two."""
    count, in_fence = 0, False
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if n < first_body_line:
            continue
        if s.startswith('## '):
            break
        if s.startswith('```'):
            in_fence = not in_fence
            continue
        if (in_fence or not s or s.startswith(('>', '|', '![', '<!--', '[Screenshot:', '#'))
                or re.match(r'([-*]|\d+\.)\s', s)):
            continue
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
        count += len([x for x in re.split(r'(?<=[.!?])\s+', s) if x.strip()])
    return count


def long_task_openings(lines, first_body_line, limit=3):
    """(line number, heading, sentence count) for each task whose opening, the prose
    between its ## or ### heading and its first step, callout, list or table, has
    more than `limit` sentences: when to do it, then the result."""
    found = []
    heads = [n for n, l in enumerate(lines, 1)
             if n >= first_body_line and re.match(r'#{2,3} ', l)]
    for i, h in enumerate(heads):
        end = heads[i + 1] if i + 1 < len(heads) else len(lines) + 1
        body = lines[h:end - 1]
        if not any(re.match(r'\s*1\.\s', l) for l in body):
            continue                                   # not a task: no steps
        count = 0
        for l in body:
            s = l.strip()
            if not s:
                continue
            if s.startswith(('>', '|', '![', '#', '<!--')) or re.match(r'([-*]|\d+\.)\s', s):
                break
            s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
            count += len([x for x in re.split(r'(?<=[.!?])\s+', s) if x.strip()])
        if count > limit:
            found.append((h, lines[h - 1].lstrip('#').strip(), count))
    return found


# ---------------------------------------------------------------- markdown
def inline(text):
    """Inline Markdown on one escaped run of text."""
    codes = []

    def keep_code(m):
        codes.append('<code>' + html.escape(m.group(1)) + '</code>')
        return f'\x00{len(codes) - 1}\x00'

    def keep_math(m):
        features.add('math')
        codes.append(r'<span class="math">\(' + html.escape(m.group(1)) + r'\)</span>')
        return f'\x00{len(codes) - 1}\x00'

    def inline_image(m):
        features.add('inline-image')
        alt, src = m.groups()
        if HERE and not (HERE / src).exists():
            warnings.append(f'missing image: {src}')
        alt = alt.replace('"', '&quot;')        # the text is already escaped, quotes aside
        return f'<img class="inline" src="{html.escape(src)}" alt="{alt}">'

    def footnote_ref(m):
        key = m.group(1)
        first = key not in footnote_order
        if first:
            footnote_order.append(key)
        n = footnote_order.index(key) + 1
        anchor = f' id="fnref-{key}"' if first else ''
        return f'<sup class="fn"><a href="#fn-{key}"{anchor}>{n}</a></sup>'

    text = re.sub(r'`([^`]+)`', keep_code, text)
    text = re.sub(r'\$\$(.+?)\$\$', keep_math, text)
    text = html.escape(text, quote=False)
    text = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', inline_image, text)
    text = re.sub(r'\[\^([\w-]+)\](?!\()', footnote_ref, text)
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
# A code block's Copy button: copies the code, then says Copied for a moment.
COPY_JS = r"""
document.addEventListener('click', function (e) {
  var b = e.target.closest('.codeblock .copy');
  if (!b) return;
  var text = b.closest('.codeblock').querySelector('code').innerText;
  function done() { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1500); }
  // The older way, for a browser that refuses the clipboard API.
  function fallback() {
    var t = document.createElement('textarea');
    t.value = text; document.body.appendChild(t); t.select();
    var ok = document.execCommand('copy'); t.remove();
    if (ok) done();
  }
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(text).then(done, fallback);
  } else {
    fallback();
  }
});
"""
# The name shown in a code block's bar, for the languages a guide is likely to use.
CODE_NAMES = {'json': 'JSON', 'bash': 'Bash', 'sh': 'Shell', 'shell': 'Shell',
              'powershell': 'PowerShell', 'csv': 'CSV', 'http': 'HTTP', 'xml': 'XML',
              'yaml': 'YAML', 'yml': 'YAML', 'js': 'JavaScript', 'javascript': 'JavaScript',
              'python': 'Python', 'py': 'Python', 'sql': 'SQL', 'text': 'Text'}

# Loaded only by a page that uses the feature, so every other page stays as it was.
# Versions are pinned; change them here for every product at once.
FEATURE_HEAD = {
    'math': (
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">\n'
        '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>\n'
        '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" '
        'onload="renderMathInElement(document.querySelector(\'main\'),{delimiters:['
        '{left:\'\\\\[\',right:\'\\\\]\',display:true},{left:\'\\\\(\',right:\'\\\\)\',display:false}]})"></script>\n'
        '<style>.math{overflow-x:auto}div.math{margin:0 0 14px}</style>\n'),
    'mermaid': '',      # built by mermaid_head(), in the product's colour
    'footnotes': (
        '<style>sup.fn a{text-decoration:none;padding:0 1px}'
        '.footnotes{margin:40px 0 0;padding-top:12px;border-top:1px solid var(--line);'
        'font-size:14px;color:var(--muted)}.footnotes ol{counter-reset:none}'
        '.footnotes ol>li{counter-increment:none;padding:0;margin:0 0 6px;list-style:decimal inside}'
        '.footnotes ol>li::before,.footnotes ol>li::after{display:none}</style>\n'),
    'code': (
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap">\n'
        '<style>.codeblock{margin:8px 0 16px;border-radius:10px;overflow:hidden;background:#0f172a;'
        'border:1px solid #1e293b}'
        '.codebar{display:flex;justify-content:space-between;align-items:center;padding:6px 10px 6px 14px;'
        'background:#1e293b;color:#94a3b8;font:600 11px/1.6 system-ui,sans-serif;letter-spacing:.06em;'
        'text-transform:uppercase}'
        '.codebar .copy{font:500 12px/1.5 system-ui,sans-serif;color:#cbd5e1;background:none;'
        'border:1px solid #334155;border-radius:6px;padding:2px 10px;cursor:pointer;letter-spacing:0;'
        'text-transform:none}'
        '.codebar .copy:hover{background:#334155}'
        '.codeblock pre{margin:0;background:none;border-radius:0;padding:14px 16px;overflow-x:auto}'
        ".codeblock code{font:13px/1.65 'JetBrains Mono',ui-monospace,Consolas,monospace;color:#e2e8f0;"
        'background:none;padding:0}</style>\n'
        '<script>' + COPY_JS + '</script>\n'),
    'highlight': (
        '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css">\n'
        '<script defer src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js" '
        'onload="hljs.highlightAll()"></script>\n'
        '<style>.codeblock .hljs{background:none;padding:0;color:#e2e8f0}</style>\n'),
    'tasks': (
        '<style>li.task{list-style:none;margin-left:-22px}'
        'li.task input{margin:0 8px 0 0;vertical-align:-1px;accent-color:var(--brand)}</style>\n'),
    'inline-image': (
        '<style>img.inline{height:1.3em;width:auto;vertical-align:-.3em;margin:0 2px}</style>\n'),
}


MERMAID_URL = 'https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.esm.min.mjs'

# Draws each diagram as written. A left-to-right flow wider than the column is
# drawn again top to bottom, so it fits without scrolling or tiny text; it is
# redrawn when the window's width changes (a phone turned, a window resized).
MERMAID_DRAW = r"""
const pres = [...document.querySelectorAll('pre.mermaid')];
pres.forEach(p => { p.dataset.src = p.textContent; });
const SIDEWAYS = /^(\s*(?:flowchart|graph)\s+)(LR|RL)\b/;
let n = 0;
async function draw() {
  for (const p of pres) {
    let src = p.dataset.src;
    p.innerHTML = (await mermaid.render('mmd' + (++n), src)).svg;
    const svg = p.querySelector('svg');
    if (SIDEWAYS.test(src) && svg.getBoundingClientRect().width > p.clientWidth) {
      src = src.replace(SIDEWAYS, '$1TD');
      p.innerHTML = (await mermaid.render('mmd' + (++n), src)).svg;
    }
    // Still a little too wide (a phone): shrink to fit, but never below 70%,
    // so the text stays readable; anything wider scrolls in its own box.
    const drawn = p.querySelector('svg');
    const fit = p.clientWidth / drawn.getBoundingClientRect().width;
    if (fit < 1 && fit >= 0.7) {
      drawn.style.maxWidth = '100%';
      drawn.style.height = 'auto';
    }
  }
}
draw();
let width = innerWidth;
addEventListener('resize', () => {
  if (Math.abs(innerWidth - width) > 40) { width = innerWidth; draw(); }
});
"""


def mermaid_head():
    """Diagrams in the product's colour: soft tinted boxes with rounded
    corners, a thin border, curved arrows, the guides' own font."""
    ink, soft, line = '#1d2330', '#f6f7f9', '#e6e8ec'
    config = {
        'startOnLoad': False,             # MERMAID_DRAW draws them, to fit the column
        'theme': 'base',
        'themeVariables': {
            'fontFamily': "'Plus Jakarta Sans', system-ui, -apple-system, 'Segoe UI', sans-serif",
            'fontSize': '14px',
            'primaryColor': tint(BRAND, 0.90),
            'primaryBorderColor': tint(BRAND, 0.45),
            'primaryTextColor': ink,
            'secondaryColor': tint(BRAND, 0.83),
            'secondaryBorderColor': tint(BRAND, 0.55),
            'tertiaryColor': soft,
            'tertiaryBorderColor': line,
            'lineColor': tint(BRAND, 0.25),
            'textColor': ink,
            'edgeLabelBackground': '#ffffff',
            'clusterBkg': soft,
            'clusterBorder': line,
            'noteBkgColor': tint(BRAND, 0.93),
            'noteBorderColor': tint(BRAND, 0.55),
            'noteTextColor': ink,
            'actorBkg': tint(BRAND, 0.93),
            'actorBorder': tint(BRAND, 0.55),
            'actorTextColor': ink,
            'signalColor': tint(BRAND, 0.35),
            'signalTextColor': ink,
        },
        # Full size, never shrunk to the column: a left-to-right flow too wide
        # for it is redrawn top to bottom (MERMAID_DRAW); anything still too
        # wide scrolls.
        'flowchart': {'curve': 'basis', 'padding': 18, 'nodeSpacing': 44,
                      'rankSpacing': 52, 'htmlLabels': True, 'useMaxWidth': False},
        'sequence': {'useMaxWidth': False},
        'state': {'useMaxWidth': False},
        'themeCSS': (
            '.node rect,.node polygon,.node circle,.node path{stroke-width:1.5px;'
            'filter:drop-shadow(0 1px 2px rgba(16,24,40,.08))}'
            '.node rect{rx:10px;ry:10px}'
            '.nodeLabel{font-weight:500}'
            '.edgePath .path,.flowchart-link{stroke-width:1.6px}'
            '.edgeLabel{font-size:13px;color:#5d6472}'
            '.cluster rect{rx:12px;ry:12px}'),
    }
    return ('<script type="module">import mermaid from "' + MERMAID_URL + '";'
            'mermaid.initialize(' + json.dumps(config) + ');' + MERMAID_DRAW + '</script>\n'
            '<style>pre.mermaid{background:none;padding:4px 0;margin:16px 0 22px;text-align:center;overflow-x:auto}'
            # A grid column grows to its widest content unless told not to;
            # without this, one wide diagram pushes the whole page sideways.
            'main{min-width:0}'
            '</style>\n')


def feature_head():
    return ''.join(mermaid_head() if f == 'mermaid' else FEATURE_HEAD[f]
                   for f in sorted(features))


def footnote_section():
    """The page's footnotes, numbered in the order the text refers to them."""
    for key in footnotes:
        if key not in footnote_order:
            warnings.append(f'footnote [^{key}] is never referred to')
    if not footnote_order:
        return ''
    features.add('footnotes')
    items = []
    for key in footnote_order:
        if key not in footnotes:
            warnings.append(f'footnote [^{key}] has no text ([^{key}]: …)')
        items.append(f'<li id="fn-{key}">{inline(footnotes.get(key, ""))} '
                     f'<a href="#fnref-{key}" aria-label="Back to the text">↩</a></li>')
    return '<section class="footnotes" aria-label="Notes"><ol>' + ''.join(items) + '</ol></section>'


FOOTNOTE_RE = re.compile(r'^\[\^([\w-]+)\]:\s*(.*)$')
TASK_RE = re.compile(r'^\[( |x|X)\]\s+(.*)$')
# A troubleshooting entry: a bold problem line, then "- **Cause:** …" and
# "- **Solution:** …". It is shown as a card, the two as labelled rows.
PAIR_RE = re.compile(r'^\*\*(Cause|Solution):\*\*\s*(.*)$')
PROBLEM_RE = re.compile(r'^\*\*([^*]+)\*\*$')
# Task parts shown as small labels rather than headings.
LABEL_HEADINGS = {'troubleshooting'}
warnings = []
used_ids = set()
# What the page being built uses, so its <head> loads only what it needs.
features = set()
footnotes = {}          # id -> text, from the guide's [^id]: lines
footnote_order = []     # ids, in the order the text first refers to them


def action_first(text):
    """A step's first sentence is its action: wrap it so the page can bold the
    action alone, and leave the explanation after it in regular weight."""
    depth = 0
    for i, ch in enumerate(text):
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth -= 1
        elif (ch == '.' and depth == 0 and text[i + 1:i + 2] == ' '
              and re.match(r'[A-Z(<]', text[i + 2:i + 3] or '')):
            return f'<span class="act">{text[:i + 1]}</span>{text[i + 1:]}'
    return f'<span class="act">{text}</span>'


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
            lang = s[3:].strip().lower()
            if lang == 'mermaid':
                features.add('mermaid')
                out.append(f'<pre class="mermaid">{html.escape(body)}</pre>')
            else:
                # A code block looks like an editor: a dark panel, a bar with the
                # language and a Copy button, colours when the language is named.
                features.add('code')
                if lang:
                    features.add('highlight')
                name = CODE_NAMES.get(lang, lang.upper() if len(lang) <= 4 else lang.capitalize()) or 'Text'
                cls = f'language-{html.escape(lang)}' if lang else 'nohighlight'
                out.append(f'<div class="codeblock"><div class="codebar"><span>{html.escape(name)}</span>'
                           f'<button type="button" class="copy">Copy</button></div>'
                           f'<pre><code class="{cls}">{html.escape(body)}</code></pre></div>')
            i = j + 1
            continue

        if s.startswith('$$'):
            # A maths block: $$ on its own lines around it, or $$ … $$ on one line.
            if s == '$$':
                j = i + 1
                while j < len(lines) and lines[j].strip() != '$$':
                    j += 1
                body, i = '\n'.join(l.strip() for l in lines[i + 1:j]), j + 1
            else:
                body, i = s.strip('$').strip(), i + 1
            features.add('math')
            out.append(r'<div class="math">\[' + html.escape(body) + r'\]</div>')
            continue

        m = FOOTNOTE_RE.match(s)
        if m:
            footnotes[m.group(1)] = m.group(2)
            i += 1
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
            label = ' class="label"' if level >= 3 and text.strip().lower() in LABEL_HEADINGS else ''
            out.append(f'<h{level}{label} id="{slug}">{inline(text)}</h{level}>')
            i += 1
            continue
        if s.startswith('#'):
            # Any other line starting with # would never be read as a heading
            # or a paragraph, and the build would never finish.
            sys.exit(f'Unsupported heading "{s}": a guide uses ## to #### only '
                     '(the title is the page\'s only h1).')

        m = IMG_RE.match(s)
        if m and m.group(2).endswith('.svg') and (HERE / m.group(2)).exists():
            # A concept figure: its SVG goes into the page itself, so its text
            # uses the guide's font and its colours the product's theme.
            alt, src = m.groups()
            svg = (HERE / src).read_text(encoding='utf-8')
            svg = re.sub(r'<\?xml[^>]*\?>\s*', '', svg).strip()
            caption = f'<figcaption>{inline(alt)}</figcaption>' if alt.strip() else ''
            out.append(f'<figure class="concept">{svg}{caption}</figure>')
            i += 1
            continue
        if m:
            # Shots on back-to-back lines are one sequence: side by side, each
            # in its own frame, with an arrow between them.
            shots = [m.groups()]
            while i + 1 < len(lines) and IMG_RE.match(lines[i + 1].strip()):
                i += 1
                shots.append(IMG_RE.match(lines[i].strip()).groups())
            imgs = []
            for alt, src in shots:
                size = ''
                if not (HERE / src).exists():
                    warnings.append(f'missing screenshot: {src}')
                else:
                    # Shots are captured at 2x; show them at their on-screen
                    # size, never stretched to fill the column.
                    try:
                        from PIL import Image
                        w, h = Image.open(HERE / src).size
                        size = f' width="{w // 2}" height="{h // 2}"'
                    except ImportError:
                        pass
                # No caption: the step above already says what the shot shows. The
                # alt text stays, for screen readers.
                imgs.append(f'<img src="{html.escape(src)}"{size} alt="{html.escape(alt)}">')
            if len(imgs) == 1:
                out.append(f'<figure>{imgs[0]}</figure>')
            else:
                arrow = f'<span class="then" aria-hidden="true">{icon("chevron-right")}</span>'
                out.append(f'<figure class="sequence">{arrow.join(imgs)}</figure>')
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
            inner = blocks(quote)
            out.append(f'<aside class="callout {kind.lower()}" role="note" aria-label="{kind}">'
                       f'{CALLOUT_ICONS[kind]}<div>{inner}</div></aside>')
            i = j
            continue

        if s.startswith('|'):
            j = i
            rows = []
            while j < len(lines) and lines[j].strip().startswith('|'):
                rows.append([c.strip() for c in lines[j].strip().strip('|').split('|')])
                j += 1
            head, body = rows[0], [r for r in rows[1:] if not re.match(r'^:?-+:?$', r[0])]
            # The wrapper draws the rounded border and scrolls a wide table on a phone.
            out.append('<div class="table"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head)
                       + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>'
                                 for r in body)
                       + '</tbody></table></div>')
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
                task = TASK_RE.match(first) if not ordered else None
                if task:
                    features.add('tasks')
                    checked = ' checked' if task.group(1) != ' ' else ''
                    body = (f'<p><input type="checkbox" disabled{checked}> {inline(task.group(2))}</p>'
                            + blocks(rest))
                    items.append(f'<li class="task">{body}</li>')
                    continue
                text = action_first(inline(first)) if ordered else inline(first)
                body = f'<p>{text}</p>' + blocks(rest)
                items.append(f'<li>{body}</li>')
            # A troubleshooting entry's Cause and Solution: two labelled rows.
            pairs = [PAIR_RE.match(f) for f, r in firsts]
            if not ordered and all(pairs):
                rows = ''
                for p, (f, rest) in zip(pairs, firsts):
                    text = f'<p>{inline(p.group(2))}</p>' if p.group(2) else ''
                    rows += f'<dt>{p.group(1)}</dt><dd>{text}{blocks(rest)}</dd>'
                out.append(f'<dl class="pair">{rows}</dl>')
                continue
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
            if (not t or t.startswith(('#', '>', '```', '|', '$$')) or LIST_RE.match(lines[j])
                    or IMG_RE.match(t) or PLACEHOLDER_RE.match(t) or FOOTNOTE_RE.match(t)):
                break
            para.append(t)
            j += 1
        text = ' '.join(para)
        cls = ' class="result"' if re.fullmatch(r'\*[^*].*\*', text) else ''
        k = j
        while k < len(lines) and not lines[k].strip():
            k += 1
        nxt = LIST_RE.match(lines[k]) if k < len(lines) else None
        if PROBLEM_RE.match(text) and nxt and PAIR_RE.match(nxt.group(3)):
            # A troubleshooting entry's problem: the row the reader clicks.
            out.append(f'<p class="problem">{inline(text)}</p>')
            i = j
            continue
        out.append(f'<p{cls}>{inline(text)}</p>')
        i = j
    # A problem and the Cause and Solution after it make one row that opens.
    rows = []
    for part in out:
        if part.startswith('<dl class="pair">') and rows and rows[-1].startswith('<p class="problem">'):
            problem = rows[-1][len('<p class="problem">'):-len('</p>')]
            rows[-1] = f'<details class="trouble"><summary>{problem}</summary>{part}</details>'
        else:
            rows.append(part)
    # The Troubleshooting heading and the rows after it make one panel; the
    # heading's id moves to the panel, so links to it still land there.
    merged, k = [], 0
    while k < len(rows):
        m = re.match(r'<h([34]) class="label" id="([^"]+)">(Troubleshooting)</h\1>$', rows[k], re.I)
        if m and k + 1 < len(rows) and rows[k + 1].startswith('<details class="trouble">'):
            k += 1
            items = []
            while k < len(rows) and rows[k].startswith('<details class="trouble">'):
                items.append(rows[k])
                k += 1
            merged.append(f'<div class="tpanel" id="{m.group(2)}"><h{m.group(1)} class="tbar">{m.group(3)}</h{m.group(1)}>'
                          + ''.join(items) + '</div>')
            continue
        merged.append(rows[k])
        k += 1
    return ''.join(merged)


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


# The shared look of every product's guides. A product may change only its
# brand colours, through `theme:` in its product.yml (see apply_theme).
CSS_BASE = '\n' + (Path(__file__).resolve().parent / 'user-guide.css').read_text(encoding='utf-8')
CSS = CSS_BASE

SEARCH_JS = """
// The top bar's search: Ctrl K or / to start, arrows and Enter to choose.
(function(){
  var box = document.querySelector('.topbar .search'); if(!box) return;
  var q = box.querySelector('input'), list = box.querySelector('.results'), hits = [], at = 0;
  function esc(t){ return t.replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function find(text){
    var words = text.toLowerCase().split(/\\s+/).filter(Boolean), out = [];
    if(!words.length) return out;
    GUIDES.forEach(function(g){
      var all = function(t){ t = t.toLowerCase(); return words.every(function(w){ return t.indexOf(w) >= 0; }); };
      // keywords: the words a reader may type that the guide's own words do not use
      if(all(g.t + ' ' + g.s + ' ' + (g.k || ''))) out.push({t: g.t, sub: g.s, u: g.u, rank: all(g.t) ? 0 : 2});
      g.h.forEach(function(h){ if(all(h[0])) out.push({t: h[0], sub: g.t, u: g.u + '#' + h[1], rank: 1}); });
    });
    return out.sort(function(a, b){ return a.rank - b.rank; }).slice(0, 8);
  }
  function show(){
    hits = find(q.value); at = 0;
    list.innerHTML = hits.length ? hits.map(function(h, i){
      return '<a href="' + h.u + '"' + (i ? '' : ' class="at"') + '><b>' + esc(h.t) + '</b><span>' + esc(h.sub) + '</span></a>';
    }).join('') : (q.value.trim() ? '<p>No matches</p>' : '');
    list.hidden = !list.innerHTML;
  }
  function move(d){
    var a = list.querySelectorAll('a'); if(!a.length) return;
    a[at].classList.remove('at'); at = (at + d + a.length) % a.length; a[at].classList.add('at');
    a[at].scrollIntoView({block: 'nearest'});
  }
  q.addEventListener('input', show);
  q.addEventListener('focus', show);
  q.addEventListener('keydown', function(e){
    if(e.key === 'ArrowDown'){ e.preventDefault(); move(1); }
    else if(e.key === 'ArrowUp'){ e.preventDefault(); move(-1); }
    else if(e.key === 'Enter' && hits[at]){ e.preventDefault(); location.href = hits[at].u; }
    else if(e.key === 'Escape'){ list.hidden = true; q.blur(); }
  });
  document.addEventListener('keydown', function(e){
    var typing = /input|textarea/i.test((document.activeElement || {}).tagName || '');
    if(((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') || (e.key === '/' && !typing)){
      e.preventDefault(); q.focus(); q.select();
    }
  });
  document.addEventListener('click', function(e){ if(!box.contains(e.target)) list.hidden = true; });
})();
"""


TOC_JS = """
// The arrow beside a guide in the side menu opens or closes its sub-pages.
document.addEventListener('click', function(e){
  var b = e.target.closest('.nav-toggle');
  if (!b) return;
  var row = b.closest('.nav-parent'), kids = row.nextElementSibling;
  var open = kids.hidden;
  kids.hidden = !open;
  row.classList.toggle('open', open);
  b.setAttribute('aria-expanded', String(open));
});

// A printed or saved page shows every troubleshooting answer, open or not.
addEventListener('beforeprint', function(){
  document.querySelectorAll('details.trouble').forEach(function(d){d.open=true;});
});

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
  var key='guide-feedback:'+location.pathname;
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
                v = v.strip()
                # A value holding ": " is quoted so GitHub can read the front
                # matter; the quotes are not part of the value.
                if len(v) > 1 and v[0] == v[-1] and v[0] in '"\'':
                    v = v[1:-1]
                meta[k.strip()] = v
        body_start = end + 1
    for key in ('title', 'portal', 'section', 'summary'):
        if not meta.get(key):
            sys.exit(f'{path.name}: front matter is missing "{key}"')
    lst = list_of(meta)
    if LISTS and not lst:
        sys.exit(f'{path.name}: portal "{meta["portal"]}" is not one of user_guide_lists: '
                 + ', '.join(l['portal'] for l in LISTS))
    sections = lst['sections'] if lst else SECTIONS
    if meta['section'] not in sections:
        sys.exit(f'{path.name}: section "{meta["section"]}" is not one of: '
                 + ', '.join(sections))
    meta['slug'] = path.stem
    return meta, body_start, lines


def list_of(g):
    """The left list a guide is in (user_guide_lists:, by its portal), or None."""
    return next((l for l in LISTS if l['portal'] == g.get('portal')), None)


def same_list(guides, g):
    """The guides in g's left list: all of them when there is one list."""
    lst = list_of(g)
    return [k for k in guides if list_of(k) is lst]


def href(g, page):
    """A link from the guide `page` to the guide g. In the public build each list
    is in its own folder, so a link to another list goes up and into its folder."""
    if LIST_DIRS and list_of(g) is not list_of(page):
        return f'../{list_of(g)["id"]}/{g["slug"]}.html'
    return f'{g["slug"]}.html'


def nav_tags(g):
    """A beta guide (beta: yes) is labelled Beta. With user_guide_list: mark, a
    guide not yet followed in the live app is labelled Not checked."""
    beta = '<span class="beta">Beta</span>' if g.get('beta') else ''
    return beta + ('<span class="unchecked">Not checked</span>' if MARK_UNCHECKED and not g.get('checked') else '')


def listed(guides):
    """The guides the left list and the search show."""
    if not CHECKED_ONLY:
        return guides
    # A beta guide is listed before it is checked: the product marks it Beta too.
    shown = lambda g: g.get('checked') or g.get('beta')
    return [g for g in guides if shown(g) or any(
        k.get('parent') == g['slug'] and shown(k) for k in guides)]


def search_index(guides):
    """Each listed guide's title, summary and ## / ### headings with their ids,
    worked out the same way build() makes them."""
    out = []
    for g in listed(guides):
        heads, used, fence = [], set(), False
        for line in (SRC / f"{g['slug']}.md").read_text(encoding='utf-8').split('\n'):
            if line.lstrip().startswith('```'):
                fence = not fence
            m = None if fence else re.match(r'^(#{2,4})\s+(.*)$', line.strip())
            if not m:
                continue
            text = re.sub(r'\*|`', '', m.group(2))
            slug = base = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
            n = 2
            while slug in used:
                slug, n = f'{base}-{n}', n + 1
            used.add(slug)
            if len(m.group(1)) <= 3 and text.lower() not in LABEL_HEADINGS:
                heads.append([text, slug])
        out.append({'t': g['title'], 'u': g['slug'] + '.html', 's': g['summary'], 'h': heads,
                    'k': g.get('keywords', '')})
    return json.dumps(out, ensure_ascii=False).replace('</', '<\\/')


def tabs_html(product, current='user-guide'):
    """The docs hub's tabs row (toolkit/hub/hub.html), with User Guide open:
    All products, Home, then each kind of document the hub lists. Read from
    the product's index.html, so the row matches the hub's."""
    hub_dir = Path(__file__).resolve().parents[1] / 'hub'
    index = HERE.parent / 'index.html'
    if not index.exists() or not (hub_dir / 'build_main_hub.py').exists():
        return ''
    sys.path.insert(0, str(hub_dir))
    import build_hub
    import build_main_hub
    counts, _ = build_main_hub.documents(index)
    main = build_hub.main_hub_url(product)
    if not re.match(r'[a-z]+:|/', main):
        main = '../' + main                     # a path from user-guide/, one folder deeper
    back = icon('chevron-left')
    items = [f'<a class="all" href="{html.escape(main)}">{back}All products</a><span class="sep" aria-hidden="true"></span>',
             '<a href="../index.html">Home</a>']
    for name, _, kind in counts:
        if kind == current:
            items.append(f'<a class="on" href="#" aria-current="page">{html.escape(name)}</a>')
        else:
            items.append(f'<a href="../index.html#tab={html.escape(kind)}">{html.escape(name)}</a>')
    return f'<nav class="tabs" aria-label="Kinds of document"><div>{"".join(items)}</div></nav>'


def support_button(contact):
    """Contact Support: an email address opens a new email to it; a web address opens it."""
    if not contact:
        return ''
    href = contact if re.match(r'[a-z]+:', contact) else f'mailto:{contact}'
    return f'<a class="btn support" href="{html.escape(href)}">Contact Support</a>'


def topbar_html(source=''):
    """Logo and name, search, and the Ask, Log In and Contact Support buttons a product sets."""
    h = HEADER
    name = f'<span>{html.escape(h["name"])}</span>' if h['name'] else ''
    # The logo opens the product's website (home:), else the docs hub.
    href, label = (h['home'], 'Website') if h.get('home') else ('../index.html', 'Docs home')
    brand = f'<a class="brand" href="{html.escape(href)}" aria-label="{label}">{h.get("logo", "")}{name}</a>'
    search = (f'<div class="search" role="search">{icon("search")}<input type="search" placeholder="Search…" '
              'aria-label="Search the user guides" autocomplete="off"><kbd>Ctrl</kbd><kbd>K</kbd>'
              '<div class="results" hidden></div></div>')
    ask = (f'<a class="btn ask" href="{html.escape(h["ask"])}">{icon("sparkle")}Ask</a>'
           if h.get('ask') and h['ask'] != 'otus' else '')
    if h.get('ask') == 'otus':                  # Ask opens the Otus panel, beside the search
        import otus_panel
        search = f'<div class="find">{search}{otus_panel.ask_button(source)}</div>'
    login = f'<a class="btn login" href="{html.escape(h["login"])}">Log In</a>' if h.get('login') else ''
    support = support_button(h.get('support'))
    # Three columns, as the page below: the logo over the left list, the
    # search where the content starts, the buttons over the right rail.
    return f'<header class="topbar">{brand}{search}<div class="acts">{ask}{login}{support}</div></header>'


def list_switch(guides, current):
    """Above the left list, when there is more than one: a link to each list's
    first guide, with the current page's list marked."""
    if len(LISTS) < 2 or not LIST_SWITCH:
        return ''
    page = next(g for g in guides if g['slug'] == current)
    shown = listed(guides)
    items = []
    for lst in LISTS:
        first = next((g for g in shown if list_of(g) is lst and not g.get('parent')), None)
        if list_of(page) is lst:
            items.append(f'<a class="on" aria-current="true">{html.escape(lst["name"])}</a>')
        elif first:
            items.append(f'<a href="{href(first, page)}">{html.escape(lst["name"])}</a>')
    return f'<div class="nav-lists" aria-label="Guides for">{"".join(items)}</div>'


def nav_html(guides, current):
    """The left list: every guide in the current page's list, under its section,
    in its sections' order. A guide split into sub-pages (theirs say `parent:`)
    shows them indented under it while the reader is on the guide or one of its
    sub-pages. With `user_guide_list: checked`, only checked guides are listed,
    and a parent that has a checked sub-page."""
    switch = list_switch(guides, current)
    guides = listed(same_list(guides, next(g for g in guides if g['slug'] == current)))
    out, section = [switch], None
    for g in guides:
        if g.get('parent'):
            continue
        if g['section'] != section:
            section = g['section']
            out.append(f'<p class="nav-section">{html.escape(section)}</p>')
        kids = sorted((k for k in guides if k.get('parent') == g['slug']),
                      key=lambda k: (int(k.get('order', 999)), k['title']))
        is_open = g['slug'] == current or any(k['slug'] == current for k in kids)
        attr = ' class="on" aria-current="page"' if g['slug'] == current else ''
        link = f'<a href="{g["slug"]}.html"{attr}>{html.escape(g["title"])}{nav_tags(g)}</a>'
        if not kids:
            out.append(link)
            continue
        # The name opens the guide; the arrow opens or closes its sub-pages.
        out.append(f'<div class="nav-parent{" open" if is_open else ""}">{link}'
                   f'<button type="button" class="nav-toggle" aria-expanded="{str(is_open).lower()}" '
                   f'aria-label="Show or hide its pages"></button></div>')
        out.append(f'<div class="nav-kids"{"" if is_open else " hidden"}>')
        for k in kids:
            on = ' class="on" aria-current="page"' if k['slug'] == current else ''
            out.append(f'<a href="{k["slug"]}.html"{on}>{html.escape(k["title"])}{nav_tags(k)}</a>')
        out.append('</div>')
    return ''.join(out)


LOCK_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3" y="7" width="10" height="7" rx="1.5" '
             'fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M5.5 7V5a2.5 2.5 0 0 1 5 0v2" '
             'fill="none" stroke="currentColor" stroke-width="1.4"/></svg>')


def permission_line(meta):
    """The permission a page needs, under its summary (`permission:`)."""
    value = meta.get('permission', '').strip()
    if not value:
        return ''
    if not TOP_ROLE:
        sys.exit('A guide sets permission:, so product.yml needs top_admin_role: (the role with every permission).')
    perm = inline(value) if '**' in value else f'<b>{html.escape(value)}</b>'
    role = html.escape(TOP_ROLE)
    return (f'<p class="needs">{LOCK_ICON}<span>You need <b>{role}</b>, or a role that includes '
            f'permission on {perm}.</span></p>')


def page_summary(text):
    """The line under a page's title: "Learn how to add people…". A summary that
    already starts with "Learn" (a concept page, for example) is left as it is.
    Cards and the hub show the summary without it."""
    if text.startswith('Learn '):
        return text
    return 'Learn how to ' + text[0].lower() + text[1:]


def hatnote(meta):
    """One line under the summary for a reader who may be on the wrong page
    (`hatnote:`), such as "Looking to …? See [Page](page.html)." """
    value = meta.get('hatnote', '').strip()
    return f'<p class="hatnote">{inline(value)}</p>' if value else ''


def parent_crumb(meta, guides):
    """A sub-page's crumb links back to the guide it belongs to."""
    parent = next((g for g in guides if g['slug'] == meta.get('parent')), None)
    if not parent:
        return ''
    return f'<span><a href="{parent["slug"]}.html">{html.escape(parent["title"])}</a></span>'


def check_links(built):
    """Warn about a link to a guide page or a heading that does not exist."""
    pages = {p.stem: p for p in OUT.glob('*/*.html' if LIST_DIRS else '*.html')}
    ids = {}
    for name, page in pages.items():
        ids[name] = set(re.findall(r'\bid="([^"]+)"', page.read_text(encoding='utf-8')))
    problems = []
    for name in built:
        text = pages[name].read_text(encoding='utf-8')
        main = text[text.find('<main'):text.find('</main>')]
        for href in re.findall(r'<a href="([^"]+)"', main):
            if re.match(r'[a-z]+:|files/|ui/', href):
                continue
            target, _, anchor = href.partition('#')
            target = re.sub(r'^\.\./[a-z0-9-]+/', '', target)      # a guide in another list
            target = target[:-5] if target.endswith('.html') else (target or name)
            if target not in pages:
                problems.append(f'{name}.html: link to a missing page: {href}')
            elif anchor and anchor not in ids[target]:
                problems.append(f'{name}.html: link to a missing heading: {href}')
    for p in problems:
        print(f'    warning: {p}')
    return problems


def subpage_cards(meta, guides):
    """On a guide split into sub-pages: a card for each, with its summary."""
    kids = sorted((g for g in guides if g.get('parent') == meta['slug']
                   and (PUBLISHED is None or g['slug'] in PUBLISHED)),
                  key=lambda g: (int(g.get('order', 999)), g['title']))
    if not kids:
        return ''
    cards = ''.join(f'<a class="card" href="{k["slug"]}.html"><b>{html.escape(k["title"])}</b>'
                    f'<span>{inline(k["summary"])}</span></a>' for k in kids)
    return f'<h2 id="pages-in-this-guide">Pages in this guide</h2><div class="cards">{cards}</div>'


def build(path, guides):
    meta, body_start, lines = read_meta(path)

    problems = style_check(path, lines, body_start + 1)
    if problems:
        print(f'\nSTYLE ERRORS in {path.name} ({len(problems)}) - the page was NOT written.\n',
              file=sys.stderr)
        for n, name, word, fix, text in problems:
            print(f'  {n:>4}  {name}: "{word}"  ->  {fix}', file=sys.stderr)
            print(f'        {text}', file=sys.stderr)
        print('\n  Rules: ' + ', '.join(os.path.relpath(p, HERE.parents[2]) for p in GATE_FILES),
              file=sys.stderr)
        print(f'  A deliberate exception takes a trailing  {ALLOW}\n', file=sys.stderr)
        return False

    warnings.clear()
    used_ids.clear()
    features.clear()
    footnotes.clear()
    footnote_order.clear()
    # The gate's exception marker is for the gate only; it never reaches the page.
    content = blocks([re.sub(r'[ \t]*' + re.escape(ALLOW), '', l) for l in lines[body_start:]])
    content += footnote_section()
    content += subpage_cards(meta, guides)
    n_overview = overview_sentences(lines, body_start + 1)
    if n_overview > 2:
        warnings.append(f'overview: {n_overview} sentences (one or two: what the page is for); '
                        'move the rest under a heading or into the task it belongs to')
    for n, head, count in long_task_openings(lines, body_start + 1):
        warnings.append(f'line {n}: "{head}" opens with {count} sentences (up to three: when, '
                        'then the result); move the rest into the steps, a callout or its own heading')
    for n, count, start in long_sentences(lines, body_start + 1):
        warnings.append(f'line {n}: a sentence of {count} words (over {MAX_WORDS}): "{start} …"')
    for n, count in many_yous(lines, body_start + 1):
        warnings.append(f'line {n}: "you" or "your" {count} times (up to {MAX_YOU}); '
                        'name the thing instead ("the account", "the email") or start with the verb')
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
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{ICON}<meta name="description" content="{html.escape(meta['summary'])}">
<!-- Built by toolkit/user-guide/build_guides.py from src/{path.name}. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
<style>{CSS}</style>
<script>
// In a frame (a preview), only the guide's content shows: no top bar, tabs
// or left list. In the docs hub, the User Guide tab opens the page itself.
try{{if(window.self!==window.top)document.documentElement.classList.add('embedded');}}catch(e){{document.documentElement.classList.add('embedded');}}
</script>
{feature_head()}</head>
<body>
{topbar_html('src/' + path.name)}
{TABS}
<div class="layout">
<nav class="side" aria-label="User guides">{nav_html(guides, meta['slug'])}</nav>
<main>
<p class="crumbs"><span>User Guide</span><span>{html.escape(meta['portal'])}</span><span>{html.escape(meta['section'])}</span>{parent_crumb(meta, guides)}</p>
<h1>{inline(meta['title'])}{' <span class="beta">Beta</span>' if meta.get('beta') else ''}</h1>
<p class="summary">{inline(page_summary(meta['summary']))}</p>{hatnote(meta)}{permission_line(meta)}
{content}
<p class="updated">Last updated {updated}</p>
</main>
<aside class="rail"><nav class="toc" aria-label="On this page"><p><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M2 4h1M2 8h1M2 12h1M6 4h8M6 8h8M6 12h8"/></svg>On this page</p><ul>{toc}</ul></nav>
<section class="feedback" aria-label="Feedback"><p>Was this helpful?</p><div class="faces"><button type="button" data-v="yes" aria-label="Yes" title="Yes"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".14"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/><path d="M8.5 14.5c1 1.3 2.2 2 3.5 2s2.5-.7 3.5-2"/></svg></button><button type="button" data-v="meh" aria-label="Somewhat" title="Somewhat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".14"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/><path d="M9 15h6"/></svg></button><button type="button" data-v="no" aria-label="No" title="No"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".14"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/><path d="M8.5 16.5c1-1.3 2.2-2 3.5-2s2.5.7 3.5 2"/></svg></button></div><form class="comment"><textarea aria-label="Anything you'd like to add?" placeholder="Anything you'd like to add?"></textarea><button type="submit" disabled>Submit</button></form><p class="thanks">Thanks for your feedback.</p></section></aside>
</div>
{NOTICE}<script>var GUIDES={SEARCH[list_of(meta) and list_of(meta)['id']]};{SEARCH_JS}{TOC_JS}</script>
{LIGHTBOX}{OTUS}</body>
</html>
"""
    if PUBLISHED is not None:
        page = unlink_unpublished(page, meta, guides)
    out = (OUT / list_of(meta)['id'] if LIST_DIRS else OUT) / (path.stem + '.html')
    out.write_text(page, encoding='utf-8', newline='\n')
    print(f'  wrote {os.path.relpath(out, HERE.parents[2])}')
    for w in warnings:
        print(f'    warning: {w}')
    return True


def unlink_unpublished(page, meta, guides):
    """In the public build, a link to a guide it does not publish keeps its
    words and loses the link. A link to a guide in another list goes to its folder."""
    by_slug = {g['slug']: g for g in guides}

    def plain(m):
        if m.group(1) not in PUBLISHED:
            return m.group(3)
        return m.group(0).replace(f'"{m.group(1)}.html', f'"{href(by_slug[m.group(1)], meta)}', 1)
    return re.sub(r'<a href="([a-z0-9-]+)\.html(#[^"]*)?"[^>]*>(.*?)</a>', plain, page, flags=re.S)


def guide_list():
    """Every guide's front matter, in the left lists' order."""
    def key(g):
        lst = list_of(g)
        return (LISTS.index(lst) if lst else 0, (lst['sections'] if lst else SECTIONS).index(g['section']),
                int(g.get('order', 999)), g['title'])
    return sorted((read_meta(f)[0] for f in sorted(SRC.glob('*.md'))), key=key)


def build_all(only=None):
    """Build every guide, or the one named; True when every page was written.
    In the public build, only the guides it publishes."""
    files = sorted(SRC.glob('*.md'))
    if PUBLISHED is not None:
        files = [f for f in files if f.stem in PUBLISHED]
    if only:
        files = [f for f in files if f.stem == only]
        if not files:
            sys.exit(f'No guide src/{only}.md')
    if not files:
        print('No guides in src/ yet.')
        return True
    # Every page lists every guide in its list, so the list is read from all of them.
    guides = guide_list()
    SEARCH.clear()
    for lst in LISTS or [None]:
        SEARCH[lst and lst['id']] = search_index([g for g in guides if list_of(g) is lst])
    built = [f for f in files if build(f, guides)]
    # A page the style check stopped was not written, so it has no links to check.
    check_links([f.stem for f in built])
    return len(built) == len(files)


def run(guide_dir, args):
    """Build one product's guides: every guide, or the one named in args.
    When the product's product.yml sets public:, its public site is rebuilt too."""
    configure(guide_dir)
    ok = build_all(args[0] if args else None)
    if ok and Product(HERE.parent).block('public'):
        import build_public
        ok = build_public.run(HERE.parent)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    # python toolkit/user-guide/build_guides.py products/<product>/user-guide [slug]
    if len(sys.argv) < 2:
        sys.exit('Usage: build_guides.py <products/<product>/user-guide> [slug]')
    run(sys.argv[1], sys.argv[2:])
