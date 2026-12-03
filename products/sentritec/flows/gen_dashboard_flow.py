#!/usr/bin/env python3
"""Generate the Sentritec dashboard user-flow page (as built). Based on _template/gen_flow.py."""
import html
COL_W = 208
GRID_COLS = 7
ROW_H = 96
NODE_W = 172
LANE_LABEL_W = 90
PAD_X = 16
PAD_TOP = 14

class Flow:
    def __init__(self, lanes, cols):
        self.lanes = lanes          # list of lane names (row index -> name)
        self.cols = cols
        # Every figure is drawn on the same GRID_COLS-wide canvas so the type
        # renders at one scale across the whole page. A flow with fewer columns
        # spreads its own columns out to fill that width — longer connectors
        # rather than a band of dead lane on the right. Capped at 1.8x the
        # normal pitch so a three-node flow doesn't read as a train timetable.
        self.pitch = COL_W
        if 1 < cols < GRID_COLS:
            self.pitch = min(COL_W * 1.8, ((GRID_COLS - 1) * COL_W) / (cols - 1))
        self.nodes = {}
        self.edges = []
        self.notes = []

    def n(self, nid, col, row, lines, kind='step'):
        out = [lines[0]]
        for ln in lines[1:]:
            out.extend(wrap(ln, 27))
        self.nodes[nid] = dict(col=col, row=row, lines=out, kind=kind)
        return nid

    def e(self, a, b, label=None, via=None, kind=None, side='right'):
        self.edges.append(dict(a=a, b=b, label=label, via=via, kind=kind, side=side))

    def node_h(self, nd):
        return 32 + 16 * len(nd['lines'])

    def row_heights(self):
        hs = [ROW_H] * len(self.lanes)
        for nd in self.nodes.values():
            hs[nd['row']] = max(hs[nd['row']], self.node_h(nd) + 28)
        return hs

    def row_top(self, r):
        return PAD_TOP + sum(self.row_heights()[:r])

    def geom(self, nid):
        nd = self.nodes[nid]
        h = self.node_h(nd)
        rh = self.row_heights()[nd['row']]
        cx = LANE_LABEL_W + PAD_X + nd['col'] * self.pitch + NODE_W / 2
        cy = self.row_top(nd['row']) + rh / 2
        return dict(x=cx - NODE_W/2, y=cy - h/2, w=NODE_W, h=h, cx=cx, cy=cy)

    def render(self, title):
        # Draw on the common grid, not on this flow's own column count — otherwise a
        # 4-column figure stretches to the same box as a 7-column one and its text
        # renders larger. Narrow flows simply leave empty lane to the right.
        W = LANE_LABEL_W + PAD_X * 2 + max(self.cols, GRID_COLS) * COL_W
        rhs = self.row_heights()
        H = PAD_TOP * 2 + sum(rhs)
        out = []
        out.append(f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}" '
                   f'xmlns="http://www.w3.org/2000/svg" font-family="IBM Plex Sans, sans-serif">')
        out.append('<defs>'
                   '<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                   '<path d="M0,0 L10,5 L0,10 z" fill="#454B6B"/></marker>'
                   '<marker id="ah-dead" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                   '<path d="M0,0 L10,5 L0,10 z" fill="#ED5145"/></marker>'
                   '<marker id="ah-mock" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                   '<path d="M0,0 L10,5 L0,10 z" fill="#F28F3B"/></marker>'
                   '</defs>')
        # lanes
        for i, name in enumerate(self.lanes):
            y = self.row_top(i); rh = rhs[i]
            fill = '#FAF9F7' if i % 2 == 0 else '#F3F1ED'
            out.append(f'<rect x="0" y="{y}" width="{W}" height="{rh}" fill="{fill}"/>')
            out.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#E3E0D9" stroke-width="1"/>')
            out.append(f'<text x="14" y="{y + rh/2 + 4}" font-size="10.5" font-family="IBM Plex Mono, monospace" '
                       f'letter-spacing="1.2" fill="#6E6B66">{esc(name.upper())}</text>')
        out.append(f'<line x1="{LANE_LABEL_W}" y1="{PAD_TOP}" x2="{LANE_LABEL_W}" y2="{H-PAD_TOP}" stroke="#E3E0D9"/>')
        # edges first (under nodes)
        for ed in self.edges:
            A, B = self.geom(ed['a']), self.geom(ed['b'])
            kind = ed['kind'] or 'norm'
            color = {'stop': '#ED5145', 'alt': '#F28F3B'}.get(kind, '#454B6B')
            marker = {'stop': 'ah-dead', 'alt': 'ah-mock'}.get(kind, 'ah')
            dash = ' stroke-dasharray="4 4"' if kind in ('alt', 'ghost') else ''
            if kind == 'ghost': color = '#B5B1A8'; marker = 'ah'
            pts = []
            na, nb = self.nodes[ed['a']], self.nodes[ed['b']]
            if ed['via'] == 'down':      # vertical, same column
                pts = [(A['cx'], A['y'] + A['h']), (B['cx'], B['y'])]
            elif ed['via'] == 'up':
                pts = [(A['cx'], A['y']), (B['cx'], B['y'] + B['h'])]
            elif nb['col'] > na['col']:
                sx, sy = A['x'] + A['w'], A['cy']
                ex, ey = B['x'], B['cy']
                if na['row'] == nb['row']:
                    pts = [(sx, sy), (ex, ey)]
                else:
                    mx = sx + (self.pitch - NODE_W) / 2
                    pts = [(sx, sy), (mx, sy), (mx, ey), (ex, ey)]
            elif nb['col'] < na['col']:   # backward: go under
                sx, sy = A['cx'], A['y'] + A['h']
                ex, ey = B['cx'], B['y'] + B['h']
                my = max(sy, ey) + 22
                pts = [(sx, sy), (sx, my), (ex, my), (ex, ey)]
            else:  # same column, different row
                if nb['row'] > na['row']:
                    pts = [(A['cx'], A['y'] + A['h']), (B['cx'], B['y'])]
                else:
                    pts = [(A['cx'], A['y']), (B['cx'], B['y'] + B['h'])]
            d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
            out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.4"{dash} marker-end="url(#{marker})"/>')
            if ed['label']:
                # label at the middle segment
                if len(pts) == 2:
                    lx = (pts[0][0] + pts[1][0]) / 2; ly = (pts[0][1] + pts[1][1]) / 2 - 6
                    if pts[0][0] == pts[1][0]:  # vertical
                        lx += 8; ly += 6
                        anchor = 'start'
                    else:
                        anchor = 'middle'
                else:
                    # elbow: put label beside the vertical run
                    (x1, y1), (x2, y2) = pts[1], pts[2]
                    lx = x1 + 6; ly = (y1 + y2) / 2 + 4
                    anchor = 'start'
                    if ed.get('side') == 'left': lx = x1 - 6; anchor = 'end'
                    if abs(y2 - y1) < 30:
                        lx = (pts[0][0] + pts[-1][0]) / 2; ly = min(y1, y2) - 6; anchor = 'middle'
                out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="11" fill="{color}" text-anchor="{anchor}" '
                           f'paint-order="stroke" stroke="#FAF9F7" stroke-width="3">{esc(ed["label"])}</text>')
        # nodes
        for nid, nd in self.nodes.items():
            g = self.geom(nid)
            fill, stroke, tcol, dash = KIND_STYLE[nd['kind']]
            rx = 23 if nd['kind'] == 'decision' else 7
            dsh = f' stroke-dasharray="{dash}"' if dash else ''
            sw = 1.3
            out.append(f'<rect x="{g["x"]:.1f}" y="{g["y"]:.1f}" width="{g["w"]}" height="{g["h"]}" rx="{rx}" '
                       f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dsh}/>')
            n = len(nd['lines'])
            start_y = g['cy'] - (n - 1) * 8 + 4.5
            for i, line in enumerate(nd['lines']):
                weight = '600' if i == 0 and nd['kind'] not in ('system','ghost') else '400'
                size = 13 if i == 0 else 11.5
                fill_t = tcol if i == 0 else ('#6E6B66' if nd['kind'] in ('step','start','decision','system','ghost','email') else tcol)
                out.append(f'<text x="{g["cx"]:.1f}" y="{start_y + i*16:.1f}" font-size="{size}" font-weight="{weight}" '
                           f'text-anchor="middle" fill="{fill_t}">{esc(line)}</text>')
        out.append('</svg>')
        return '\n'.join(out)

KIND_STYLE = {
    # kind: (fill, stroke, text, dash)
    'start':   ('#EDEEF4', '#454B6B', '#191919', None),
    'step':    ('#FFFFFF', '#191919', '#191919', None),
    'system':  ('#F1EFEB', '#8389B5', '#3E3E3C', None),
    'decision':('#FFFFFF', '#454B6B', '#454B6B', None),
    'ok':      ('#E8F5F0', '#059669', '#046B4C', None),
    'alt':     ('#FDF2E6', '#F28F3B', '#96540F', '5 4'),
    'stop':    ('#FDEDEB', '#ED5145', '#A32A20', None),
    'email':   ('#EEF1F8', '#616794', '#2F3550', None),
    'ghost':   ('#FFFFFF', '#CFCBC2', '#8B877F', '3 4'),
}

def esc(s): return html.escape(s, quote=True)

def wrap(text, limit):
    if len(text) <= limit: return [text]
    cut = text.rfind(' · ', 0, limit + 1)
    if cut > 6:
        return [text[:cut]] + wrap(text[cut+3:], limit)
    cut = text.rfind(' ', 0, limit + 1)
    if cut > 6:
        return [text[:cut]] + wrap(text[cut+1:], limit)
    return [text]

# ---------------------------------------------------------------- page styles (unchanged from gen_flow.py)
CSS = r"""
:root{--ground:#F7F6F3;--surface:#FFFFFF;--sunk:#F1EFEB;--ink:#191919;--ink-soft:#3E3E3C;--muted:#6E6B66;--rule:#E3E0D9;--rule-strong:#CFCBC2;--surface-sunk:#F1EFEB;--chrome:#454B6B;--chrome-soft:#8389B5;--blocker:#ED5145;--blocker-ink:#A32A20;--conflict:#F28F3B;--conflict-ink:#96540F;--ok:#059669;--ok-ink:#046B4C;--shadow:0 1px 2px rgba(25,25,25,.05),0 8px 24px -16px rgba(25,25,25,.28)}
*{box-sizing:border-box}
body{margin:0;background:var(--ground);color:var(--ink);font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:1320px;margin:0 auto;padding:0 28px 96px}
h1,h2,h3{font-family:Archivo,"IBM Plex Sans",sans-serif;text-wrap:balance;margin:0}
h1{font-size:clamp(32px,4.8vw,50px);font-weight:700;letter-spacing:-.022em;line-height:1.05}
h2{font-size:21px;font-weight:650;letter-spacing:-.012em}
p{margin:0}
code,.ref{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:12px}
code{background:#EDEEF4;color:var(--chrome);padding:0 4px;border-radius:3px}
.ref{color:var(--chrome);background:#EDEEF4;padding:1px 5px;border-radius:3px;white-space:nowrap;font-size:11.5px}
.eyebrow{font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.masthead{padding:56px 0 34px;border-bottom:1px solid var(--rule)}
.masthead .eyebrow{display:flex;flex-wrap:wrap;gap:10px 18px;margin-bottom:22px}
.dot{width:5px;height:5px;border-radius:50%;background:var(--blocker);display:inline-block;margin-right:7px;vertical-align:middle}
.lede{margin-top:20px;max-width:66ch;font-size:18px;line-height:1.58;color:var(--ink-soft)}
.lede b{font-weight:600;color:var(--ink);box-shadow:inset 0 -.42em 0 rgba(242,143,59,.26)}
.gloss-fab{position:fixed;top:18px;right:18px;z-index:60;display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.gloss-btn{display:inline-flex;align-items:center;gap:7px;padding:9px 14px 9px 11px;border:1px solid var(--rule-strong);border-radius:999px;background:var(--surface);color:var(--ink);font:inherit;font-size:13px;font-weight:600;font-family:Archivo,"IBM Plex Sans",sans-serif;cursor:pointer;box-shadow:var(--shadow);transition:border-color .15s,transform .15s,background .15s,color .15s}
.gloss-btn:hover{border-color:var(--chrome-soft);transform:translateY(-1px)}
.gloss-btn:focus-visible{outline:2px solid var(--chrome);outline-offset:2px}
.gloss-btn svg{width:17px;height:17px;flex:none;color:var(--chrome);transition:color .15s}
.gloss-btn[aria-expanded=true]{background:var(--chrome);color:#fff;border-color:var(--chrome)}
.gloss-btn[aria-expanded=true] svg{color:#fff}
.gloss-panel{width:min(380px,calc(100vw - 36px));max-height:min(70vh,560px);overflow:auto;padding:16px 18px;background:var(--surface);border:1px solid var(--rule-strong);border-radius:12px;box-shadow:0 2px 6px rgba(25,25,25,.06),0 18px 44px -18px rgba(25,25,25,.4);animation:glossIn .18s cubic-bezier(.2,.7,.3,1) both}
@keyframes glossIn{from{opacity:0;transform:translateY(-6px) scale(.985)}to{opacity:1;transform:none}}
.gloss-panel>b{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600}
.gloss-panel dl{margin:12px 0 0;display:grid;grid-template-columns:auto 1fr;gap:7px 14px;font-size:13.2px;line-height:1.5}
.gloss-panel dt{font-weight:600;color:var(--ink);white-space:nowrap}
.gloss-panel dd{margin:0;color:var(--muted)}
@media (max-width:620px){.gloss-fab{top:12px;right:12px}.gloss-btn span{display:none}.gloss-btn{padding:10px;gap:0}.gloss-panel dl{grid-template-columns:1fr;gap:2px}.gloss-panel dd{margin-bottom:9px}}
@media print{.gloss-fab{display:none}}
.legend{margin-top:28px;display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center;font-size:12.5px;color:var(--ink-soft)}
.legend span{display:inline-flex;align-items:center;gap:8px}
.sw{width:26px;height:16px;border-radius:4px;border:1.3px solid;display:inline-block}
.sw.step{background:#fff;border-color:#191919}.sw.system{background:#F1EFEB;border-color:#8389B5}
.sw.decision{background:#fff;border-color:#454B6B;border-radius:8px}.sw.ok{background:#E8F5F0;border-color:#059669}
.sw.mock{background:#FDF2E6;border-color:#F28F3B;border-style:dashed}.sw.dead{background:#FDEDEB;border-color:#ED5145;border-style:dashed}
.sw.ghost{background:#fff;border-color:#CFCBC2;border-style:dotted}.sw.alt{background:#FDF2E6;border-color:#F28F3B;border-style:dashed}.sw.stop{background:#FDEDEB;border-color:#ED5145}.sw.email{background:#EEF1F8;border-color:#616794}
.assume{margin-top:56px;padding:22px 24px;background:var(--surface);border:1px solid var(--rule);border-radius:12px}.assume h2{font-size:17px;margin-bottom:10px}.assume ul{margin:0;padding-left:18px;color:var(--ink-soft);font-size:13.8px;line-height:1.6}.assume li+li{margin-top:4px}
.toc{margin-top:26px;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px}
.toc a{display:block;padding:11px 13px;border:1px solid var(--rule);border-radius:8px;background:var(--surface);text-decoration:none;color:var(--ink);font-size:13px;line-height:1.4;transition:border-color .15s,transform .15s}
.toc a:hover{border-color:var(--rule-strong);transform:translateY(-1px)}
.toc a:focus-visible{outline:2px solid var(--chrome);outline-offset:2px}
.toc .k{font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--chrome-soft);display:block;margin-bottom:2px}
figure{margin:0;padding-top:56px;animation:rise .5s cubic-bezier(.2,.7,.3,1) both}
.fig-head{display:flex;gap:14px;align-items:baseline;flex-wrap:wrap}
.fig-num{font-family:"IBM Plex Mono",monospace;font-size:12px;color:var(--chrome-soft);border:1px solid var(--rule-strong);border-radius:4px;padding:2px 7px}
.who{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--chrome);background:#EDEEF4;border-radius:3px;padding:2px 7px;font-weight:500}
.claim{margin-top:10px;max-width:70ch;color:var(--muted);font-size:14.5px}
.canvas{margin-top:18px;background:var(--surface);border:1px solid var(--rule);border-radius:12px;box-shadow:var(--shadow);overflow-x:auto;padding:6px}
.canvas svg{display:block;min-width:900px;width:100%;height:auto}
figcaption{margin-top:18px;overflow-x:auto}
table.spec{width:100%;border-collapse:collapse;font-size:13.3px;line-height:1.5;background:var(--surface);border:1px solid var(--rule-strong)}
table.spec>thead th{background:var(--chrome);color:#fff;text-align:left;padding:9px 12px;font-family:Archivo,sans-serif;font-weight:600;font-size:13px;letter-spacing:.01em;border:1px solid var(--chrome)}
table.spec>tbody>tr>th{width:190px;text-align:left;vertical-align:top;padding:11px 12px;background:var(--surface-sunk,#F1EFEB);border:1px solid var(--rule-strong);font-family:Archivo,sans-serif;font-weight:600;font-size:13.5px;color:var(--ink)}
table.spec>tbody>tr>td{vertical-align:top;padding:10px 12px;border:1px solid var(--rule-strong);color:var(--ink-soft)}
table.spec ul,table.spec ol{margin:0;padding-left:18px}
table.spec li+li{margin-top:4px}
table.sub{width:100%;border-collapse:collapse;font-size:13px}
table.sub th{text-align:left;font-weight:600;color:var(--ink);background:#F7F6F3;padding:6px 10px;border:1px solid var(--rule)}
table.sub td{vertical-align:top;padding:6px 10px;border:1px solid var(--rule);color:var(--ink-soft)}
table.sub td:first-child{width:30%;font-weight:600;color:var(--ink)}
table.sub td p{margin:0 0 6px}
.cell-note{display:block;margin-top:7px;padding:6px 10px;background:#F7F6F3;border-left:2px solid var(--chrome-soft);border-radius:0 4px 4px 0;color:var(--muted);font-size:12.4px;line-height:1.5}
.cell-note b{font-weight:600;color:var(--ink-soft)}
.col-list{margin:7px 0 2px;padding-left:20px}
.col-list li{margin-bottom:5px}
.col-list li::marker{color:var(--chrome-soft);font-weight:600}
.state-list{margin:5px 0 2px;padding-left:18px;list-style:disc}
.state-list li{margin-bottom:2px}
table.sub td p.note{margin:6px 0 0;font-size:12.3px;color:var(--muted)}
table.sub td ul{margin:0;padding-left:16px}
table.sub td li+li{margin-top:3px}
table.mini{width:100%;border-collapse:collapse;font-size:12.6px;margin:2px 0}
table.mini th{text-align:left;font-weight:600;color:var(--muted);background:#FAF9F7;padding:4px 8px;border:1px solid var(--rule)}
table.mini td{padding:4px 8px;border:1px solid var(--rule);vertical-align:top;color:var(--ink-soft)}
table.mini td:first-child{width:44%;font-weight:500;color:var(--ink)}
table.sub tr.kiv td,table.mini tr.kiv td{background:#FFF3B0}
li.kiv-li{background:#FFF3B0;padding:2px 6px;margin-left:-6px;border-radius:3px}
.kiv-inline{background:#FFF3B0;padding:1px 5px;border-radius:3px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
table.spec li ol{margin:6px 0 2px;padding-left:20px}
table.spec li ol li{margin-top:4px}
.kiv-tag{display:inline-block;font-family:"IBM Plex Mono",monospace;font-size:10px;letter-spacing:.08em;font-weight:500;color:#7A5A00;background:#FFE27A;border-radius:3px;padding:1px 5px;margin-left:6px;vertical-align:middle}
@media (max-width:820px){table.spec>tbody>tr>th{width:120px}}
footer{margin-top:64px;padding-top:22px;border-top:1px solid var(--rule);font-size:12.5px;color:var(--muted);max-width:74ch}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (max-width:760px){.wrap{padding:0 16px 72px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""




# ================================================================ DASHBOARD FIGURES
# Source: frontend/src/features/user-admin/modules/dashboard/* (as of 7 Sep 2026)
# plus layouts/DashboardLayout/TopNav.tsx for the header alarm pill.
DOC_TITLE = 'Sentritec Dashboard Flows'
DOC_DATE = '17 Sep 2026'

specs = {}
figures = []

ROLE_ADMIN = ('User Admin', 'Any admin who can open the User Admin portal. The page checks no per-card permission, so every admin sees every card.')

# ---------------------------------------------------------------- D1 Opening and scoping
f = Flow(['Admin', 'Dashboard', 'Top bar'], 6)
f.n('open', 0, 0, ['Open the portal', 'sign-in, or /user-admin'], 'start')
f.n('load', 1, 1, ['Org-wide view', 'every card at All sites'], 'system')
f.n('pill', 1, 2, ['Alarm pill', 'count of doors on alarm'], 'system')
f.n('site', 2, 0, ['Pick a site', 'All sites · KL HQ · Cyberjaya · Penang'], 'decision')
f.n('bld', 3, 0, ['Pick a building', 'optional · list enabled once a site is set'])
f.n('scope', 3, 1, ['Re-scope every card', 'device · door · events · occupancy · usage'], 'system')
f.n('follow', 4, 2, ['Pill follows the scope', 'alarm-free scope → normal bar'], 'system')
f.n('done', 5, 0, ['Scoped view', 'card subtitles name site › building'], 'ok')
f.n('leave', 5, 2, ['Leave the dashboard', 'pill returns to org-wide count'], 'alt')
f.e('open', 'load'); f.e('load', 'pill', via='down'); f.e('load', 'site')
f.e('site', 'bld', 'site set'); f.e('bld', 'scope', via='down')
f.e('scope', 'follow'); f.e('scope', 'done'); f.e('follow', 'leave', kind='alt')
specs['scope'] = {
    'roles': [ROLE_ADMIN],
    'assumptions': [
        'The dashboard is the landing page: <code>/user-admin</code> redirects to <code>/user-admin/dashboard</code>.',
        'Sites and buildings are a fixed list inside the page (3 sites, 7 buildings), not read from Organisation.',
        'There is no floor or door level in the filter. Building is the finest scope.',
        '[KIV] The header is “last updated Today, 11:31 AM” as fixed text. Nothing refreshes it.',
    ],
    'flow': [
        'Admin opens the portal and lands on the dashboard, scoped to <b>All sites</b>.',
        'The top bar shows the org-wide alarm count.',
        'Admin picks a site. The building list fills with that site’s buildings and becomes usable.',
        'Admin optionally picks a building. Picking “All buildings” goes back to the site.',
        'Every card redraws for the new scope, and any card filter (door or device segment) is cleared.',
        'The page tells the top bar how many doors are on alarm <i>in this scope</i>; the pill updates.',
        'On any other page the pill shows the org-wide count again.',
    ],
    'data': [
        ('Scope', 'All sites · a site · a building. One value; a building implies its site.'),
        ('Site list', 'KL HQ — Menara TechHub (Tower A, Tower B, Carpark Block) · Cyberjaya Innovation Centre (Innovation Tower, Visitor Pavilion) · Penang Branch — Bayan Lepas (Branch Office, Training Centre)'),
        ('Header on scroll', 'The scope bar sticks under the top bar; the organisation name hides while stuck.'),
    ],
    'rules': [
        ('Site changes while a building is set', 'Building resets to “All buildings”.'),
        ('Scope is not remembered', 'Reloading or coming back from another page starts at All sites again. Nothing goes into the URL.'),
        ('Pill on the dashboard vs elsewhere', 'Same pill, two meanings: scoped count on the dashboard, org-wide count everywhere else. <span class="kiv-inline">Confirm this is wanted<span class="kiv-tag">KIV</span></span>'),
        ('Pill dismissed', 'Hidden for the browser session only. The alarms stay live on the dashboard.'),
    ],
}
figures.append(dict(
    id='scope', who='User Admin · landing to scoped view',
    title='Opening the dashboard and choosing a scope',
    claim='One site-and-building filter drives every card and the top-bar alarm pill. The scope is not saved: a reload or a trip to another page starts again at All sites.',
    svg=f.render('Open the portal, org-wide view and alarm pill, pick a site, optionally a building, every card re-scoped, pill follows the scope, returns to org-wide on other pages'),
    spec=specs['scope'],
))

# ---------------------------------------------------------------- D2 Device card
f = Flow(['Admin', 'Dashboard', 'Devices page'], 6)
f.n('card', 0, 0, ['Device card', 'total · 30-day uptime · fleet bar'], 'start')
f.n('hover', 1, 0, ['Hover a bar segment'])
f.n('tip', 1, 1, ['Tooltip lists devices', 'Offline or Degraded · none for Online'], 'system')
f.n('click', 2, 0, ['Click the segment'])
f.n('route', 2, 1, ['Route by segment', 'Online · Offline mapped · Degraded not'], 'system')
f.n('filt', 3, 2, ['Devices, filtered', '?filter=online or offline'], 'ok')
f.n('toast', 3, 1, ['Toast only', 'no page opens'], 'alt')
f.n('un', 4, 0, ['Unassigned devices row', 'count of spare readers'], 'start')
f.n('unl', 5, 2, ['Devices, unassigned', '?filter=unassigned'], 'ok')
f.e('card', 'hover'); f.e('hover', 'tip', via='down'); f.e('hover', 'click')
f.e('click', 'route', via='down'); f.e('route', 'filt', 'mapped'); f.e('route', 'toast', 'Degraded', kind='alt')
f.e('un', 'unl')
specs['device'] = {
    'roles': [ROLE_ADMIN],
    'assumptions': [
        'Device states on the card: <b>Online</b>, <b>Degraded</b>, <b>Offline</b>. <b>Unassigned</b> is an extra flag, shown on its own row.',
        'Online is worked out: total minus Offline minus Degraded.',
        'Uptime is one figure per scope plus 30 daily bars. There is no per-device uptime.',
        '[KIV] No page data ever marks a device Degraded, so that segment and its route are never seen.',
    ],
    'flow': [
        'Admin reads the total, the 30-day uptime and “N / total online”.',
        'Hovering an uptime bar shows that day and its uptime %.',
        'Hovering the Offline segment lists the offline devices by name.',
        'Clicking a segment opens Devices filtered to that state.',
        '“Unassigned devices” opens Devices filtered to unassigned.',
        '“View All” opens Devices with no filter.',
    ],
    'data': [
        ('All sites', '26 devices · 99.6% uptime · 4 unassigned'),
        ('Uptime bar colour', 'red below 98% · amber below 99.8% · grey otherwise'),
        ('Segment colour', 'Online green · Degraded amber · Offline red'),
    ],
    'rules': [
        ('Spare readers', '<span class="kiv-inline">The 4 unassigned spare readers count as Offline, so All sites reads <b>18 / 26 online</b> with 8 Offline, while the tooltip lists 5 lines<span class="kiv-tag">KIV</span></span><div class="cell-note">Unassigned stock is not an outage. Either leave it out of the fleet total or give it its own grey segment.</div>'),
        ('Site with no offline devices', 'The bar is a single green segment. The “all healthy” message exists in the page but is never shown.'),
        ('Unassigned at a site scope', 'Always 0. Spare readers belong to no site, so they only count at All sites.'),
    ],
}
figures.append(dict(
    id='device', who='User Admin · read and drill down',
    title='Device card',
    claim='The bar segments and the Unassigned row each open Devices with a filter. Spare readers in stock count as Offline today, so the fleet looks less healthy than it is.',
    svg=f.render('Device card: hover a segment for a device list, click it to open Devices filtered; Degraded has no route and only shows a toast; Unassigned row opens unassigned devices'),
    spec=specs['device'],
))

# ---------------------------------------------------------------- D3 Door alarms
f = Flow(['Top bar', 'Admin', 'Dashboard', 'Door page'], 6)
f.n('pill', 0, 0, ['Alarm pill', 'from another page → ?alarms=1'], 'start')
f.n('banner', 0, 1, ['Doors on alarm banner', 'red when active · calm at 0'], 'start')
f.n('chk', 1, 2, ['Active alarm in scope?', 'forced open · tamper'], 'decision')
f.n('none', 2, 2, ['Toast', 'No active alarms right now'], 'alt')
f.n('modal', 2, 1, ['Door alarms pop-up', 'one live clip per active door'])
f.n('max', 3, 1, ['Maximise a clip', 'large player above the list'])
f.n('match', 4, 2, ['Match the door name', 'known → its page · unknown → Doors list'], 'system')
f.n('door', 5, 3, ['Door page', 'or Doors list'], 'ok')
f.n('close', 5, 1, ['Close', 'toast: Acknowledged and assigned to IT Operations'], 'stop')
f.e('banner', 'chk'); f.e('pill', 'chk')
f.e('chk', 'modal', 'yes'); f.e('chk', 'none', 'none', kind='alt')
f.e('modal', 'max'); f.e('max', 'match', 'door arrow'); f.e('match', 'door')
f.e('max', 'close', kind='stop')
specs['alarms'] = {
    'roles': [ROLE_ADMIN],
    'assumptions': [
        '“On alarm” means forced open or tamper that is still active. Held open has its own banner (D4).',
        'Resolved alarms are not in this pop-up.',
        'Footage is simulated in the page. No camera is connected.',
        'The pop-up is read-only: nothing in it acknowledges, silences or resolves an alarm.',
    ],
    'flow': [
        'The door card shows “N doors on alarm” in red, or “No active alarms” when calm.',
        'Admin clicks the banner, or the pill in the top bar.',
        'If nothing is active in the current scope, a toast says so.',
        'Otherwise the pop-up lists each active door with a live clip, its building and the time it started.',
        'Admin can maximise one clip; the minimise button returns to the list.',
        'The arrow on a clip opens that door’s page.',
    ],
    'data': [
        ('All sites, now', '3 on alarm: Loading Bay (KL HQ), Finance &amp; Legal Floor (KL HQ), Atrium Main Door (Cyberjaya) — all forced open'),
        ('Door page mapping', '13 door names map to a door record. Any other name opens the Doors list instead.'),
        ('Pop-up subtitle', '“N doors on alarm” plus the scope name when not All sites'),
    ],
    'rules': [
        ('Close button', '<span class="kiv-inline">Shows “Acknowledged and assigned to IT Operations.” although nothing was acknowledged. The × and Esc close silently<span class="kiv-tag">KIV</span></span><div class="cell-note">Either make Close silent, or add a real Acknowledge action with an owner and an audit entry.</div>'),
        ('Pill from another page', 'Opens the dashboard with <code>?alarms=1</code>, removes it from the URL, then opens the pop-up at All sites.'),
        ('Scope with no alarms', 'Banner turns calm, pill returns to the normal bar, click shows a toast.'),
        ('Tamper alarm', 'The only tamper in the data is already resolved, so tamper never appears in this pop-up today.'),
    ],
}
figures.append(dict(
    id='alarms', who='User Admin · alarm to door',
    title='Door alarms',
    claim='The banner and the top-bar pill open the same pop-up with live footage for each door still on alarm. It only shows alarms: no button acknowledges one, even though Close says it did.',
    svg=f.render('Door alarms: banner or top-bar pill, check for active alarms in scope, toast if none, otherwise pop-up with clips, maximise, open the door page; Close shows a misleading acknowledged toast'),
    spec=specs['alarms'],
))

# ---------------------------------------------------------------- D4 Held open + door status
f = Flow(['Admin', 'Dashboard', 'Doors page'], 6)
f.n('held', 0, 0, ['Held-open banner', 'amber when active'], 'start')
f.n('q', 1, 1, ['Held-open events today?', 'active and auto-cleared'], 'decision')
f.n('t', 2, 2, ['Toast', 'No held open events today at this site'], 'alt')
f.n('m', 2, 0, ['Held open pop-up', 'active clip live · cleared ones replay'])
f.n('bar', 3, 0, ['Door status bar', 'Normal · Opened · Closed'], 'start')
f.n('tip', 3, 1, ['Tooltip lists doors', 'Opened or Closed · none for Normal'], 'system')
f.n('clk', 4, 0, ['Click a segment'])
f.n('all', 5, 0, ['View All'], 'start')
f.n('doors', 5, 2, ['Doors list', 'unfiltered'], 'ok')
f.e('held', 'q'); f.e('q', 'm', 'yes'); f.e('q', 't', 'none', kind='alt')
f.e('bar', 'tip', via='down'); f.e('bar', 'clk'); f.e('clk', 'doors', 'toast says filtered'); f.e('all', 'doors', via='down')
specs['doors'] = {
    'roles': [ROLE_ADMIN],
    'assumptions': [
        'Door states on the card: <b>Normal</b>, <b>Opened</b> (on schedule or on alarm), <b>Closed</b> (lockdown).',
        '“Door with sensor” counts doors with a position sensor — only those can raise forced-open, held-open or tamper alarms.',
        'The held-open limit is 60 seconds.',
        '[KIV] Opened mixes doors unlocked on schedule with doors forced open. One colour for both.',
    ],
    'flow': [
        'Admin reads the total, “N / total normal”, today’s door activity and the sensor count.',
        'Hovering Opened or Closed lists those doors and why.',
        'Clicking a segment, or View All, opens the Doors list.',
        'The held-open banner opens a pop-up with every held-open event today: the active one live, the cleared ones as replays with their duration.',
    ],
    'data': [
        ('All sites', '22 doors · 14 Normal · 7 Opened · 1 Closed · 84 events today · 20 / 22 with sensor'),
        ('Held open today (All sites)', '1 active (Tower B Entrance) · 3 auto-cleared'),
        ('Segment colour', 'Normal green · Opened amber · Closed grey'),
    ],
    'rules': [
        ('Segment click', '<span class="kiv-inline">Toast says “Opening door list filtered to Opened doors…” but the Doors list opens with no filter<span class="kiv-tag">KIV</span></span>'),
        ('Held-open banner count vs pop-up', 'Banner counts active doors only (“1 door held open”); pop-up subtitle counts every event today (“4 events today”).'),
        ('Close on the held-open pop-up', 'Same misleading “Acknowledged” toast as D3.'),
        ('Unlock from the dashboard', 'A per-door pop-up with “Unlock 5 sec” exists in the page but its list is hidden, so it cannot be reached.'),
    ],
}
figures.append(dict(
    id='doors', who='User Admin · door status and held open',
    title='Door status and held-open doors',
    claim='Opened covers both scheduled unlocks and forced doors, so it does not mean trouble by itself. Every click from this card lands on the unfiltered Doors list.',
    svg=f.render('Held-open banner opens a pop-up of held-open events or a toast; door status bar tooltip lists doors; clicking a segment or View All opens the unfiltered Doors list'),
    spec=specs['doors'],
))

# ---------------------------------------------------------------- D5 Live events
f = Flow(['Admin', 'Dashboard', 'Access logs'], 6)
f.n('card', 0, 0, ['Live Events', 'N today · latest 6'], 'start')
f.n('tick', 1, 1, ['New event every 8 s', 'newest on top · capped at 6'], 'system')
f.n('chip', 2, 0, ['Pick a chip', 'All · Denied · Granted'])
f.n('flt', 2, 1, ['Filter the rows', 'scope + chip'], 'system')
f.n('rows', 3, 0, ['Matching rows', 'result · time · door · person'], 'ok')
f.n('empty', 3, 1, ['Nothing matches', '“No matching events right now.”'], 'alt')
f.n('all', 4, 0, ['View All'])
f.n('log', 4, 2, ['Access logs'], 'ok')
f.e('card', 'tick'); f.e('chip', 'flt', via='down'); f.e('tick', 'flt')
f.e('flt', 'rows'); f.e('flt', 'empty', 'none', kind='alt')
f.e('rows', 'all'); f.e('all', 'log', via='down')
specs['events'] = {
    'roles': [ROLE_ADMIN],
    'assumptions': [
        'Events arrive from a fixed rotation of 6 samples every 8 seconds. There is no live feed yet.',
        'The list keeps 6 rows, visible or not. Filtering hides rows; it does not fetch more.',
        'Result words on a row: <b>Success</b>, <b>Failed</b>, <b>Held open</b>. The chips say <b>Granted</b> and <b>Denied</b>.',
    ],
    'flow': [
        'Admin sees today’s count and the latest 6 events.',
        'A new event appears at the top every 8 seconds; the oldest drops off.',
        'Admin picks Denied or Granted; picking the same chip again, or All, clears it.',
        'Held-open and other door events only show under All.',
        '“View All” opens Access logs.',
    ],
    'data': [
        ('Today count', 'All sites 84 · KL HQ 52 · Cyberjaya 21 · Penang 11'),
        ('Row', 'result · time · door · person · method icon (card, QR + PIN, face, temporary key, console)'),
    ],
    'rules': [
        ('Building scope', '<span class="kiv-inline">New events carry a site but no building, so with a building selected every new row is hidden. Within about 48 seconds the list is empty<span class="kiv-tag">KIV</span></span>'),
        ('Word mismatch', 'Chip “Granted” filters rows labelled “Success”; “Denied” filters “Failed”. Pick one pair.'),
        ('Quiet site', 'Rows for other sites keep arriving and pushing out this site’s rows, so a quiet site empties out too.'),
        ('Count', '“N today” is fixed per scope and does not grow with new rows.'),
    ],
}
figures.append(dict(
    id='events', who='User Admin · watch and filter',
    title='Live events',
    claim='The feed holds six rows in total and filters hide rows rather than fetching more. With a building selected, new events never show and the list empties within a minute.',
    svg=f.render('Live events: new event every 8 seconds, filter by scope and chip, matching rows or empty message, View All opens access logs'),
    spec=specs['events'],
))

# ---------------------------------------------------------------- D6 Occupancy + usage
f = Flow(['Admin', 'Dashboard', 'Module page'], 6)
f.n('occ', 0, 0, ['Occupancy Trends', 'entries · exits · net occupancy'], 'start')
f.n('range', 1, 0, ['Pick a range', 'Today · 7 days · 30 days'])
f.n('scale', 1, 1, ['Scale to the scope', 'org series × site share'], 'system')
f.n('draw', 2, 1, ['Chart + insight + 4 stats', 'hover → values for one slot'], 'system')
f.n('read', 3, 0, ['Read the trend'], 'ok')
f.n('use', 4, 0, ['System Usage', '8 counts for the scope'], 'start')
f.n('tile', 5, 0, ['Click a tile'])
f.n('mod', 5, 2, ['That module', 'users · groups · doors · levels · devices · keys · schedules · exceptions'], 'ok')
f.e('occ', 'range'); f.e('range', 'scale', via='down'); f.e('scale', 'draw'); f.e('draw', 'read')
f.e('use', 'tile'); f.e('tile', 'mod', via='down')
specs['trends'] = {
    'roles': [ROLE_ADMIN],
    'assumptions': [
        'Entries and exits are bars; net occupancy is a line. Today also draws a “typical day” line.',
        'A site or building chart is the org-wide series multiplied by a fixed share. There is no per-site data.',
        'The 7- and 30-day charts end on Fri 21 Aug 2026, fixed in the page.',
        'Today’s Schedule (temporary keys and door exceptions) is built but hidden.',
    ],
    'flow': [
        'Admin reads the chart for Today; the insight line and four stats sit under it.',
        'Admin switches to 7 or 30 days; the range stays selected when the scope changes.',
        'Hovering the chart shows the values for that hour or day.',
        'Each System Usage tile opens its module page.',
    ],
    'data': [
        ('Today stats (All sites)', 'Total users 22 · On site now 16 · Off site now 6 · Peak occupancy 16'),
        ('7 days stats', 'Entries · Exits · Busiest day · Peak occupancy'),
        ('System Usage (All sites)', 'Users 22 · User groups 14 · Doors 22 · Access levels 8 · Devices 26 · Temporary keys 8 · Door schedules 6 · Door exceptions 12'),
        ('Tile routes', 'Doors and Access levels open the Access page; User groups opens Users › Groups; Door exceptions opens Schedules › Exceptions'),
    ],
    'rules': [
        ('Insight at a site scope', 'Written from the scaled numbers. The 7-day note still says “Mon 17 Aug ran light — company holiday” for every site.'),
        ('30-day average', '<span class="kiv-inline">Divides by 22 weekdays whatever the range holds<span class="kiv-tag">KIV</span></span>'),
        ('Occupancy definition', '<span class="kiv-inline">Not stated. Entries minus exits, or last read per person? Needed before real data<span class="kiv-tag">KIV</span></span>'),
        ('Tile counts', 'Fixed per scope; they do not come from the module pages they open.'),
    ],
}
figures.append(dict(
    id='trends', who='User Admin · trends and totals',
    title='Occupancy trends and system usage',
    claim='Site and building charts are the org-wide chart scaled down by a fixed share, not measured per site. Each usage tile is a shortcut into its module.',
    svg=f.render('Occupancy: pick a range, scaled to scope, chart insight and stats; System Usage: click a tile to open its module'),
    spec=specs['trends'],
))

LEDE = ('Six flows covering what the User Admin dashboard does <b>as built today</b>: the scope filter, the device '
        'and door cards, alarms, live events, and trends. Each figure is drawn from the frontend code of 7 Sep 2026, '
        'with the rules under it. Yellow rows are behaviour that looks unintended or still needs a decision.')

GLOSSARY = [
    ('Scope', 'what the dashboard is showing: all sites, one site, or one building.'),
    ('Site', 'a grouping of buildings, such as a campus or branch.'),
    ('Building', 'a physical structure inside a site.'),
    ('On alarm', 'a door forced open or tampered with, and not yet cleared.'),
    ('Held open', 'a door left open past its 60-second limit.'),
    ('Opened', 'a door that is open now, on schedule or not.'),
    ('Closed', 'a door in lockdown.'),
    ('Unassigned', 'a device in stock, not yet placed on a door.'),
    ('Toast', 'the short message at the bottom of the screen.'),
]

LEGEND = [('step', 'Admin action'), ('decision', 'Choice / check'), ('system', 'Page logic'),
          ('ok', 'Lands'), ('alt', 'Alternate / empty branch'), ('stop', 'Wrong as built')]

FINDINGS = [
    '<b>Close says “Acknowledged”.</b> Both alarm pop-ups show “Acknowledged and assigned to IT Operations.” on Close. Nothing is acknowledged or assigned (D3, D4).',
    '<b>Building scope empties Live Events.</b> New events have no building, so they are hidden and the list runs dry in under a minute (D5).',
    '<b>Spare stock reads as outage.</b> 4 unassigned readers count as Offline: 18 / 26 online at All sites (D2).',
    '<b>Filtered clicks land unfiltered.</b> Door status segments promise a filtered list and open the plain Doors list (D4).',
    '<b>Two sets of numbers.</b> The page markup starts with 36 devices / 24 doors; the script replaces them with 26 / 22. Whichever is stale can flash on load.',
    '<b>Site names disagree.</b> The filter says KL HQ, Cyberjaya, Penang. Hidden and unused tables still say “HQ — Shah Alam” and “Johor Branch”, and Loading Bay sits in Johor in one table and KL HQ › Carpark Block in another.',
    '<b>Time is fixed.</b> “Last updated 11:31 AM”, clip start times and “Fri 21 is today” are all fixed in the page.',
    '<b>Built but unreachable.</b> Today’s Schedule panel, the per-door pop-up with Unlock 5 sec, the Degraded state and a 15-row event table are in the code but never shown.',
]

FOOTER = ('Drawn from <code>features/user-admin/modules/dashboard</code> (DashboardPage, opsDashboardMarkup, opsDashboardScript) '
          'and <code>layouts/DashboardLayout/TopNav.tsx</code>, as of 7 September 2026. The dashboard is a port of the approved '
          'mockup <code>website/sentritec_ops_dashboard.html</code>; fixes belong in the mockup first, then regenerated. '
          'Dealer, distributor and Sentritec Admin dashboards are not covered.')

# ================================================================ PAGE
CSS += """
.sw.stop{border-style:solid}
.findings{margin-top:56px;padding:22px 24px;background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--blocker);border-radius:12px}
.findings h2{font-size:17px;margin-bottom:10px}
.findings ol{margin:0;padding-left:20px;color:var(--ink-soft);font-size:13.8px;line-height:1.6}
.findings li+li{margin-top:6px}
.findings b{color:var(--ink);font-weight:600}
"""

def glossary_widget(items):
    dl = ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in items)
    return f'''<div class="gloss-fab">
  <button type="button" class="gloss-btn" id="glossBtn" aria-expanded="false" aria-controls="glossPanel">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H19v3H6.5A2.5 2.5 0 0 1 4 20.5z"/><path d="M8 7.5h7M8 11h5"/></svg>
    <span>Glossary</span>
  </button>
  <div class="gloss-panel" id="glossPanel" hidden>
    <b>Words used the same way throughout</b>
    <dl>{dl}</dl>
  </div>
</div>
<script>
(function(){{
  var b=document.getElementById('glossBtn'),p=document.getElementById('glossPanel');
  if(!b||!p)return;
  function set(open){{b.setAttribute('aria-expanded',open?'true':'false');p.hidden=!open;}}
  b.addEventListener('click',function(e){{e.stopPropagation();set(p.hidden);}});
  document.addEventListener('click',function(e){{if(!p.hidden&&!p.contains(e.target)&&!b.contains(e.target))set(false);}});
  document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!p.hidden){{set(false);b.focus();}}}});
}})();
</script>'''

def li(t):
    if t.startswith('[KIV] '):
        return f'<li class="kiv-li">{t[6:]} <span class="kiv-tag">KIV</span></li>'
    return f'<li>{t}</li>'

def sub(headers, rows):
    def row(r):
        return '<tr><td>' + '</td><td>'.join(r) + '</td></tr>'
    return ('<table class="sub"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join(row(r) for r in rows) + '</tbody></table>')

parts = [f'<title>{DOC_TITLE}</title>',
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">',
         f'<style>{CSS}</style>', glossary_widget(GLOSSARY), '<div class="wrap">']
legend = ''.join(f'<span><i class="sw {k}"></i>{esc(v)}</span>' for k, v in LEGEND)
legend += '<span><i class="sw" style="background:#FFF3B0;border-color:#FFE27A"></i>KIV — to be confirmed</span>'
parts.append(f'''<header class="masthead">
  <div class="eyebrow"><span><i class="dot"></i>User flows · as built</span><span>Sentritec One · User Admin portal</span><span>{DOC_DATE}</span></div>
  <h1>Dashboard user flows</h1>
  <p class="lede">{LEDE}</p>
  <div class="legend">{legend}</div>
  <nav class="toc" aria-label="Figures">''')
for i, fg in enumerate(figures):
    fg['num'] = f'D{i+1}'
    parts.append(f'<a href="#{fg["id"]}"><span class="k">{fg["num"]}</span>{esc(fg["title"])}</a>')
parts.append('<a href="#findings"><span class="k">!</span>What doesn’t add up</a></nav></header>')

for i, fg in enumerate(figures):
    sp = fg['spec']
    parts.append(f'<figure id="{fg["id"]}" style="animation-delay:{0.05*i:.2f}s">'
                 f'<div class="fig-head"><span class="fig-num">{fg["num"]}</span><h2>{esc(fg["title"])}</h2><span class="who">{esc(fg["who"])}</span></div>'
                 f'<p class="claim">{esc(fg["claim"])}</p><div class="canvas">{fg["svg"]}</div>')
    cap = ['<figcaption><table class="spec"><thead><tr><th>Section</th><th>Details</th></tr></thead><tbody>',
           '<tr><th>User roles</th><td>' + sub(['Role', 'In this flow'], sp['roles']) + '</td></tr>',
           '<tr><th>Assumptions &amp; constraints</th><td><ul>' + ''.join(li(a) for a in sp['assumptions']) + '</ul></td></tr>',
           '<tr><th>Key flows</th><td><ol>' + ''.join(f'<li>{a}</li>' for a in sp['flow']) + '</ol></td></tr>',
           '<tr><th>States &amp; records</th><td>' + sub(['Record', 'Values'], sp['data']) + '</td></tr>',
           '<tr><th>Business rules &amp; edge cases</th><td>' + sub(['Case', 'Behaviour'], sp['rules']) + '</td></tr>',
           '</tbody></table></figcaption></figure>']
    parts.append(''.join(cap))

parts.append('<section class="findings" id="findings"><h2>What doesn’t add up, as built</h2><ol>'
             + ''.join(f'<li>{x}</li>' for x in FINDINGS) + '</ol></section>')
parts.append(f'<footer>{FOOTER}</footer></div>')

import os, sys
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dashboard-flows.html')
open(out, 'w', encoding='utf-8').write('\n'.join(parts))
print('ok', out)
