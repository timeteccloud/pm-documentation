#!/usr/bin/env python3
"""
Build a product's notification list: one table of every notification it sends.

    python toolkit/notifications/build_list.py products/sentritec

Reads products/<product>/notifications/notifications.json and writes
notification-list.html beside it, in the product's theme colour (theme: brand
in product.yml). Never edit the HTML by hand: change the JSON and rebuild.

Each entry in notifications.json:
  module     the page or area it belongs to (Users, Lockdowns, …)
  event      what triggers it, one short sentence
  recipient  who receives it
  channels   any of: "Email", "Sentritec Pass push", "Sentritec One bell",
             "Banner in Sentritec One" (names are shown as given)
  title      title or email subject, letter for letter as the source has it
  message    body text, letter for letter (may be shortened with …)
  mailer     "mailers/<file>.html" when an email template exists
  status     "Built", "Specified" or "Deprecated"
  source     where it is defined (file and line), for whoever maintains it
"""
import datetime
import html
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import Product  # noqa: E402

CHANNEL_CLASS = {
    'email': 'ch-email',
    'sentritec pass push': 'ch-push',
    'sentritec one bell': 'ch-bell',
    'banner in sentritec one': 'ch-banner',
}


def module_id(module):
    """Anchor of a module's rows: 'Admins & Roles' -> 'm-admins-roles'."""
    return 'm-' + re.sub(r'[^a-z0-9]+', '-', module.lower()).strip('-')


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
--brand:BRAND;--brand-soft:BRANDSOFT;--brand-line:BRANDLINE}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:var(--ink);font:14.5px/1.55 'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif}
.wrap{max-width:1280px;margin:0 auto;padding:36px 32px 72px}
.crumbs{font-size:13px;color:var(--muted);margin:0 0 10px}
h1{font-size:30px;line-height:1.2;margin:0 0 8px;letter-spacing:-.01em}
.summary{color:var(--faint);font-size:16px;margin:0 0 26px;max-width:760px}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 22px}
.stat{border:1px solid var(--line);border-radius:12px;padding:10px 16px;min-width:120px}
.stat b{display:block;font-size:20px}
.stat span{font-size:12.5px;color:var(--muted)}
.tools{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:0 0 14px}
.search{flex:1;min-width:220px;max-width:360px;position:relative}
.search input{width:100%;padding:9px 12px 9px 34px;border:1px solid var(--line);border-radius:10px;font:inherit;font-size:14px;background:#fff}
.search input:focus{outline:none;border-color:var(--brand);box-shadow:0 0 0 3px var(--brand-soft)}
.search svg{position:absolute;left:11px;top:50%;width:15px;height:15px;transform:translateY(-50%);stroke:var(--faint);fill:none;stroke-width:2}
select{padding:8px 10px;border:1px solid var(--line);border-radius:10px;font:inherit;font-size:13.5px;background:#fff;color:var(--ink)}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chip-btn{border:1px solid var(--line);background:#fff;border-radius:999px;padding:6px 12px;font:inherit;font-size:12.5px;color:var(--muted);cursor:pointer}
.chip-btn[aria-pressed="true"]{background:var(--brand);border-color:var(--brand);color:#fff}
.count{font-size:12.5px;color:var(--muted);margin-left:auto}
.table-wrap{border:1px solid var(--line);border-radius:12px;overflow:auto}
table{border-collapse:collapse;width:100%;min-width:980px;font-size:13.5px}
thead th{position:sticky;top:0;background:var(--soft);text-align:left;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);padding:10px 14px;border-bottom:1px solid var(--line);white-space:nowrap}
tbody td{padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
tbody tr:last-child td{border-bottom:0}
tbody tr:hover td{background:#fbfbfd}
tr.group{scroll-margin-top:48px}
tr.group td{background:var(--brand-soft);color:var(--brand);font-weight:600;font-size:12.5px;letter-spacing:.03em;padding:8px 14px}
td.event b{display:block;font-weight:600}
td.msg .t{font-weight:600}
td.msg .m{color:var(--muted);margin-top:2px}
.ch{display:inline-block;border-radius:999px;padding:2px 9px;font-size:11.5px;font-weight:600;margin:0 4px 4px 0;white-space:nowrap}
.ch-email{background:#e8f0fb;color:#1d4f91}.ch-push{background:#ede9fe;color:#5b21b6}
.ch-bell{background:#fef3c7;color:#92400e}.ch-banner{background:#fde2e0;color:#9f2a15}
.ch-other{background:var(--soft);color:var(--muted)}
.status{font-size:11.5px;font-weight:600;border-radius:999px;padding:2px 9px;white-space:nowrap}
.st-built{background:#dcfce7;color:#166534}.st-specified{background:#e0e7ff;color:#3730a3}.st-deprecated{background:#f1f2f4;color:#6b7280;text-decoration:line-through}
a{color:var(--brand)}
.none{color:var(--faint)}
.empty-row td{text-align:center;color:var(--faint);padding:28px}
.updated{color:var(--muted);font-size:13px;margin:22px 0 0}
@media (max-width:700px){.wrap{padding:24px 16px 56px}h1{font-size:25px}}
"""

JS = """
(function(){
  var rows=[].slice.call(document.querySelectorAll('tbody tr[data-row]'));
  var groups=[].slice.call(document.querySelectorAll('tbody tr.group'));
  var q=document.getElementById('q'), mod=document.getElementById('mod'), st=document.getElementById('st');
  var chips=[].slice.call(document.querySelectorAll('.chip-btn')), count=document.getElementById('count');
  var none=document.getElementById('none');
  function apply(){
    var text=q.value.trim().toLowerCase(), m=mod.value, s=st.value;
    var on=chips.filter(function(c){return c.getAttribute('aria-pressed')==='true';}).map(function(c){return c.dataset.ch;});
    var shown=0, perGroup={};
    rows.forEach(function(r){
      var ok=(!text||r.textContent.toLowerCase().indexOf(text)>=0)&&(!m||r.dataset.module===m)&&(!s||r.dataset.status===s)
        &&(!on.length||on.some(function(c){return r.dataset.channels.indexOf('|'+c+'|')>=0;}));
      r.hidden=!ok; if(ok){shown++;perGroup[r.dataset.module]=1;}
    });
    groups.forEach(function(g){g.hidden=!perGroup[g.dataset.module];});
    none.hidden=shown>0; count.textContent=shown+' of '+rows.length+' notifications';
  }
  q.addEventListener('input',apply); mod.addEventListener('change',apply); st.addEventListener('change',apply);
  chips.forEach(function(c){c.addEventListener('click',function(){c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')==='true'?'false':'true');apply();});});
  apply();
})();
"""


def build(product_dir):
    product = Product(product_dir)
    folder = product.dir / 'notifications'
    data_path = folder / 'notifications.json'
    items = json.loads(data_path.read_text(encoding='utf-8'))
    order = []
    for n in items:
        if n['module'] not in order:
            order.append(n['module'])
    items.sort(key=lambda n: (order.index(n['module']), n.get('status') == 'Deprecated'))

    channels = []
    for n in items:
        for c in n.get('channels') or []:
            if c not in channels:
                channels.append(c)
    statuses = [s for s in ('Built', 'Specified', 'Deprecated') if any(n.get('status') == s for n in items)]

    def chip(c):
        return f'<span class="ch {CHANNEL_CLASS.get(c.lower(), "ch-other")}">{esc(c)}</span>'

    body, current = [], None
    for n in items:
        if n['module'] != current:
            current = n['module']
            body.append(f'<tr class="group" id="{module_id(current)}" data-module="{esc(current)}">'
                        f'<td colspan="6">{esc(current)}</td></tr>')
        title = f'<div class="t">{esc(n.get("title"))}</div>' if n.get('title') else ''
        msg = f'<div class="m">{esc(n.get("message"))}</div>' if n.get('message') else ''
        mailer = (f'<a href="../{esc(n["mailer"])}" target="_blank" rel="noopener">{esc(Path(n["mailer"]).stem)}</a>'
                  if n.get('mailer') else '<span class="none">—</span>')
        status = n.get('status') or 'Built'
        chans = n.get('channels') or []
        body.append(
            f'<tr data-row data-module="{esc(n["module"])}" data-status="{esc(status)}" '
            f'data-channels="|{esc("|".join(chans))}|">'
            f'<td class="event"><b>{esc(n["event"])}</b></td>'
            f'<td>{esc(n.get("recipient"))}</td>'
            f'<td>{"".join(chip(c) for c in chans) or "<span class=none>—</span>"}</td>'
            f'<td class="msg">{title}{msg or ("" if title else "<span class=none>—</span>")}</td>'
            f'<td>{mailer}</td>'
            f'<td><span class="status st-{status.lower()}">{esc(status)}</span></td></tr>')

    by_channel = {c: sum(c in (n.get('channels') or []) for n in items) for c in channels}
    stats = (f'<div class="stat"><b>{len(items)}</b><span>notifications</span></div>'
             + ''.join(f'<div class="stat"><b>{v}</b><span>{esc(c)}</span></div>' for c, v in by_channel.items()))
    brand = brand_colour(product)
    css = (CSS.replace('BRANDSOFT', tint(brand, .93)).replace('BRANDLINE', tint(brand, .8))
           .replace('BRAND', brand))
    name = re.search(r'^name:\s*(.+)$', product.yml, re.M).group(1).strip()
    d = last_updated(data_path)
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Notification list</title>
<meta name="description" content="Every notification {esc(name)} sends: trigger, recipient, channel and text.">
<!-- Built by toolkit/notifications/build_list.py from notifications.json. Do not edit by hand. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<p class="crumbs">Notifications</p>
<h1>Notification list</h1>
<p class="summary">Every notification {esc(name)} sends: what triggers it, who receives it, on which channel, and what it says.</p>
<div class="stats">{stats}</div>
<div class="tools">
  <label class="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
    <input id="q" type="search" placeholder="Search notifications" autocomplete="off"></label>
  <select id="mod" aria-label="Module"><option value="">All modules</option>{''.join(f'<option>{esc(m)}</option>' for m in order)}</select>
  <select id="st" aria-label="Status"><option value="">All statuses</option>{''.join(f'<option>{esc(s)}</option>' for s in statuses)}</select>
  <div class="chips" role="group" aria-label="Channel">{''.join(f'<button type="button" class="chip-btn" aria-pressed="false" data-ch="{esc(c)}">{esc(c)}</button>' for c in channels)}</div>
  <span class="count" id="count"></span>
</div>
<div class="table-wrap"><table>
<thead><tr><th>Event</th><th>Recipient</th><th>Channel</th><th>Title and message</th><th>Email template</th><th>Status</th></tr></thead>
<tbody>{''.join(body)}<tr class="empty-row" id="none" hidden><td colspan="6">No notification matches.</td></tr></tbody>
</table></div>
<p class="updated">Last updated {d.day} {d:%B %Y}</p>
</div>
<script>{JS}</script>
</body>
</html>
"""
    out = folder / 'notification-list.html'
    out.write_text(page, encoding='utf-8', newline='\n')
    print(f'  wrote {out}  ({len(items)} notifications)')
    update_hub(product, order, items)


def update_hub(product, order, items):
    """Write the module list into the hub's entry for this page (`sections:`),
    so the hub's sidebar lists the modules under the notification list."""
    hub = product.dir / 'index.html'
    if not hub.exists():
        return
    raw = hub.read_bytes().decode('utf-8')
    crlf = '\r\n' in raw
    s = raw.replace('\r\n', '\n')
    m = re.search(r"\n(\s*)file: 'notifications/notification-list\.html',.*?\n\s*\},", s, re.S)
    if not m:
        print('  hub: no entry for notifications/notification-list.html; sidebar not updated')
        return
    indent = m.group(1)

    def count(mod):
        n = sum(i['module'] == mod for i in items)
        return f"{n} notification{'s' if n != 1 else ''}"

    rows = ''.join(f"\n{indent}  {{ id: '{module_id(mod)}', code: {json.dumps(mod)}, "
                   f"label: {json.dumps(mod)}, full: '{count(mod)}' }}," for mod in order)
    block = re.sub(r"\n\s*sections: \[.*?\n\s*\],", '', m.group(0), flags=re.S)
    cut = block.rindex('\n')                      # before the entry's closing "},"
    block = block[:cut] + f"\n{indent}sections: [{rows}\n{indent}]," + block[cut:]
    s = s[:m.start()] + block + s[m.end():]
    if crlf:
        s = s.replace('\n', '\r\n')
    hub.write_bytes(s.encode('utf-8'))
    print(f'  hub: {len(order)} modules listed under the notification list')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('Usage: build_list.py products/<product>')
    build(sys.argv[1])
