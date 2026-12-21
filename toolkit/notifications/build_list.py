#!/usr/bin/env python3
"""
Build a product's notification lists: one page per module, each a table of
the notifications that module sends.

    python toolkit/notifications/build_list.py products/sentritec

Reads products/<product>/notifications/notifications.json and writes one page
per module beside it (notifications/<module>.html), in the product's theme
colour (theme: brand in product.yml), and the same list as an Excel file
(notifications/<module>.xlsx), and every module in one (notifications/all-modules.xlsx),
which the page's Export to Excel menu downloads. It also writes the hub's entries for
these pages (between the "Notifications" and "Others" comments in index.html),
so the hub's sidebar lists the modules. Never edit the pages or those entries
by hand: change the JSON and rebuild.

notifications.json has two parts:
  modules        each module's code, once: {"Users": "US", …}
  notifications  the entries, below

Each entry:
  id         NT-<module code>-nn (NT-US-01), fixed for good: never renumber or
             reuse one; mark a dropped notification Deprecated, never delete it.
             A new entry without an id gets its module's next number on the
             next build.
  module     the page or area it belongs to (Users, Lockdowns, …); one page each
  event      what triggers it, one short sentence
  recipient  who receives it
  channels   each named as the product names it; the word in the name sets its
             colour: "email", "push", "bell" or "banner" (Sentritec: "Email",
             "App push", "Admin Banner")
  title      title or email subject, letter for letter as the source has it
  message    body text, letter for letter (may be shortened with …)
  mailer     "mailers/<file>.html" when an email template exists
  status     "Built", "Specified" or "Deprecated"
  source     where it is defined (file and line), for whoever maintains it
  by_channel when the channels word it differently: one {channels, title,
             message, mailer} per wording, in place of those four fields,
             with its own recipient when the channels reach different people.
             Each gets its own row under the entry's one id.
"""
import datetime
import html
import io
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import Product  # noqa: E402

# A channel's colour comes from the kind of channel its name says, so each
# product names its channels its own way ("Admin Banner").
CHANNEL_KINDS = ('email', 'push', 'bell', 'banner')


def channel_class(c):
    words = re.findall(r'[a-z]+', c.lower())
    return next((f'ch-{k}' for k in CHANNEL_KINDS if k in words), 'ch-other')


def slug(module):
    """File name of a module's page: 'Admins & Roles' -> 'admins-roles'."""
    return re.sub(r'[^a-z0-9]+', '-', module.lower()).strip('-')


def esc(s):
    return html.escape(s or '', quote=True)


def last_updated(path):
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', str(path)],
                             capture_output=True, text=True, cwd=path.parent).stdout.strip()
        if out:
            return datetime.date.fromisoformat(out)
    except (OSError, ValueError):
        pass
    return datetime.date.fromtimestamp(path.stat().st_mtime)


def brand_colour(product):
    for line in product.block('theme'):
        key, _, value = re.sub(r'\s+#.*$', '', line).partition(':')
        if key.strip() == 'brand' and value.strip():
            return value.strip().strip('"').strip("'")
    sys.exit(f'{product.yml_path}: set the theme colour (theme: brand)')


def tint(hex_colour, white):
    h = hex_colour.lstrip('#')
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{round(c + (255 - c) * white):02x}' for c in rgb)


CSS = """
:root{--ink:#1d2330;--muted:#5d6472;--faint:#8a909b;--line:#e6e8ec;--soft:#f6f7f9;
--brand:BRAND;--brand-soft:BRANDSOFT}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:var(--ink);font:14.5px/1.55 'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif}
.wrap{max-width:1200px;margin:0 auto;padding:36px 32px 72px}
.crumbs{font-size:13px;color:var(--muted);margin:0 0 10px}
.crumbs span+span::before{content:'›';margin:0 8px;color:#a0a6b0}
h1{font-size:30px;line-height:1.2;margin:0 0 8px;letter-spacing:-.01em}
.summary{color:var(--muted);font-size:13px;margin:0}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 16px}
.xl{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 12px;border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--ink);font-size:13px;font-weight:500;text-decoration:none;white-space:nowrap}
.xl:hover{background:var(--brand-soft)}
.xl svg{width:15px;height:15px;color:var(--muted)}
.table-wrap{border:1px solid var(--line);border-radius:12px;overflow:auto}
table{border-collapse:collapse;width:100%;min-width:900px;font-size:13.5px}
thead th{background:var(--soft);text-align:left;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);padding:10px 14px;border-bottom:1px solid var(--line);white-space:nowrap}
tbody td{padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
tbody:last-child tr:last-child td{border-bottom:0}
tbody.one td.split{border-left:0}
.tools{display:flex;gap:8px}
.xmenu{position:relative}
.xmenu summary{list-style:none;cursor:pointer}.xmenu summary::-webkit-details-marker{display:none}
.xmenu .down{width:14px;height:14px;margin-left:2px}
.menu{position:absolute;right:0;top:calc(100% + 6px);z-index:5;min-width:240px;background:#fff;border:1px solid var(--line);border-radius:10px;box-shadow:0 8px 24px rgba(16,24,40,.1);padding:6px}
.menu a{display:block;padding:8px 10px;border-radius:7px;color:var(--ink);text-decoration:none;font-size:13px;font-weight:500}
.menu a:hover{background:var(--brand-soft)}
.menu a span{display:block;color:var(--muted);font-weight:400;font-size:12px;margin-top:1px}
.pick{cursor:pointer;padding-right:30px;appearance:none;-webkit-appearance:none;
background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%235d6472' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") no-repeat right 9px center/14px;font-family:inherit}
td.split{border-left:1px solid var(--line)}
td.id{white-space:nowrap;color:var(--muted);font-variant-numeric:tabular-nums}
td.event b{display:block;font-weight:600}
td.msg .t{font-weight:600}
td.msg .m{color:var(--muted);margin-top:2px}
td.msg .m.clamp{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.ch{display:inline-block;border-radius:999px;padding:2px 9px;font-size:11.5px;font-weight:600;margin:0 4px 4px 0;white-space:nowrap}
.ch-email{background:#e8f0fb;color:#1d4f91}.ch-push{background:#ede9fe;color:#5b21b6}
.ch-bell{background:#fef3c7;color:#92400e}.ch-banner{background:#fde2e0;color:#9f2a15}
.ch-other{background:var(--soft);color:var(--muted)}
td.copy{width:48px;padding:8px 10px;text-align:right}
.cp{width:32px;height:32px;border:0;border-radius:8px;background:none;color:var(--muted);cursor:pointer;display:inline-grid;place-items:center}
.cp:hover{background:var(--brand-soft);color:var(--ink)}
.cp svg{width:15px;height:15px}
.cp .ok{display:none}.cp.done .ok{display:block}.cp.done .copy-i{display:none}.cp.done{color:var(--brand)}
a{color:var(--brand)}
.none{color:var(--faint)}

@media (max-width:700px){.wrap{padding:24px 16px 56px}h1{font-size:25px}}
"""


def chip(c):
    return f'<span class="ch {channel_class(c)}">{esc(c)}</span>'


# Lucide's copy and check icons (toolkit/lucide.py), drawn in the text colour.
COPY_ICON = ('<svg class="copy-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="14" height="14" '
             'x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>'
             '<svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')

# Copy a row's title and message: the button holds the text in data-copy.
COPY_JS = """
document.addEventListener('click',function(e){
  var b=e.target.closest('.cp');if(!b)return;
  var t=b.getAttribute('data-copy');
  function done(){b.classList.add('done');b.title='Copied';setTimeout(function(){b.classList.remove('done');b.title='Copy title and message';},1500);}
  function old(){var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';
    document.body.appendChild(a);a.select();try{document.execCommand('copy');done();}catch(x){}a.remove();}
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,old);else old();
});
"""


# The channel filter: keeps the rows that use the chosen channel. The cells a
# notification's rows share (data-span) move to its first kept row and span
# only the kept rows; a notification with no kept row is hidden.
FILTER_JS = """
(function(){
  var pick=document.querySelector('.pick');if(!pick)return;
  pick.addEventListener('change',function(){
    var ch=pick.value;
    document.querySelectorAll('tbody').forEach(function(tb){
      var rows=[].slice.call(tb.rows),kept=rows.filter(function(r){
        return !ch||r.getAttribute('data-ch').split('|').indexOf(ch)>=0;});
      rows.forEach(function(r){r.hidden=kept.indexOf(r)<0;});
      tb.hidden=!kept.length;
      var shared=tb.querySelectorAll('td[data-span]');
      if(!kept.length||!shared.length)return;
      for(var i=shared.length-1;i>=0;i--)kept[0].insertBefore(shared[i],kept[0].firstChild);
      shared.forEach(function(c){c.rowSpan=kept.length;});
      tb.classList.toggle('one',kept.length==1);
    });
  });
})();
"""


# Lucide's chevron-down, for the Export to Excel menu.
DOWN_ICON = ('<svg class="down" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>')

# The Export to Excel menu closes after a choice and on a click elsewhere.
MENU_JS = """
document.addEventListener('click',function(e){
  var m=document.querySelector('.xmenu');if(!m)return;
  if(!m.contains(e.target)||e.target.closest('.menu a'))m.removeAttribute('open');
});
"""


# Lucide's sheet icon, for Export to Excel.
XL_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><rect width="18" height="18" x="3" y="3" rx="2"/>'
           '<path d="M3 9h18"/><path d="M3 15h18"/><path d="M9 9v12"/></svg>')

EXCEL_COLUMNS = [('ID', 12), ('Event', 34), ('Recipient', 24), ('Channel', 24), ('Title', 34),
                 ('Message', 60), ('Email template', 24)]


def wordings(n):
    """The entry once per wording: as it is, or once per by_channel item."""
    return [{**n, **v} for v in n['by_channel']] if n.get('by_channel') else [n]


def channels_of(n):
    return [c for w in wordings(n) for c in w.get('channels') or []]


def excel_rows(items):
    """The table's rows for Excel, in the page's order."""
    return [[n['id'], n.get('event') or '', n.get('recipient') or '', ', '.join(n.get('channels') or []),
             n.get('title') or '', n.get('message') or '', Path(n['mailer']).stem if n.get('mailer') else '']
            for i in sorted(items, key=lambda i: i.get('status') == 'Deprecated') for n in wordings(i)]


ALL_FILE = 'all-modules.xlsx'


def sheet_title(module):
    return module[:31].replace('/', '-')


def module_sheet(module, items):
    return sheet_title(module), EXCEL_COLUMNS, [[c for c, _ in EXCEL_COLUMNS]] + excel_rows(items)


def all_sheets(order, items):
    """Every module in one workbook: an All modules sheet with a Module
    column to filter on, then one sheet per module."""
    cols = [('Module', 22)] + EXCEL_COLUMNS
    rows = [[c for c, _ in cols]]
    sheets = []
    for module in order:
        mine = [n for n in items if n['module'] == module]
        rows += [[module] + r for r in excel_rows(mine)]
        sheets.append(module_sheet(module, mine))
    return [('All modules', cols, rows)] + sheets


def style_sheet(ws, cols, rows):
    from openpyxl.styles import Alignment, Font, PatternFill
    for r in rows:
        ws.append(r)
    for i, (_, width) in enumerate(cols, start=1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = width
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill('solid', fgColor='F6F7F9')
    for r in ws.iter_rows(min_row=2):
        for cell in r:
            cell.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'A2'


def write_excel(path, sheets, updated):
    """Sheets [(title, columns, rows with the header first)] as an Excel file.
    Written only when its rows change, so a rebuild does not touch an
    unchanged file."""
    from openpyxl import Workbook, load_workbook
    if path.exists():
        try:
            old = [[[c if c is not None else '' for c in r] for r in ws.iter_rows(values_only=True)]
                   for ws in load_workbook(path, read_only=True).worksheets]
            if old == [rows for _, _, rows in sheets]:
                return
        except Exception:
            pass
    wb = Workbook()
    wb.remove(wb.active)
    for title, cols, rows in sheets:
        style_sheet(wb.create_sheet(title), cols, rows)
    when = datetime.datetime.combine(updated, datetime.time())
    wb.properties.created = wb.properties.modified = when
    buf = io.BytesIO()
    wb.save(buf)
    path.write_bytes(buf.getvalue())


def rows_of(item):
    """The item's rows, in a tbody of their own so the channel filter can
    treat them as one. With more than one wording, the id and event cells, and
    the recipient cell when every wording has the same one, span them all
    (data-span: the filter moves them to the first row it keeps)."""
    ws = wordings(item)
    span = f' rowspan="{len(ws)}" data-span' if len(ws) > 1 else ''
    same_to = len({w.get('recipient') for w in ws}) == 1
    out = []
    for k, w in enumerate(ws):
        cells = row(w)
        if span:  # a line down the left of the cells each wording has its own
            first = '<td class="chan">' if same_to else '<td class="to">'
            cells = cells.replace(first, first[:-2] + ' split">', 1)
        if k == 0:
            out.append(cells.replace('<td class="id">', f'<td class="id"{span}>', 1)
                       .replace('<td class="event">', f'<td class="event"{span}>', 1)
                       .replace('<td class="to">', f'<td class="to"{span if same_to else ""}>', 1))
        else:
            cells = re.sub(r'<td class="id">.*?</td><td class="event">.*?</td>', '', cells, count=1)
            if same_to:
                cells = re.sub(r'<td class="to">.*?</td>', '', cells, count=1)
            out.append(cells)
    return f'<tbody{" class=multi" if span else ""}>{"".join(out)}</tbody>'


def row(n):
    title = f'<div class="t">{esc(n.get("title"))}</div>' if n.get('title') else ''
    # With an email template to open, three lines of the message are enough.
    clamp = ' clamp' if n.get('mailer') else ''
    msg = f'<div class="m{clamp}">{esc(n.get("message"))}</div>' if n.get('message') else ''
    mailer = (f'<a href="../{esc(n["mailer"])}" target="_blank" rel="noopener">{esc(Path(n["mailer"]).stem)}</a>'
              if n.get('mailer') else '<span class="none">—</span>')
    chans = n.get('channels') or []
    text = '\n'.join(x for x in (n.get('title'), n.get('message')) if x)
    copy = (f'<button type="button" class="cp" data-copy="{esc(text)}" title="Copy title and message" '
            f'aria-label="Copy the title and message of {esc(n["id"])}">{COPY_ICON}</button>' if text else '')
    return (f'<tr data-ch="{esc("|".join(chans))}"><td class="id">{esc(n["id"])}</td>'
            f'<td class="event"><b>{esc(n["event"])}</b></td>'
            f'<td class="to">{esc(n.get("recipient"))}</td>'
            f'<td class="chan">{"".join(chip(c) for c in chans) or "<span class=none>—</span>"}</td>'
            f'<td class="msg">{title}{msg or ("" if title else "<span class=none>—</span>")}</td>'
            f'<td>{mailer}</td>'
            f'<td class="copy">{copy}</td></tr>')


def page(product_name, module, items, css, updated):
    n = len(items)
    rows = ''.join(rows_of(i) for i in sorted(items, key=lambda i: i.get('status') == 'Deprecated'))
    chans = list(dict.fromkeys(c for i in items for c in channels_of(i)))
    # The channel filter, only where the module uses more than one channel.
    pick = ('<select class="xl pick" aria-label="Filter by channel"><option value="">All channels</option>'
            + ''.join(f'<option>{esc(c)}</option>' for c in chans) + '</select>') if len(chans) > 1 else ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(module)} notifications</title>
<meta name="description" content="The notifications {esc(product_name)} sends from {esc(module)}.">
<!-- Built by toolkit/notifications/build_list.py from notifications.json. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<p class="crumbs"><span>Notifications</span><span>{esc(module)}</span></p>
<h1>{esc(module)}</h1>
<div class="bar"><p class="summary">Last updated {updated.day} {updated:%B %Y}</p>
<div class="tools">{pick}<details class="xmenu"><summary class="xl">{XL_ICON}Export to Excel{DOWN_ICON}</summary>
<div class="menu"><a href="{slug(module)}.xlsx" download>This module<span>{esc(module)}</span></a>
<a href="{ALL_FILE}" download>All modules<span>Every module in one file</span></a></div></details></div></div>
<div class="table-wrap"><table>
<thead><tr><th>ID</th><th>Event</th><th>Recipient</th><th>Channel</th><th>Title and message</th><th>Email template</th><th aria-label="Copy"></th></tr></thead>
{rows}
</table></div>
</div>
<script>{COPY_JS}{FILTER_JS}{MENU_JS}</script>
</body>
</html>
"""


ID_RE = re.compile(r'^NT-([A-Z]{2,4})-(\d+)$')


def save(data_path, data):
    data_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n',
                         encoding='utf-8', newline='\n')


def assign_ids(data_path, data):
    """Give every entry without an id the next free NT-<code>-nn of its
    module, and write the ids back to the JSON so they stay fixed. Stops on a
    module with no code, a duplicate id or an id that does not match its
    module."""
    codes, items = data['modules'], data['notifications']
    if len(set(codes.values())) != len(codes):
        sys.exit(f'{data_path}: two modules share a code')
    seen, top = set(), {}
    for n in items:
        code = codes.get(n['module'])
        if not code:
            sys.exit(f'{data_path}: module {n["module"]!r} has no code under "modules"')
        if 'id' not in n:
            continue
        m = ID_RE.match(n['id'])
        if not m or m.group(1) != code:
            sys.exit(f'{data_path}: id {n["id"]!r} is not NT-{code}-nn ({n["module"]})')
        if n['id'] in seen:
            sys.exit(f'{data_path}: id {n["id"]} is used twice')
        seen.add(n['id'])
        top[code] = max(top.get(code, 0), int(m.group(2)))
    added = 0
    for i, n in enumerate(items):
        if 'id' not in n:
            code = codes[n['module']]
            top[code] = top.get(code, 0) + 1
            items[i] = {'id': f'NT-{code}-{top[code]:02d}', **n}
            added += 1
    if added:
        save(data_path, data)
        print(f'  gave {added} new notification(s) an id in {data_path.name}')


def build(product_dir):
    product = Product(product_dir)
    folder = product.dir / 'notifications'
    data_path = folder / 'notifications.json'
    data = json.loads(data_path.read_text(encoding='utf-8'))
    assign_ids(data_path, data)
    items = data['notifications']
    order = []
    for n in items:
        if n['module'] not in order:
            order.append(n['module'])

    brand = brand_colour(product)
    css = CSS.replace('BRANDSOFT', tint(brand, .93)).replace('BRAND', brand)
    name = re.search(r'^name:\s*(.+)$', product.yml, re.M).group(1).strip()
    updated = last_updated(data_path)

    written = set()
    for module in order:
        mine = [n for n in items if n['module'] == module]
        out = folder / f'{slug(module)}.html'
        out.write_text(page(name, module, mine, css, updated), encoding='utf-8', newline='\n')
        written.add(out.name)
        write_excel(folder / f'{slug(module)}.xlsx', [module_sheet(module, mine)], updated)
        written.add(f'{slug(module)}.xlsx')
    write_excel(folder / ALL_FILE, all_sheets(order, items), updated)
    written.add(ALL_FILE)
    # Remove pages of modules that are no longer in the JSON.
    for old in [*folder.glob('*.html'), *folder.glob('*.xlsx')]:
        if old.name not in written:
            old.unlink()
            print(f'  removed {old.name} (no longer in notifications.json)')
    print(f'  wrote {len(order)} module pages in {folder} ({len(items)} notifications)')
    update_hub(product, order, items)


def update_hub(product, order, items):
    """Write one hub entry per module page, between the Notifications and
    Others comments in index.html, so the sidebar lists the modules."""
    hub = product.dir / 'index.html'
    if not hub.exists():
        return
    raw = hub.read_bytes().decode('utf-8')
    crlf = '\r\n' in raw
    s = raw.replace('\r\n', '\n')
    start = s.find('      // --- Notifications')
    end = s.find('      // --- Others')
    if start < 0 or end < start:
        print('  hub: no "// --- Notifications" / "// --- Others" comments in index.html; sidebar not updated')
        return

    def entry(module):
        mine = [n for n in items if n['module'] == module]
        chans = []
        for n in mine:
            for c in channels_of(n):
                if c not in chans:
                    chans.append(c)
        count = f"{len(mine)} notification{'s' if len(mine) != 1 else ''}"
        desc = count + (' · ' + ', '.join(chans) if chans else '')
        return ("      {\n"
                "        folder: 'notifications',\n"
                "        category: 'Modules',\n"
                f"        file: 'notifications/{slug(module)}.html',\n"
                f"        label: {json.dumps(module, ensure_ascii=False)},\n"
                "        draft: true,\n"
                f"        description: {json.dumps(desc, ensure_ascii=False)},\n"
                "      },\n")

    block = ("      // --- Notifications (folder: one page per module, written by\n"
             "      //     toolkit/notifications/build_list.py — do not edit by hand) ---\n"
             + ''.join(entry(m) for m in order) + '\n')
    s = s[:start] + block + s[end:]
    if crlf:
        s = s.replace('\n', '\r\n')
    hub.write_bytes(s.encode('utf-8'))
    print(f'  hub: {len(order)} module entries under Notifications')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('Usage: build_list.py products/<product>')
    build(sys.argv[1])
