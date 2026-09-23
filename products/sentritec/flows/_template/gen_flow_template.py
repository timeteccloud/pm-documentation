#!/usr/bin/env python3
"""Sentritec flow-document template — one swimlane figure per flow, each with its
roles, assumptions, steps, states and business rules.

Copy this file, fill in the DOCUMENT CONTENT block, then run:
    python3 gen_<subject>_flows.py out.html
For a full module specification use gen_srs_template.py instead.
No dependencies; Python 3.8+.
"""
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





# ================================================================ DOCUMENT CONTENT
# ----------------------------------------------------------------------------
# HOW TO USE THIS TEMPLATE
#   1. Copy this file and rename it, e.g. gen_users_flows.py.
#   2. Fill in the blocks below, top to bottom. Everything a reader sees is in
#      this section; nothing below "PAGE" needs editing.
#   3. Run:  python3 gen_<subject>_flows.py out.html
#      No libraries needed. Python 3.8+.
#   4. The output is a page fragment (no <html> wrapper), ready for the Artifact
#      platform. To open it as a local file, wrap it:
#         frag = open('out.html', encoding='utf-8').read()
#         open('standalone.html','w',encoding='utf-8').write(
#             '<!doctype html><html lang="en"><head><meta charset="utf-8">'
#             '<title>My flows</title></head><body>' + frag + '</body></html>')
#
# WHAT THIS DOCUMENT IS FOR
#   A flow document: one diagram per flow, each with the rules that govern it.
#   Use it to agree behaviour before an SRS, or to record how something works
#   today. For a full module specification (numbered sections, data model per
#   requirement), use gen_srs_template.py instead.
#
# CONVENTIONS
#   * The claim is not a summary. It states what a reader would otherwise get
#     wrong. Two or three sentences, under 40 words.
#   * One word per state, everywhere. A state called Inactive in one figure and
#     Suspended in another reads as two different products.
#   * Say which states the system works out and which a person types.
#   * Plain product language. No file paths, no URLs, no code names.
#   * Anything undecided: prefix a list item with '[KIV] ' or wrap text in
#     KIV('…'). Both are highlighted.
#   * Findings at the end are optional — set FINDINGS = [] to drop the section.
# ----------------------------------------------------------------------------

SUBJECT = 'Subject'                        # e.g. 'Users & User Groups'
DOC_TITLE = f'Sentritec {SUBJECT} Flows'   # browser tab title
DOC_H1 = f'{SUBJECT} user flows'           # page heading
DOC_KIND = 'User flows · [ as built / target behaviour ]'
PRODUCT = 'Sentritec One · [ portal or app ]'
DOC_DATE = '[ D Month YYYY ]'
FIG_PREFIX = 'F'                           # figure ids: F1, F2 …

KIV = lambda t: f'<span class="kiv-inline">{t}<span class="kiv-tag">KIV</span></span>'

LEDE = ('[ How many flows, what they cover together, and what the reader should do with them. '
        'Mark one or two words with <b>bold</b>. Two or three sentences. ]')

GLOSSARY = [
    ('[ Term ]', '[ what it means, in one line. ]'),
    ('KIV', 'keep in view — a point still to be confirmed.'),
]

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Refused')]

specs = {}
figures = []

# ---------------------------------------------------------------- F1
# Flow(lanes, columns): lanes are the swimlane rows, in order.
#   f.n(id, column, lane, [title, sub…], kind)  kind: start step decision system email ok alt stop
#   f.e(a, b, label=None, via='down', kind='alt')  'down' only when both share a column
f = Flow(['Actor', 'System', 'Other page'], 6)
#   Keep the first line short (about 24 characters) — only the sub-lines wrap.
#   via='down' draws a straight drop and is only correct when both nodes share a
#   column; leave it off and the router makes an orthogonal dog-leg.
f.n('start', 0, 0, ['[ Where it starts ]', '[ sub-line, optional ]'], 'start')
f.n('act', 1, 0, ['[ What the actor does ]'])
f.n('check', 2, 1, ['[ What the system checks ]'], 'decision')
f.n('ok', 3, 1, ['[ What the system does ]', '[ result ]'], 'system')
f.n('alt', 3, 2, ['[ Other outcome ]', '[ message shown ]'], 'alt')
f.n('done', 4, 0, ['[ Where the actor lands ]'], 'ok')
f.e('start', 'act'); f.e('act', 'check'); f.e('check', 'ok', 'yes')
f.e('check', 'alt', 'no', kind='alt'); f.e('ok', 'done')
specs['f1'] = {
    'roles': [('[ Role ]', '[ What this role does in this flow. ]')],
    'assumptions': [
        '[ A given the drawing depends on. ]',
        '[KIV] [ An assumption still to be confirmed. ]',
    ],
    'flow': [
        '[ Numbered happy path, one action per step. ]',
        '[ What the system shows in return. ]',
        '[ Where the actor ends up. ]',
    ],
    'data': [
        ('[ Record or field ]', '[ Values, limits and lifetimes. ]'),
        ('[ Record or field ]', '[ Which states the system works out, which a person sets. ]'),
    ],
    'rules': [
        ('[ The case ]', '[ What the system does. One sentence. ]'),
        ('[ Open point ]', KIV('[ The decision still needed ]')),
    ],
}
figures.append(dict(
    id='f1',
    who='[ Who does it · start to finish ]',
    title='[ Flow name ]',
    claim='[ Two or three sentences stating what a reader would otherwise get wrong. ]',
    svg=f.render('[ One sentence describing this diagram for a screen reader. ]'),
    spec=specs['f1'],
))

# ---------------------------------------------------------------- F2
f = Flow(['Actor', 'System'], 5)
f.n('open', 0, 0, ['[ Where it starts ]'], 'start')
f.n('do', 1, 0, ['[ Action ]'])
f.n('save', 1, 1, ['[ What is stored or shown ]'], 'system')   # same column as 'do', so via='down' is straight
f.n('end', 2, 0, ['[ End state ]'], 'ok')
f.e('open', 'do'); f.e('do', 'save', via='down'); f.e('save', 'end')
specs['f2'] = {
    'roles': [('[ Role ]', '[ What they do here. ]')],
    'assumptions': ['[ A given this flow depends on. ]'],
    'flow': ['[ Step. ]', '[ Step. ]'],
    'data': [('[ Record ]', '[ Values and limits. ]')],
    'rules': [('[ The case ]', '[ Behaviour. ]')],
}
figures.append(dict(
    id='f2',
    who='[ Who does it ]',
    title='[ Flow name ]',
    claim='[ What a reader would otherwise get wrong. ]',
    svg=f.render('[ One sentence for a screen reader. ]'),
    spec=specs['f2'],
))

# ---------------------------------------------------------------- closing sections
# Optional. Set either list to [] to drop its section.
DECISIONS = [
    '[ A decision these flows assume, in one line. ]',
    '[ Another decision, so the drawing can be corrected in one place. ]',
]
FINDINGS = [
    '<b>[ Short name. ]</b> [ What is wrong or unresolved, and where it shows (F1, F2). ]',
    '<b>[ Short name. ]</b> [ What is wrong, and what it costs the user. ]',
]

FOOTER = (f'{SUBJECT} flows, {DOC_DATE}. [ What these drawings are: agreed behaviour, a proposal, or a record '
          'of how the product works today. Where open decisions are listed, so the drawings can be corrected '
          'in one place. ]')

# ================================================================ PAGE (no edits needed below)
CSS += """
.sw.stop{border-style:solid}
.assume{margin-top:56px;padding:22px 24px;background:var(--surface);border:1px solid var(--rule);border-radius:12px}
.assume h2{font-size:17px;margin-bottom:10px}
.assume ul{margin:0;padding-left:18px;color:var(--ink-soft);font-size:13.8px;line-height:1.6}
.assume li+li{margin-top:4px}
.findings{margin-top:28px;padding:22px 24px;background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--blocker);border-radius:12px}
.findings h2{font-size:17px;margin-bottom:10px}
.findings ol{margin:0;padding-left:20px;color:var(--ink-soft);font-size:13.8px;line-height:1.6}
.findings li+li{margin-top:6px}
.findings b{color:var(--ink);font-weight:600}
.gloss-search{position:sticky;top:-16px;margin:12px -2px 0;padding:4px 2px 6px;background:var(--surface);display:flex;align-items:center}
.gloss-search svg{position:absolute;left:12px;width:15px;height:15px;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round}
.gloss-search input{width:100%;padding:8px 10px 8px 32px;border:1px solid var(--rule-strong);border-radius:8px;font:inherit;font-size:13.5px;color:var(--ink);background:var(--ground);transition:border-color .15s,box-shadow .15s}
.gloss-search input:focus{outline:none;border-color:var(--chrome-soft);box-shadow:0 0 0 3px #EDEEF4;background:var(--surface)}
.gloss-panel dt[hidden],.gloss-panel dd[hidden]{display:none}
.gloss-empty{margin:12px 0 2px;font-size:13px;color:var(--muted)}
"""

def glossary_widget(items):
    dl = ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in items)
    return f'''<div class="gloss-fab">
  <button type="button" class="gloss-btn" id="glossBtn" aria-expanded="false" aria-controls="glossPanel">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H19v3H6.5A2.5 2.5 0 0 1 4 20.5z"/><path d="M8 7.5h7M8 11h5"/></svg>
    <span>Glossary</span>
  </button>
  <div class="gloss-panel" id="glossPanel" hidden>
    <b>Definitions &amp; Acronyms</b>
    <div class="gloss-search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" id="glossQ" placeholder="Search terms" aria-label="Search definitions and acronyms" autocomplete="off"></div>
    <dl id="glossList">{dl}</dl>
    <p class="gloss-empty" id="glossEmpty" hidden>No matching term.</p>
  </div>
</div>
<script>
(function(){{
  var b=document.getElementById('glossBtn'),p=document.getElementById('glossPanel');
  if(!b||!p)return;
  function set(open){{b.setAttribute('aria-expanded',open?'true':'false');p.hidden=!open;}}
  var q=document.getElementById('glossQ'),empty=document.getElementById('glossEmpty');
  var dts=[].slice.call(p.querySelectorAll('dt'));
  q.addEventListener('input',function(){{
    var t=q.value.trim().toLowerCase(),n=0;
    dts.forEach(function(dt){{var dd=dt.nextElementSibling;
      var hit=!t||(dt.textContent+' '+dd.textContent).toLowerCase().indexOf(t)>-1;
      dt.hidden=dd.hidden=!hit;if(hit)n++;}});
    empty.hidden=n>0;
  }});
  b.addEventListener('click',function(e){{e.stopPropagation();set(p.hidden);if(!p.hidden)q.focus();}});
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
        kiv = any('kiv-tag' in c for c in r)
        cls_ = ' class="kiv"' if kiv else ''
        return f'<tr{cls_}><td>' + '</td><td>'.join(r) + '</td></tr>'
    return ('<table class="sub"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join(row(r) for r in rows) + '</tbody></table>')

parts = [f'<title>{DOC_TITLE}</title>',
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">',
         f'<style>{CSS}</style>', glossary_widget(GLOSSARY), '<div class="wrap">']

legend = ''.join(f'<span><i class="sw {k}"></i>{esc(v)}</span>' for k, v in LEGEND)
legend += '<span><i class="sw" style="background:#FFF3B0;border-color:#FFE27A"></i>KIV — to be confirmed</span>'
parts.append(f'''<header class="masthead">
  <div class="eyebrow"><span><i class="dot"></i>{esc(DOC_KIND)}</span><span>{esc(PRODUCT)}</span><span>{esc(DOC_DATE)}</span></div>
  <h1>{esc(DOC_H1)}</h1>
  <p class="lede">{LEDE}</p>
  <div class="legend">{legend}</div>
  <nav class="toc" aria-label="Figures">''')
for i, fg in enumerate(figures):
    fg['num'] = f'{FIG_PREFIX}{i + 1}'
    parts.append(f'<a href="#{fg["id"]}"><span class="k">{fg["num"]}</span>{esc(fg["title"])}</a>')
if DECISIONS:
    parts.append('<a href="#decisions"><span class="k">?</span>Decisions these flows assume</a>')
if FINDINGS:
    parts.append('<a href="#findings"><span class="k">!</span>What doesn’t add up</a>')
parts.append('</nav></header>')

for i, fg in enumerate(figures):
    sp = fg['spec']
    parts.append(f'<figure id="{fg["id"]}" style="animation-delay:{0.05 * i:.2f}s">'
                 f'<div class="fig-head"><span class="fig-num">{fg["num"]}</span><h2>{esc(fg["title"])}</h2>'
                 f'<span class="who">{esc(fg["who"])}</span></div>'
                 f'<p class="claim">{esc(fg["claim"])}</p><div class="canvas">{fg["svg"]}</div>')
    cap = ['<figcaption><table class="spec"><thead><tr><th>Section</th><th>Details</th></tr></thead><tbody>']
    if sp.get('roles'):
        cap.append('<tr><th>User roles</th><td>' + sub(['Role', 'In this flow'], sp['roles']) + '</td></tr>')
    if sp.get('assumptions'):
        cap.append('<tr><th>Assumptions &amp; constraints</th><td><ul>'
                   + ''.join(li(a) for a in sp['assumptions']) + '</ul></td></tr>')
    if sp.get('flow'):
        cap.append('<tr><th>Key steps</th><td><ol>' + ''.join(f'<li>{a}</li>' for a in sp['flow']) + '</ol></td></tr>')
    if sp.get('data'):
        cap.append('<tr><th>States &amp; records</th><td>' + sub(['Record', 'Values'], sp['data']) + '</td></tr>')
    if sp.get('rules'):
        cap.append('<tr><th>Business rules &amp; edge cases</th><td>' + sub(['Case', 'Behaviour'], sp['rules']) + '</td></tr>')
    cap.append('</tbody></table></figcaption></figure>')
    parts.append(''.join(cap))

if DECISIONS:
    parts.append('<section class="assume" id="decisions"><h2>Decisions these flows assume</h2><ul>'
                 + ''.join(li(x) for x in DECISIONS) + '</ul></section>')
if FINDINGS:
    parts.append('<section class="findings" id="findings"><h2>What doesn’t add up</h2><ol>'
                 + ''.join(f'<li>{x}</li>' for x in FINDINGS) + '</ol></section>')
parts.append(f'<footer>{FOOTER}</footer></div>')

import os, sys
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flows.html')
open(out, 'w', encoding='utf-8').write('\n'.join(parts))
print('ok', out)
