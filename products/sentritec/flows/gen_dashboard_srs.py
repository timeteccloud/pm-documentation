#!/usr/bin/env python3
"""Generate the Sentritec Dashboard SRS page (SRS-template structure, flow-template design)."""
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
:root{--ground:#FFFFFF;--surface:#FFFFFF;--sunk:#F1EFEB;--ink:#191919;--ink-soft:#3E3E3C;--muted:#6E6B66;--rule:#E3E0D9;--rule-strong:#CFCBC2;--surface-sunk:#F1EFEB;--chrome:#454B6B;--chrome-soft:#8389B5;--blocker:#ED5145;--blocker-ink:#A32A20;--conflict:#F28F3B;--conflict-ink:#96540F;--ok:#059669;--ok-ink:#046B4C;--shadow:0 1px 2px rgba(25,25,25,.05),0 8px 24px -16px rgba(25,25,25,.28)}
*{box-sizing:border-box}
*{scrollbar-width:thin;scrollbar-color:rgba(0,0,0,.25) transparent}
*::-webkit-scrollbar{width:6px;height:6px}
*::-webkit-scrollbar-track{background:transparent}
*::-webkit-scrollbar-thumb{background:rgba(0,0,0,.18);border-radius:3px}
*::-webkit-scrollbar-thumb:hover{background:rgba(0,0,0,.35)}
body{margin:0;background:#F9F9F9;color:var(--ink);font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:794px;margin:28px auto 56px;padding:0;display:flex;flex-direction:column;gap:24px}
h1,h2,h3{font-family:Archivo,"IBM Plex Sans",sans-serif;text-wrap:balance;margin:0}
h1{font-size:clamp(22px,2.6vw,28px);font-weight:700;letter-spacing:-.022em;line-height:1.05}
h2{font-size:21px;font-weight:650;letter-spacing:-.012em}
p{margin:0}
code,.ref{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:12px}
code{background:#EDEEF4;color:var(--chrome);padding:0 4px;border-radius:3px}
.ref{color:var(--chrome);background:#EDEEF4;padding:1px 5px;border-radius:3px;white-space:nowrap;font-size:11.5px}
.eyebrow{font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.masthead{padding:76px 56px 56px}
.masthead,section.sec{background:var(--surface);border:1px solid var(--rule);border-radius:6px;box-shadow:var(--shadow);min-height:1123px}
.wrap{counter-reset:sheet}
.masthead,section.sec{position:relative;counter-increment:sheet}
.masthead::after,section.sec::after{content:"Page " counter(sheet);position:absolute;top:26px;right:32px;font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--muted)}
.masthead::before,section.sec::before{content:"Confidential";position:absolute;top:26px;left:32px;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.08em;color:var(--muted)}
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
.gloss-search{position:sticky;top:-16px;margin:12px -2px 0;padding:4px 2px 6px;background:var(--surface);display:flex;align-items:center}
.gloss-search svg{position:absolute;left:12px;width:15px;height:15px;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round}
.gloss-search input{width:100%;padding:8px 10px 8px 32px;border:1px solid var(--rule-strong);border-radius:8px;font:inherit;font-size:13.5px;color:var(--ink);background:var(--ground);transition:border-color .15s,box-shadow .15s}
.gloss-search input:focus{outline:none;border-color:var(--chrome-soft);box-shadow:0 0 0 3px #EDEEF4;background:var(--surface)}
.gloss-panel dt[hidden],.gloss-panel dd[hidden]{display:none}
.gloss-empty{margin:12px 0 2px;font-size:13px;color:var(--muted)}
.gloss-panel dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:7px 14px;font-size:13.2px;line-height:1.5}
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
.toc{margin-top:34px}
.toc .toc-title{font-family:Archivo,"IBM Plex Sans",sans-serif;font-size:17px;font-weight:700;margin-bottom:12px}
.toc a{display:flex;align-items:baseline;gap:10px;padding:5px 0;text-decoration:none;color:var(--ink);font-size:14.5px;line-height:1.5;transition:color .15s}
.toc a::after{content:"";flex:1;margin-left:10px;border-bottom:1.5px dotted var(--rule-strong);transform:translateY(-3px)}
.toc a:hover{color:var(--chrome);text-shadow:0 0 .6px currentColor,0 0 .6px currentColor}
.toc a:hover::after{border-bottom-color:var(--chrome-soft)}
.toc a:focus-visible{outline:2px solid var(--chrome);outline-offset:2px}
.toc a.sub{padding-left:26px}
.toc a.sub2{padding-left:52px}
.toc a.sub2 .k{min-width:52px}
.toc .k{font-family:"IBM Plex Mono",monospace;font-size:12.5px;color:var(--chrome);min-width:32px}
figure{margin:0;padding-top:56px;animation:rise .5s cubic-bezier(.2,.7,.3,1) both}
.fig-head{display:flex;gap:14px;align-items:baseline;flex-wrap:wrap}
.fig-num{font-family:"IBM Plex Mono",monospace;font-size:12px;color:var(--chrome-soft);border:1px solid var(--rule-strong);border-radius:4px;padding:2px 7px}
.who{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--chrome);background:#EDEEF4;border-radius:3px;padding:2px 7px;font-weight:500}
.claim{margin-top:10px;max-width:70ch;color:var(--muted);font-size:14.5px}
.canvas{margin-top:18px;background:var(--surface);border:1px solid var(--rule);border-radius:12px;box-shadow:var(--shadow);overflow-x:auto;padding:6px}
/* Legend + flow diagram share one card. */
.flow-card{margin-top:14px;background:var(--surface);border:1px solid var(--rule);border-radius:12px;box-shadow:var(--shadow);overflow:hidden}
.flow-card .legend{margin:0;padding:8px 14px;border-top:1px solid var(--rule);font-size:11px;gap:6px 14px}
.flow-card .legend .sw{width:19px;height:12px;border-radius:3px}
.flow-card .legend .sw.decision{border-radius:999px}
.flow-card .canvas{margin:0;border:0;border-radius:0;box-shadow:none}
/* Canvas scrollbar appears only while hovering the diagram. */
.canvas{scrollbar-color:transparent transparent}
.canvas:hover{scrollbar-color:rgba(0,0,0,.25) transparent}
.canvas::-webkit-scrollbar-thumb{background:transparent}
.canvas:hover::-webkit-scrollbar-thumb{background:rgba(0,0,0,.18)}
.canvas:hover::-webkit-scrollbar-thumb:hover{background:rgba(0,0,0,.35)}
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
.lu{display:inline-flex;align-items:center;gap:7px;font-size:13px;color:#67718a;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:3px 11px;white-space:nowrap}
.lu.amber{color:#96540F;background:#FDF2E6;border-color:#F5C58F}
.lu.red{color:#A32A20;background:#FDEDEB;border-color:#F3A79F}
.lu-spin{width:11px;height:11px;border:2px solid #CFCBC2;border-top-color:#454B6B;border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
table.states td:first-child{width:16%}table.states td:nth-child(2){width:34%}
.ui-label{margin-top:18px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;color:var(--muted)}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:8px}
figure.shot{margin:0;animation:none;padding:0}
figure.shot.wide{grid-column:1/-1}
.sec>figure.shot{margin-top:16px}
figure.shot img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow);background:#fff;transition:transform .2s}
figure.shot a:hover img{transform:translateY(-2px)}
figure.shot figcaption{margin-top:7px;font-size:12.8px;color:var(--muted)}
figure.shot figcaption b{color:var(--ink-soft)}
@media (max-width:760px){.shots{grid-template-columns:1fr}}
li.kiv-li{background:#FFF3B0;padding:2px 6px;margin-left:-6px;border-radius:3px}
.kiv-inline{background:#FFF3B0;padding:1px 5px;border-radius:3px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
table.spec li ol{margin:6px 0 2px;padding-left:20px}
table.spec li ol li{margin-top:4px}
.kiv-tag{display:inline-block;font-family:"IBM Plex Mono",monospace;font-size:10px;letter-spacing:.08em;font-weight:500;color:#7A5A00;background:#FFE27A;border-radius:3px;padding:1px 5px;margin-left:6px;vertical-align:middle}
@media (max-width:820px){table.spec>tbody>tr>th{width:120px}}
footer{margin-top:64px;padding-top:22px;border-top:1px solid var(--rule);font-size:12.5px;color:var(--muted);max-width:74ch}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (max-width:760px){.wrap{margin:0;gap:0}.masthead,section.sec{border:0;border-radius:0;box-shadow:none;min-height:0;padding:24px 16px 48px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""





# ================================================================ DOCUMENT CONTENT
# Structure follows SRS-template.docx (module SRS). Plain product language; a few
# technical terms (filter, pop-up, tooltip, scope) are kept and defined in the Glossary.
# Document code: ST<ddmmyy published>-<running no> - product - (module) SRS
DOC_CODE = 'ST220926-1 - SentriTec One - (Dashboard) SRS'
DOC_TITLE = DOC_CODE
# Masthead subtext: "Prepared (by <name>) <date>; Last Updated <date>, <time>"
PREPARED_BY = 'Siti Aisyah'
PREPARED_DATE = '17/09/2026'
LAST_UPDATED = '22/09/2026, 8:49 AM'

B = '→'
KIV = lambda t: f'<span class="kiv-inline">{t}<span class="kiv-tag">KIV</span></span>'

# ---------------------------------------------------------------- figures (swimlanes)
figures = []

f = Flow(['Admin', 'Dashboard', 'Top bar'], 6)
f.n('open', 0, 0, ['Open Sentritec One', 'after signing in'], 'start')
f.n('load', 1, 1, ['Show all sites', 'every card covers the whole organisation'], 'system')
f.n('pill', 1, 2, ['Alarm indicator', 'doors on alarm, organisation-wide'], 'system')
f.n('site', 2, 0, ['Choose a site'], 'decision')
f.n('bld', 3, 0, ['Choose a building', 'optional'])
f.n('scope', 3, 1, ['Refresh every card', 'for the chosen site or building'], 'system')
f.n('follow', 4, 2, ['Indicator follows the choice', 'no alarms here → indicator clears'], 'system')
f.n('done', 5, 0, ['Filtered dashboard', 'card subtitles name the site and building'], 'ok')
f.n('leave', 5, 2, ['Open another page', 'indicator shows the whole organisation again'], 'alt')
f.e('open', 'load'); f.e('load', 'pill', via='down'); f.e('load', 'site')
f.e('site', 'bld', 'site chosen'); f.e('bld', 'scope', via='down')
f.e('scope', 'follow'); f.e('scope', 'done'); f.e('follow', 'leave', kind='alt')
figures.append(dict(id='scope', svg=f.render('Open the dashboard, choose a site and optionally a building, every card and the alarm indicator follow the choice')))

f = Flow(['Admin', 'Dashboard', 'Devices page'], 6)
f.n('card', 0, 0, ['Device card', 'total · 30-day uptime · status bar'], 'start')
f.n('hover', 1, 0, ['Point at a status colour'])
f.n('tip', 1, 1, ['List the devices', 'in that status'], 'system')
f.n('click', 2, 0, ['Click the colour'])
f.n('filt', 3, 2, ['Devices page', 'showing only that status'], 'ok')
f.n('un', 4, 0, ['Click Unassigned devices'], 'start')
f.n('unl', 5, 2, ['Devices page', 'showing only unassigned devices'], 'ok')
f.e('card', 'hover'); f.e('hover', 'tip', via='down'); f.e('hover', 'click'); f.e('click', 'filt')
f.e('un', 'unl')
figures.append(dict(id='device', svg=f.render('Device card: point at a status to list devices, click to open the Devices page filtered to that status; Unassigned devices opens the filtered Devices page')))

f = Flow(['Top bar', 'Admin', 'Dashboard', 'Door page'], 6)
f.n('pill', 0, 0, ['Alarm indicator', 'from any page'], 'start')
f.n('banner', 0, 1, ['Doors on alarm', 'red when any door is on alarm'], 'start')
f.n('chk', 1, 2, ['Any door on alarm?', 'forced open or tampered'], 'decision')
f.n('none', 2, 2, ['Calm banner + message', 'No active alarms · All doors reporting normal'], 'alt')
f.n('modal', 2, 1, ['Door alarms pop-up', 'one row per door · no video yet'])
f.n('match', 4, 2, ['Find the door'], 'system')
f.n('door', 5, 3, ['Door details page', 'or the door list if not found'], 'ok')
f.n('close', 4, 1, ['Close', 'pop-up closes, nothing changes'])
f.e('banner', 'chk'); f.e('pill', 'chk')
f.e('chk', 'modal', 'yes'); f.e('chk', 'none', 'no', kind='alt')
f.e('modal', 'match', 'open door'); f.e('match', 'door'); f.e('modal', 'close')
figures.append(dict(id='alarms', svg=f.render('Door alarms: indicator or card opens a pop-up with one row per door on alarm, or a message if none; the admin can open the door details or close')))

f = Flow(['Admin', 'Dashboard', 'Doors page'], 6)
f.n('held', 0, 0, ['Doors held open', 'amber when any door is held open'], 'start')
f.n('q', 1, 1, ['Any held open today?'], 'decision')
f.n('t', 2, 2, ['Calm banner + message', 'No doors held open · All clear right now'], 'alt')
f.n('m', 2, 0, ['Held open pop-up', 'open now · cleared earlier today'])
f.n('bar', 3, 0, ['Door status bar', 'Normal · Opened · Closed'], 'start')
f.n('tip', 3, 1, ['List the doors', 'in that status, with the reason'], 'system')
f.n('clk', 4, 0, ['Click a colour'])
f.n('all', 5, 0, ['View All'], 'start')
f.n('doors', 5, 2, ['Door list'], 'ok')
f.e('held', 'q'); f.e('q', 'm', 'yes'); f.e('q', 't', 'no', kind='alt')
f.e('bar', 'tip', via='down'); f.e('bar', 'clk'); f.e('clk', 'doors'); f.e('all', 'doors', via='down')
figures.append(dict(id='doors', svg=f.render('Held open doors open a pop-up or a message; the door status bar lists doors per status and opens the door list')))

f = Flow(['Admin', 'Dashboard', 'Event log'], 6)
f.n('card', 0, 0, ['Live Events', 'today’s count · latest 6'], 'start')
f.n('tick', 1, 1, ['New event arrives', 'added on top · oldest drops off'], 'system')
f.n('chip', 2, 0, ['Choose a filter', 'All · Denied · Granted'])
f.n('flt', 2, 1, ['Load matching events', 'six most recent for the scope and filter'], 'system')
f.n('rows', 3, 0, ['Six matching events', 'fewer if today has fewer'], 'ok')
f.n('empty', 3, 1, ['Nothing to show', '“No matching events right now.”'], 'alt')
f.n('all', 4, 0, ['View All'])
f.n('log', 4, 2, ['Event log page'], 'ok')
f.e('card', 'tick'); f.e('chip', 'flt', via='down'); f.e('tick', 'flt')
f.e('flt', 'rows'); f.e('flt', 'empty', 'none', kind='alt')
f.e('rows', 'all'); f.e('all', 'log', via='down')
figures.append(dict(id='events', svg=f.render('Live events: new events arrive, the admin filters by result, matching events or an empty message, View All opens the event log')))

f = Flow(['Admin', 'Dashboard', 'Module page'], 6)
f.n('occ', 0, 0, ['Occupancy Trends', 'entries · exits · people on site'], 'start')
f.n('range', 1, 0, ['Choose a period', 'Today · 7 days · 30 days'])
f.n('draw', 1, 1, ['Draw the chart', 'with a summary line and 4 totals'], 'system')
f.n('read', 2, 0, ['Point at the chart', 'values for that hour or day'], 'ok')
f.n('use', 4, 0, ['System Usage', '8 totals'], 'start')
f.n('tile', 5, 0, ['Click a total'])
f.n('mod', 5, 2, ['Matching page', 'e.g. Users, Doors, Schedules'], 'ok')
f.e('occ', 'range'); f.e('range', 'draw', via='down'); f.e('draw', 'read')
f.e('use', 'tile'); f.e('tile', 'mod', via='down')
figures.append(dict(id='trends', svg=f.render('Occupancy: choose a period, chart drawn, point for values; System Usage: click a total to open its page')))


# ---------------------------------------------------------------- section 1
PURPOSE = ('This document specifies the Dashboard of Sentritec One: what the User Admin sees, what each part does, '
           'and where each click leads.')
SCOPE_IN = [
    'The Dashboard page for User Admins: site and building filter, Device card, Door card (status, alarms, held-open doors), '
    'Live Events, Occupancy Trends and System Usage.',
    'The alarm indicator in the top bar.',
    'Where each link on the Dashboard leads, and what the destination page shows first.',
]
SCOPE_OUT = [
    'Dealer, distributor and Sentritec Admin dashboards.',
    'The pages the Dashboard opens (Devices, Doors, Event log, Users, Schedules and others) — specified separately.',
    'How data is delivered to the page and how often it refreshes.',
]
GLOSSARY = [
    ('User Admin', 'a customer administrator who manages the organisation in Sentritec One.'),
    ('Site', 'a group of buildings, such as a campus or branch.'),
    ('Building', 'a physical building within a site.'),
    ('Scope', 'what the Dashboard is currently showing: all sites, one site, or one building.'),
    ('Card', 'a panel on the Dashboard covering one subject, such as Device or Door.'),
    ('Filter', 'a control that narrows what is shown, such as the site list or the Denied button.'),
    ('Pop-up', 'a window that opens over the Dashboard and closes without leaving the page.'),
    ('Tooltip', 'a small label that appears while pointing at an item.'),
    ('On alarm', 'a door forced open or tampered with, and not yet cleared.'),
    ('Held open', 'a door left open longer than its 60-second limit.'),
    ('Uptime', 'the share of time devices were online.'),
    ('CCTV', 'security cameras linked to doors. Not implemented yet.'),
    ('Unassigned device', 'a device in stock that is not yet installed at a door.'),
    ('Occupancy', 'the number of people on site at a point in time.'),
    ('KIV', 'keep in view — a point still to be confirmed.'),
]

# ---------------------------------------------------------------- section 2
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. The Dashboard is the first '
               'page a User Admin sees after signing in.')
ROLES = [
    ('User Admin', 'Monitors the organisation, narrows the view to a site or building, reviews door alarms, and '
                   'opens the relevant page to act. Every User Admin sees every card on the Dashboard.'),
]
CONSTRAINTS = [
    'Available in Sentritec One on the web.',
    'The finest scope is a building. Floors and individual doors cannot be chosen.',
    'Light theme only.',
    'CCTV is not implemented yet. All video in the alarm and held-open pop-ups is hidden in this release; each pop-up shows the door details only.',
    'Screenshots in this document are from the current build, with the top bar simplified.',
]

# ---------------------------------------------------------------- section 3.1 / 3.2
MODULE_ONE_LINE = 'An at-a-glance view of devices, doors, alarms, access activity and occupancy for the chosen scope.'
MODULE_PURPOSE = ('To give the User Admin an at-a-glance view of devices, doors, alarms and access activity — for '
                  'the organisation, a site or a building — and lead them straight to the page where they can act.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('User Admin', 'View', 'Every card, tooltip and pop-up.'),
    ('User Admin', 'Filter', 'Site, building, event result and chart period.'),
    ('User Admin', 'Open', 'Devices, Doors, door details, Event log and each System Usage page.'),
    ('User Admin', 'Receive alert \u2014 doors on alarm', _ul(['When: a door is forced open or tampered with',
                                                            'Top bar: alarm indicator (red)',
                                                            'Door card: \u201cdoors on alarm\u201d banner (red)'])),
    ('User Admin', 'Receive alert \u2014 doors held open', _ul(['When: a door stays open past its limit',
                                                              'Door card: \u201cdoors held open\u201d banner (amber)',
                                                              'Top bar: not shown'])),
]

# ---------------------------------------------------------------- 3.3 flows
FLOWS = {
 'scope': dict(fid='FR-01', name='Open the Dashboard and choose a scope',
    claim='One site and building filter controls every card and the alarm indicator. The choice is not kept: reopening the Dashboard starts at All sites.',
    trigger='Admin opens Sentritec One, or changes the site or building filter.',
    pre=['Admin is signed in as a User Admin.'],
    steps=['The Dashboard opens showing <b>All sites</b>.',
           'The top bar shows how many doors are on alarm across the organisation.',
           'Admin chooses a site. The building list then shows that site’s buildings.',
           'Admin may choose a building. “All buildings” returns to the whole site.',
           'Every card refreshes for the new scope, and any colour filter on a card is cleared.',
           'The alarm indicator changes to the number of doors on alarm in this scope.'],
    post='Every card and the alarm indicator reflect the chosen site or building, and card subtitles name it.',
    alt=[f'Admin switches to another site {B} the building list shows that site\u2019s buildings, with All buildings selected.',
         f'Admin opens another page {B} the indicator counts the whole organisation again.',
         f'Admin reloads or returns to the Dashboard {B} it starts again at All sites.']),
 'device': dict(fid='FR-02', name='Review device status',
    claim='Each status colour and the Unassigned devices row open the Devices page already filtered.',
    trigger='Admin points at or clicks part of the Device card.',
    pre=['The Dashboard is open.'],
    steps=['Admin reads the total number of devices, the 30-day uptime and how many are online.',
           'Pointing at a day in the uptime chart shows that day’s uptime.',
           'Pointing at a status colour lists the devices in that status.',
           'Clicking a status colour opens the Devices page showing only that status.',
           '“Unassigned devices” opens the Devices page showing only unassigned devices. “View All” opens the full list.'],
    post='The Devices page is open with the matching filter.',
    alt=[f'No device is offline in the scope {B} the status bar is fully green.']),
 'alarms': dict(fid='FR-03', name='Review door alarms',
    claim='The Door card and the top-bar indicator open the same pop-up, listing every door still on alarm. The pop-up is for viewing only; it does not clear an alarm.',
    trigger='Admin clicks “doors on alarm” on the Door card, or the alarm indicator in the top bar.',
    pre=['At least one door is forced open or tampered with and not yet cleared.'],
    steps=['The Door card shows “N doors on alarm” in red.',
           'Admin clicks it, or the alarm indicator.',
           'A pop-up lists each door on alarm with its building, the alarm type and when it started.',
           'Admin opens a door from its row to see the door details page.'],
    post='The door details page is open for the chosen door.',
    alt=[f'No door is on alarm in the scope {B} the banner reads “No active alarms · All doors reporting normal” in its calm style; clicking it shows the message “No active alarms right now.”',
         f'Admin clicks the indicator on any other page {B} the Door alarms pop-up opens on that page, covering all sites. Closing it leaves the admin where they were.',
         f'The door cannot be found {B} the door list opens instead.',
         f'Admin clicks Close, × or presses Esc {B} the pop-up closes and nothing else changes.']),
 'doors': dict(fid='FR-04', name='Review door status and held-open doors',
    claim='Opened covers doors unlocked on schedule as well as forced doors, so it does not mean trouble on its own. Held-open doors have their own pop-up.',
    trigger='Admin points at or clicks part of the Door card, or clicks “doors held open”.',
    pre=['The Dashboard is open.'],
    steps=['Admin reads the total number of doors, how many are normal, today’s door activity and how many doors have a sensor.',
           'Pointing at Opened or Closed lists those doors and the reason.',
           'Clicking a status colour or “View All” opens the door list.',
           'Clicking “doors held open” opens a pop-up with every held-open event today: doors still open are marked Active; earlier ones show how long they were open.'],
    post='The door list is open, or the held-open pop-up is showing.',
    alt=[f'No door is held open now {B} the banner reads “No doors held open · All clear right now” in its calm style. Clicking it still lists any held-open events earlier today.',
         f'No held-open event at all today in the scope {B} clicking the banner shows the message “No held open events today at this site.”']),
 'events': dict(fid='FR-05', name='Monitor live events',
    claim='Live Events shows six events at a time \u2014 the six most recent that match the site, building and result filter. Choosing Denied or Granted reloads the list, it does not just hide rows.',
    trigger='The Dashboard is open (events arrive by themselves), or the admin chooses a result filter.',
    pre=['The Dashboard is open.'],
    steps=['Admin sees today’s event count and the six latest events in the scope: result, time, door, person and how they identified themselves.',
           'A new matching event appears at the top and the sixth row drops off the bottom.',
           'Admin chooses Denied or Granted. The card shows the six most recent events of that result.',
           'Choosing All shows the six most recent events of any result.',
           '“View All” opens the Event log page.'],
    post='The Event log page is open.',
    alt=[f'Fewer than six matching events exist today {B} show those; do not pad the list.',
         f'No matching event at all {B} “No matching events right now.”']),
 'trends': dict(fid='FR-06', name='Review occupancy and system totals',
    claim='Occupancy shows people coming and going over the chosen period. System Usage totals are shortcuts to the page behind each number.',
    trigger='Admin chooses a period, points at the chart, or clicks a System Usage total.',
    pre=['The Dashboard is open.'],
    steps=['Admin reads today\u2019s chart with its summary line and four totals.',
           'Admin switches to 7 days or 30 days. The period stays selected when the scope changes.',
           'Pointing at the chart shows the values for that hour or day.',
           'Admin clicks a System Usage total to open its page.'],
    post='The chosen page is open.',
    alt=[f'A site or building is chosen {B} chart, summary and totals cover that scope only.']),
}

UI_DIR = 'ui'
UI = {
 'scope': [('d1.webp', 'Dashboard filtered to KL HQ › Tower B', 'wide')],
 'device': [('d2.webp', 'Device card, pointing at Offline', '')],
 'alarms': [('d3a.webp', 'Door alarms pop-up (prototype). The video on the left of each row is hidden in this release', 'wide')],
 'doors': [('d4a.webp', 'Door card, pointing at Opened', 'wide'),
           ('d4b.webp', 'Held open pop-up (prototype). The video on the left of each row is hidden in this release', 'wide')],
 'events': [('d5a.webp', 'Live Events at All sites', ''),
            ('d5b.webp', 'Live Events shortly after choosing a building', '')],
 'trends': [('d6a.webp', 'Occupancy Trends, 7 days', 'wide'),
            ('d6b.webp', 'System Usage', 'wide')],
}
FIG = [0]
def shot(file, caption, cls=''):
    FIG[0] += 1
    import re as _re
    caption = _re.sub(r'\{BR:([^}]+)\}', lambda m: f"BR-{[r[1] for r in RULES].index(m.group(1)) + 1:02d}", caption)
    return (f'<figure class="shot {cls}"><a href="{UI_DIR}/{file}" target="_blank" rel="noopener">'
            f'<img src="{UI_DIR}/{file}" alt="{esc(caption)}" loading="lazy"></a>'
            f'<figcaption><b>Figure {FIG[0]}</b> — {esc(caption)}</figcaption></figure>')

# ---------------------------------------------------------------- 3.4 data model
DM_FOR = {'scope': ['Dashboard filter'], 'device': ['Device summary'],
          'alarms': ['Door alarm'], 'doors': ['Door summary'],
          'events': ['Live event'], 'trends': ['Occupancy trend', 'System usage']}
DATA_NOTE = ('The Dashboard stores nothing. The tables below list the information each card shows. '
             'The underlying records (devices, doors, events, sites, buildings) belong to their own modules.')
DATA_MODEL = [
 ('Dashboard filter', 'Chosen by the admin; not saved.', [
    ('Site', 'Choice', 'No', 'All sites', 'One site, or All sites.'),
    ('Building', 'Choice', 'No', 'All buildings', 'Lists only the buildings of the chosen site. Available once a site is chosen. Resets to All buildings when the site changes.'),
 ]),
 ('Device summary', 'One per scope.', [
    ('Total devices', 'Number', 'Yes', '—', 'All devices in the scope.'),
    ('Online', 'Number', 'Yes', '—', 'Total minus Offline minus Degraded.'),
    ('Offline', 'Number', 'Yes', '0', 'Devices not reachable. Tooltip lists them by name.'),
    ('Degraded', 'Number', 'Yes', '0', 'Reachable but not working fully.'),
    ('Unassigned devices', 'Number', 'Yes', '0', 'Devices in stock. Belong to no site, so shown at All sites only.'),
    ('30-day uptime', 'Percentage', 'Yes', '—', 'One decimal place.'),
    ('Daily uptime', 'List of 30 percentages', 'Yes', '100%', 'Red below 98% · amber below 99.8% · grey otherwise.'),
 ]),
 ('Door summary', 'One per scope.', [
    ('Total doors', 'Number', 'Yes', '—', 'Normal + Opened + Closed.'),
    ('Normal', 'Number', 'Yes', '0', 'Locked and as expected.'),
    ('Opened', 'Number', 'Yes', '0', 'Open now, whether on schedule or forced.'),
    ('Closed', 'Number', 'Yes', '0', 'In lockdown.'),
    ('Door activity today', 'Number', 'Yes', '0', 'Shown as “N events”.'),
    ('Doors with sensor', 'Number', 'Yes', '—', 'Only these can report forced-open, held-open or tamper alarms.'),
 ]),
 ('Door alarm', 'One per alarm today.', [
    ('Door', 'Link to door', 'Yes', '—', 'Opens the door details page.'),
    ('Site and building', 'Text', 'Yes', '—', ''),
    ('Type', 'Choice', 'Yes', '—', 'Forced open · Tamper · Held open.'),
    ('Started at', 'Time', 'Yes', '—', ''),
    ('Active', 'Yes / No', 'Yes', 'No', 'Only active forced-open and tamper alarms appear in the Door alarms pop-up.'),
    ('Duration', 'Minutes and seconds', 'No', '—', 'Held open only, once cleared.'),
    ('Video', 'Camera recording', 'No', '—', 'Not in this release \u2014 CCTV is not implemented yet. Hidden.'),
 ]),
 ('Live event', 'Six shown, the most recent that match the scope and filter.', [
    ('Time', 'Time', 'Yes', '—', ''),
    ('Door', 'Text', 'Yes', '—', ''),
    ('Person', 'Text', 'Yes', '—', '“Unknown card” when the card is not registered.'),
    ('Result', 'Choice', 'Yes', '—', 'Granted · Denied.'),
    ('Method', 'Choice', 'Yes', '—', 'Card · QR + PIN · QR + PIN + Face · Temporary key · Admin console.'),
    ('Site and building', 'Text', 'Yes', '—', 'Used by the Dashboard filter.'),
 ]),
 ('Occupancy trend', 'One per period and scope.', [
    ('Period', 'Choice', 'Yes', 'Today', 'Today (by hour) · 7 days · 30 days (by day).'),
    ('Entries, exits, people on site', 'List of numbers', 'Yes', '—', 'One value per hour or day.'),
    ('Typical day', 'List of numbers', 'No', '—', 'Today only, drawn as a dashed line.'),
    ('Summary', 'Text', 'Yes', '—', 'One sentence on the busiest time and anything unusual.'),
    ('Totals', 'Four figures', 'Yes', '—', 'Today: total users · on site now · off site now · peak occupancy.'),
 ]),
 ('System usage', 'Eight totals per scope.', [
    ('Total', 'Number', 'Yes', '0', 'Users · User groups · Doors · Access levels · Devices · Temporary keys · Door schedules · Door exceptions.'),
    ('Opens', 'Page', 'Yes', '—', 'Doors and Access levels open the Access page; User groups opens the Groups tab of Users; Door exceptions opens the Exceptions tab of Schedules.'),
 ]),
]

# ---------------------------------------------------------------- 3.5 rules
RULES = [
 ('FR-01', 'Scope not remembered', 'Reloading, or returning from another page, shows All sites again.'),
 ('FR-01', 'Alarm indicator scope', 'On the Dashboard the indicator counts doors in the chosen scope; on other pages it counts the whole organisation. ' + KIV('Confirm this is intended')),
 ('FR-01', 'Dismissing the indicator', 'Hides it for the rest of the browser session. Alarms stay visible on the Dashboard.'),
 ('FR-02', 'Spare devices', KIV('Unassigned devices in stock are counted as Offline, so All sites shows 18 of 26 online while the tooltip lists 5 items') + '<div class="cell-note">Stock is not an outage. Leave it out of the status bar, or show it in its own grey colour.</div>'),
 ('FR-02', 'Degraded devices', 'Clicking Degraded shows a message only; no page opens. ' + KIV('Add a Devices page filter for Degraded')),
 ('FR-03', 'Viewing an alarm', 'Opening, enlarging or closing the pop-up does not acknowledge, silence or clear an alarm.'),
 ('FR-03', 'Alarm pop-up from other pages', 'The top-bar indicator opens the same Door alarms pop-up on whichever page the admin is on, without leaving it. Opening a door works the same as on the Dashboard. ' + KIV('The prototype currently jumps to the Dashboard first; to be changed in development')),
 ('FR-03', 'CCTV video', 'Hidden until CCTV is implemented: no video, no enlarge, no live or replay labels. Rows keep the door, building, alarm type, time and the link to the door.'),
 ('FR-03', 'Tamper alarms', 'Shown in the pop-up only while active.'),
 ('FR-04', 'Opened doors', KIV('Doors unlocked on schedule and doors forced open share one colour')),
 ('FR-04', 'Status colour click', KIV('The message says the door list is filtered, but the full door list opens')),
 ('FR-04', 'Calm banners', 'Both banners stay on the card when nothing is wrong, in a calm grey style: “No active alarms · All doors reporting normal” and “No doors held open · All clear right now”. They are never hidden, so the admin can see the check was made.'),
 ('FR-04', 'Held-open count', 'The card counts doors held open now; the pop-up lists every held-open event today.'),
 ('FR-04', 'Held-open alert', 'Shown only as the amber banner on the Door card. It does not appear in the top-bar alarm indicator, so an admin on another page is not told. ' + KIV('Decide whether held-open doors should also show in the top bar, e.g. in amber with their own count')),
 ('FR-04', 'Door actions', 'Doors cannot be unlocked from the Dashboard.'),
 ('FR-05', 'Result names', 'Events and filters use the same words: Granted and Denied. Held-open doors are not access events; they appear on the Door card.'),
 ('FR-05', 'Building chosen', KIV('New events do not appear when a building is chosen, and the list empties within a minute')),
 ('FR-05', 'Six at a time', 'The card shows the six most recent events matching the scope and the chosen result. Changing the scope or the filter reloads the list; it does not hide rows from the previous list.'),
 ('FR-05', 'How far back', 'The filter looks back as far as needed within today. ' + KIV('Confirm whether it may go beyond today, and any maximum')),
 ('FR-05', 'Today’s count', 'Does not increase as new events arrive. ' + KIV('Keep it in step with the list')),
 ('FR-06', 'Site and building charts', KIV('Currently the organisation chart scaled to the site’s share, not the site’s own figures')),
 ('FR-06', 'Chart below zero', KIV('The 7-day people-on-site line dips below zero between two empty days')),
 ('FR-06', 'Peak figures', KIV('The 7-day chart labels the peak 16; the summary and totals say 17')),
 ('FR-06', '30-day average', KIV('Always divides by 22 working days')),
 ('FR-06', 'Occupancy definition', KIV('Define it: entries minus exits, or each person’s last entry or exit')),
 ('FR-06', 'System Usage totals', 'Show the same numbers as the pages they open.'),
]

LEGEND = [('step', 'Admin action'), ('decision', 'Check'), ('system', 'Dashboard response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Warning')]

FOOTER = 'Software Requirement Specification — Dashboard, Sentritec One. Draft 0.2, 17 September 2026.'

# ================================================================ PAGE
CSS += """
.sw.stop{border-style:solid}
.doc-code{font-family:"IBM Plex Mono",monospace;font-size:12.5px;color:var(--chrome);margin-bottom:10px}
.doc-kind{margin-top:10px;font-size:17px;color:var(--muted);font-weight:500}
.meta{margin-top:24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));border:1px solid var(--rule);border-radius:10px;background:var(--surface);overflow:hidden}
.masthead h1{text-align:center}
.meta-line{margin:14px 0 0;font-size:13px;color:var(--muted);text-align:center;font-style:italic}
.meta div{padding:10px 14px;border-right:1px solid var(--rule)}
.meta div:last-child{border-right:0}
.meta dt{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.meta dd{margin:2px 0 0;font-weight:600;font-size:14px}
.status{display:inline-block;background:#FDF2E6;color:var(--conflict-ink);border-radius:999px;padding:0 9px;font-size:12.5px}
section.sec{padding:76px 56px 64px;animation:rise .5s cubic-bezier(.2,.7,.3,1) both}
/* A flow-block opening its own sheet drops the in-flow divider. */
section.flow-sheet>.flow-block{margin-top:0;padding-top:0;border-top:0}
section.sec>h2{font-size:26px;padding-bottom:10px;border-bottom:2px solid var(--chrome)}
.sec h3{font-size:18px;font-weight:650;margin:30px 0 10px}
.sec h4{font-size:15.5px;font-weight:650;margin:26px 0 8px;font-family:Archivo,sans-serif}
.num{font-family:"IBM Plex Mono",monospace;color:var(--chrome-soft);font-weight:500;margin-right:8px}
.sec p.body{max-width:76ch;color:var(--ink-soft)}
.sec p.hint{max-width:76ch;color:var(--muted);font-size:13.5px;margin-bottom:10px}
.sec ul.body{margin:0;padding-left:20px;max-width:80ch;color:var(--ink-soft)}
.sec ul.body li+li{margin-top:4px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.box{background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:14px 16px}
.box b.t{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}
.box.in b.t{color:var(--ok-ink)}.box.out b.t{color:var(--blocker-ink)}
.box ul{margin:0;padding-left:18px;font-size:14px;color:var(--ink-soft)}
.box li+li{margin-top:4px}
@media (max-width:760px){.two{grid-template-columns:1fr}}
.module{margin-top:26px;padding:20px 22px;background:#EDEEF4;border-radius:12px}
.module h3{margin:0 0 4px}
.flow-block{margin-top:34px;padding-top:6px;border-top:1px dashed var(--rule-strong)}
.flow-block h4 .fid{font-family:"IBM Plex Mono",monospace;font-size:12px;color:#fff;background:var(--chrome);border-radius:4px;padding:2px 7px;margin-right:9px;vertical-align:2px}
table.flow{table-layout:fixed}table.flow thead th:first-child{width:170px}
table.br td:first-child{width:76px;white-space:nowrap;font-family:"IBM Plex Mono",monospace;font-size:12px}table.br td:nth-child(2){width:24%;font-weight:600;color:var(--ink)}
figure.fig{padding-top:14px}
figure.fig figcaption{margin-top:8px;font-size:12.8px;color:var(--muted);overflow:visible}
figure.fig figcaption b{color:var(--ink-soft)}
.entity{margin-top:20px}
.entity h4{margin:0 0 2px}
.entity p{font-size:12.8px;color:var(--muted);margin-bottom:6px}
table.dm td:first-child{font-weight:600;color:var(--ink)}
table.dm td:nth-child(2),table.dm td:nth-child(3),table.dm td:nth-child(4){white-space:nowrap}
tr.kiv td{background:#FFF3B0}
.ui-label{margin-top:18px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;color:var(--muted)}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:8px}
figure.shot{margin:0;animation:none;padding:0}
figure.shot.wide{grid-column:1/-1}
.sec>figure.shot{margin-top:16px}
figure.shot img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow);background:#fff;transition:transform .2s}
figure.shot a:hover img{transform:translateY(-2px)}
figure.shot figcaption{margin-top:7px;font-size:12.8px;color:var(--muted)}
figure.shot figcaption b{color:var(--ink-soft)}
@media (max-width:760px){.shots{grid-template-columns:1fr}}
.toc a .k{letter-spacing:.04em}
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

def table(headers, rows, cls='sub'):
    def row(r):
        kiv = any('kiv-tag' in c for c in r)
        cls_ = ' class="kiv"' if kiv else ''
        return f'<tr{cls_}><td>' + '</td><td>'.join(r) + '</td></tr>'
    return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join(row(r) for r in rows) + '</tbody></table>')

def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

TOC = [('s1', '1', 'Introduction'), ('s2', '2', 'System Overview'), ('s3', '3', 'Module Specification'),
       ('flows', '3.3', 'Key Flows')]

parts = ['<!doctype html><html lang="en"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width,initial-scale=1">'
         f'<title>{DOC_TITLE}</title></head><body>',
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">',
         f'<style>{CSS}</style>', glossary_widget(GLOSSARY), '<div class="wrap">']

meta = f'Prepared (by {PREPARED_BY}) {PREPARED_DATE}; Last Updated {LAST_UPDATED}'
parts.append(f'''<header class="masthead">
  <h1>{DOC_CODE}</h1>
  <p class="meta-line">{meta}</p>
  <nav class="toc" aria-label="Table of Contents"><div class="toc-title">Table of Contents</div>''' +
  ''.join(f'<a href="#{a}"{" class=\"sub\"" if "." in n else ""}><span class="k">{n}</span>{esc(t)}</a>' for a, n, t in TOC) + '</nav></header>')

# 1 Introduction
parts.append(f'''<section class="sec" id="s1"><h2><span class="num">1</span>Introduction</h2>
<h3><span class="num">1.1</span>Purpose</h3><p class="body">{PURPOSE}</p>
<h3><span class="num">1.2</span>Scope</h3>
{ul(SCOPE_IN).replace("<ul>", "<ul class=\"body\">", 1)}
</section>''')

# 2 System overview
parts.append(f'''<section class="sec" id="s2"><h2><span class="num">2</span>System Overview</h2>
<h3><span class="num">2.1</span>Product Perspective</h3><p class="body">{PERSPECTIVE}</p>
{shot('full.webp', 'Dashboard showing All sites', 'wide')}
<h3><span class="num">2.2</span>User Roles</h3>
<p class="hint">Every role that interacts with this module and what it does here.</p>
{table(['Role', 'Primary responsibilities'], ROLES)}
<h3><span class="num">2.3</span>Assumptions &amp; Constraints</h3>
<ul class="body">{''.join(li(x) for x in CONSTRAINTS)}</ul>
</section>''')

# 3 Module specification
legend = ''.join(f'<span><i class="sw {k}"></i>{esc(v)}</span>' for k, v in LEGEND)
legend += ''
parts.append(f'''<section class="sec" id="s3"><h2><span class="num">3</span>Module Specification</h2>
<div class="module"><h3>Dashboard</h3><p class="body">{MODULE_ONE_LINE}</p></div>
<h3><span class="num">3.1</span>Purpose</h3><p class="body">{MODULE_PURPOSE}</p>
<h3><span class="num">3.2</span>Actors</h3>
{table(['Role', 'Interaction', 'Where'], ACTORS)}
<h3 id="flows"><span class="num">3.3</span>Key Flows</h3>
<p class="hint">The six actions a User Admin performs on the Dashboard, FR-01 to FR-06. Each action shows the steps as a flow diagram, followed by its details and the screens involved.</p>

<div class="legend" style="margin-top:6px">{legend}</div>''')

for i, fg in enumerate(figures):
    fl = FLOWS[fg['id']]
    rows = [('Actor', 'User Admin'), ('Surface', 'Web'), ('Trigger', fl['trigger']),
            ('Preconditions', ul(fl['pre'])), ('Main steps', ol(fl['steps'])),
            ('Postcondition', fl['post']), ('Alternate paths', ul(fl['alt']))]
    body = ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in rows)
    FIG[0] += 1; fignum = FIG[0]
    shots = ''.join(shot(*u) for u in UI.get(fg['id'], []))
    ents = ''.join(
        f'<div class="entity"><h4>{esc(nm)}</h4><p>{note}</p><div style="overflow-x:auto">'
        + table(['Field', 'Type', 'Required', 'Default', 'Rules'], rws, 'sub dm') + '</div></div>'
        for nm, note, rws in DATA_MODEL if nm in DM_FOR.get(fg['id'], []))
    brs = [(f'BR-{n:02d}', esc(case), beh) for n, (fid, case, beh) in enumerate(RULES, 1) if fid == fl['fid']]
    rules_html = ('<div style="overflow-x:auto">' + table(['ID', 'Rule', 'Behaviour'], brs, 'sub br') + '</div>') if brs else ''
    parts.append(f'''<div class="flow-block" id="{fg['id']}">
<h4 id="{fl['fid'].lower()}"><span class="fid">{fl['fid']}</span>{esc(fl['name'])}</h4>
<p class="claim">{esc(fl['claim'])}</p>
<div style="margin-top:12px;overflow-x:auto"><table class="spec flow"><thead><tr><th>Field</th><th>Details</th></tr></thead><tbody>{body}</tbody></table></div>
<figure class="fig" style="animation-delay:{0.04*i:.2f}s"><div class="canvas">{fg['svg']}</div>
<figcaption><b>Figure {fignum}</b> — {esc(fl['name'])} \u2014 flow</figcaption></figure>
<p class="ui-label">SCREENS</p><div class="shots">{shots}</div>
</div>''')

parts.append('</section>')
parts.append('</div>')

# Scroll page badge - shows 'Page N' near the scrollbar while scrolling.
parts.append('''<div class="page-badge" id="page-badge" aria-hidden="true">Page 1</div>
<style>
.page-badge{position:fixed;right:28px;top:50%;transform:translateY(-50%);background:rgba(25,25,25,.85);color:#fff;font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.04em;padding:6px 13px;border-radius:999px;opacity:0;transition:opacity .18s;pointer-events:none;z-index:70}
.page-badge.on{opacity:1}
@media print{.page-badge{display:none}}
</style>
<script>
(function(){var sheets=Array.prototype.slice.call(document.querySelectorAll('.masthead,section.sec'));
if(!sheets.length)return;var badge=document.getElementById('page-badge'),t;
addEventListener('scroll',function(){var mid=innerHeight/2,idx=-1;
for(var i=0;i<sheets.length;i++){var r=sheets[i].getBoundingClientRect();if(r.top<=mid&&r.bottom>=mid){idx=i;break}}
if(idx<0){idx=(sheets[0].getBoundingClientRect().top>mid)?0:sheets.length-1}
badge.textContent='Page '+(idx+1);badge.classList.add('on');
clearTimeout(t);t=setTimeout(function(){badge.classList.remove('on')},900)},{passive:true});
})();
</script>''')

# Figure lightbox - figures enlarge in-page (data: URLs can't be navigated to).
parts.append('''<div class="lightbox" id="lightbox" hidden><img alt=""></div>
<style>
.lightbox{position:fixed;inset:0;z-index:80;background:rgba(20,19,17,.85);display:flex;align-items:center;justify-content:center;padding:28px;cursor:zoom-out}
.lightbox[hidden]{display:none}
.lightbox img{max-width:96%;max-height:96%;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);background:#fff}
figure a{cursor:zoom-in}
figure.fig .canvas{cursor:zoom-in}
.lightbox .lb-svg{width:min(96vw,1500px);height:auto;max-height:94vh;background:#fff;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);padding:18px;box-sizing:border-box}
@media print{.lightbox{display:none}}
</style>
<script>
(function(){var lb=document.getElementById('lightbox'),im=lb.querySelector('img');
function show(){lb.hidden=false;document.body.style.overflow='hidden';try{parent.postMessage({sentritecLightbox:true},'*')}catch(err){}}
document.addEventListener('click',function(e){
var a=e.target.closest('figure a');
if(a){e.preventDefault();var img=a.querySelector('img');if(!img)return;im.src=img.src;im.alt=img.alt||'';im.style.display='';show();return}
var cv=e.target.closest('figure.fig .canvas');
if(cv){var svg=cv.querySelector('svg');if(!svg)return;var cl=svg.cloneNode(true);cl.setAttribute('class','lb-svg');im.style.display='none';lb.appendChild(cl);show()}
});
function close(){lb.hidden=true;im.removeAttribute('src');im.style.display='';var cl=lb.querySelector('.lb-svg');if(cl)cl.remove();document.body.style.overflow='';try{parent.postMessage({sentritecLightbox:false},'*')}catch(err){}}
lb.addEventListener('click',close);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)close()});
})();
</script>''')

# Compact sticky contents bar - slides in once the masthead TOC scrolls away.
parts.append('''<div class="toc-bar" id="toc-bar"><div class="in"><span class="lbl">Contents</span><span class="tb-item"><a href="#s1"><span class="k">1</span>Introduction</a><span class="tb-menu"><a href="#n1-1"><span class="k">1.1</span>Purpose</a><a href="#n1-2"><span class="k">1.2</span>Scope</a></span></span><span class="tb-item"><a href="#s2"><span class="k">2</span>System Overview</a><span class="tb-menu"><a href="#n2-1"><span class="k">2.1</span>Product Perspective</a><a href="#n2-2"><span class="k">2.2</span>User Roles</a><a href="#n2-3"><span class="k">2.3</span>Assumptions &amp; Constraints</a></span></span><span class="tb-item"><a href="#s3"><span class="k">3</span>Module Specification</a><span class="tb-menu"><a href="#n3-1"><span class="k">3.1</span>Purpose</a><a href="#n3-2"><span class="k">3.2</span>Actors</a><a href="#flows"><span class="k">3.3</span>Key Flows</a></span></span><span class="tb-item"><a href="#flows"><span class="k">3.3</span>Key Flows</a><span class="tb-menu"><a href="#fr-01"><span class="k">FR-01</span>Open the Dashboard and choose a scope</a><a href="#fr-02"><span class="k">FR-02</span>Review device status</a><a href="#fr-03"><span class="k">FR-03</span>Review door alarms</a><a href="#fr-04"><span class="k">FR-04</span>Review door status and held-open doors</a><a href="#fr-05"><span class="k">FR-05</span>Monitor live events</a><a href="#fr-06"><span class="k">FR-06</span>Review occupancy and system totals</a></span></span></div></div>
<style>
.toc-bar{position:fixed;top:0;left:0;right:0;z-index:50;background:rgba(255,255,255,.97);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);border:1px solid var(--rule);border-top:0;border-radius:0 0 12px 12px;box-shadow:0 6px 20px rgba(25,25,25,.08);transform:translateY(calc(-100% - 4px));visibility:hidden;transition:transform .18s ease,visibility .18s}
.toc-bar .in{max-width:794px;margin:0 auto;display:flex;gap:20px;align-items:center;height:40px;padding:0 20px;white-space:nowrap}
.toc-bar .tb-item{position:relative;display:inline-flex;align-items:center;height:38px}
.toc-bar .tb-menu{position:absolute;top:calc(100% + 5px);left:-10px;display:none;flex-direction:column;min-width:260px;background:#fff;border:1px solid var(--rule);border-radius:10px;box-shadow:0 14px 30px rgba(0,0,0,.14);padding:6px;z-index:51}
.toc-bar .tb-item::after{content:"";position:absolute;left:0;right:0;top:100%;height:8px}
.toc-bar .tb-item:hover .tb-menu{display:flex}
.toc-bar .tb-menu a{padding:7px 10px;border-radius:5px}
.toc-bar .tb-menu a:hover{background:var(--surface-sunk)}
.toc-bar .tb-menu .k{min-width:40px}
.toc-bar a{text-decoration:none;color:var(--ink-soft);font-size:12.5px;display:inline-flex;gap:6px;align-items:baseline;flex:none}
.toc-bar a:hover{color:var(--chrome);text-shadow:0 0 .6px currentColor,0 0 .6px currentColor}
.toc-bar .k{font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--chrome)}
.toc-bar .lbl{font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);flex:none}
body.tocbar-on .toc-bar{transform:translateY(0);visibility:visible}
body.tocbar-on .gloss-fab{top:50px}
.gloss-fab{transition:top .18s ease}
@media print{.toc-bar{display:none}
@page{size:A4;margin:16mm 14mm;@top-right{content:"Page " counter(page);font-family:"IBM Plex Mono",monospace;font-size:10px;color:#6E6B66}@top-left{content:"Confidential";font-family:"IBM Plex Mono",monospace;font-size:10px;letter-spacing:.08em;color:#6E6B66}}
body{background:#fff}
.wrap{margin:0;max-width:none;gap:0}
.masthead,section.sec{border:0;border-radius:0;box-shadow:none;min-height:0;padding:0 0 24px}
.masthead::after,section.sec::after,.masthead::before,section.sec::before{display:none}
section.sec{break-before:page}}
</style>
<script>
(function(){var t=document.querySelector('nav.toc');if(!t)return;new IntersectionObserver(function(e){var r=e[0];var on=!r.isIntersecting&&r.boundingClientRect.top<0;document.body.classList.toggle('tocbar-on',on);try{parent.postMessage({sentritecTocbar:on},'*')}catch(err){}},{threshold:0}).observe(t)})();
</script>''')


def _expand_toc(html):
    """Give every numbered h3 an anchor id and rebuild the masthead TOC
    with sections AND their subsections."""
    import re as _re
    def _add_id(m):
        attrs, num, label = m.group(1), m.group(2), m.group(3)
        if 'id=' not in attrs:
            attrs += ' id="n%s"' % num.replace('.', '-')
        return '<h3%s><span class="num">%s</span>%s</h3>' % (attrs, num, label)
    html = _re.sub(r'<h3([^>]*)><span class="num">([0-9.]+)</span>(.*?)</h3>', _add_id, html)
    heads = []
    for m in _re.finditer(r'<section class="sec" id="(s\d)"><h2><span class="num">(\d)</span>([^<]+)</h2>', html):
        heads.append((m.group(1), m.group(2), m.group(3)))
    subs = []
    for m in _re.finditer(r'<h3([^>]*)><span class="num">([0-9.]+)</span>(.*?)</h3>', html):
        idm = _re.search(r'id="([^"]+)"', m.group(1))
        label = _re.sub(r'<[^>]+>', '', m.group(3)).strip()
        subs.append((idm.group(1), m.group(2), label))
    rows = []
    for sid, num, label in heads:
        rows.append('<a href="#%s"><span class="k">%s</span>%s</a>' % (sid, num, label.strip()))
        for hid, hnum, hlabel in subs:
            if hnum.split('.')[0] == num:
                rows.append('<a href="#%s" class="sub"><span class="k">%s</span>%s</a>' % (hid, hnum, hlabel))
    flows = _re.findall(r'<h4 id="(fr-\d+)"><span class="fid">(FR-\d+)</span>(.*?)</h4>', html)
    flow_rows = ''.join('<a href="#%s" class="sub2"><span class="k">%s</span>%s</a>'
                        % (i, c, _re.sub(r'<[^>]+>', '', n).strip()) for i, c, n in flows)
    nav = ('<nav class="toc" aria-label="Table of Contents">'
           '<div class="toc-title">Table of Contents</div>' + ''.join(rows) + '</nav>')
    key = '<span class="k">3.3</span>Key Flows</a>'
    if flow_rows and key in nav:
        nav = nav.replace(key, key + flow_rows, 1)
    return _re.sub(r'<nav class="toc".*?</nav>', nav, html, count=1, flags=_re.S)

def _one_card(html):
    """Wrap each flow's canvas + legend (below) into a single card."""
    import re as _re
    pw = _re.compile(r'(<div class="legend"[^>]*>.*?</div>)\s*(<figure class="fig"[^>]*>)\s*(<div class="canvas">)', _re.S)
    held = []
    def _w(m):
        held.append(m.group(1))
        return m.group(2) + '<div class="flow-card">' + m.group(3)
    html = pw.sub(_w, html)
    pc = _re.compile(r'(</svg></div>)\s*(<figcaption>)')
    def _c(m):
        legend = held.pop(0) if held else ''
        return m.group(1) + legend + '</div>' + m.group(2)
    return pc.sub(_c, html)

def _diagram_first(html):
    """Each flow shows its diagram (with legend) before the field table."""
    import re as _re
    pat = _re.compile(r'(<div style="margin-top:12px;overflow-x:auto"><table class="spec flow">.*?</table>\s*</div>)\s*(<div class="legend".*?</div>)\s*(<figure class="fig".*?</figure>)', _re.S)
    return pat.sub(lambda m: m.group(2) + m.group(3) + m.group(1), html)

def _move_legend(html):
    """The flow legend repeats above each diagram instead of sitting
    once under the 3.3 heading."""
    import re as _re
    m = _re.search(r'<div class="legend"[^>]*>.*?</div>', html, _re.S)
    if not m:
        return html
    legend = m.group(0)
    html = html.replace(legend, '', 1)
    legend = _re.sub(r'style="[^"]*"', 'style="margin:14px 0 4px"', legend, count=1)
    return html.replace('<figure class="fig"', legend + '<figure class="fig"')

def _embed_images(html, base_dir):
    """Inline ui/*.webp references as base64 data URIs."""
    import re as _re, base64 as _b64, os as _os
    cache = {}
    def repl(m):
        attr, rel = m.group(1), m.group(2)
        if rel not in cache:
            p = _os.path.join(base_dir, rel)
            with open(p, 'rb') as fh:
                cache[rel] = 'data:image/webp;base64,' + _b64.b64encode(fh.read()).decode('ascii')
        return '%s="%s"' % (attr, cache[rel])
    html = _re.sub(r'(href|src)="(ui/[^"]+\.webp)"', repl, html)
    return html.replace(' target="_blank" rel="noopener"', '')

import os, sys
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'srs', 'org-admin-dashboard-srs.html')
_html = _expand_toc('\n'.join(parts))
# Each flow becomes its own A4 sheet - section 3 alone would run ~7 pages.
_html = _html.replace('<div class="flow-block"', '</section><section class="sec flow-sheet"><div class="flow-block"')
_html = _move_legend(_html)
_html = _diagram_first(_html)
_html = _one_card(_html)
_html = _embed_images(_html, os.path.dirname(os.path.abspath(__file__)))
_html += '</body></html>'
open(out, 'w', encoding='utf-8').write(_html)
print('ok', out)
