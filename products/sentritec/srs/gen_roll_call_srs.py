#!/usr/bin/env python3
"""SentriTec SRS — Roll Call. One page per functional requirement, each with its
diagram, screens, data model and business rules.

Copy this file, fill in the DOCUMENT CONTENT block, then run:
    python3 gen_<module>_srs.py out.html          # screenshots read from ui/
    python3 gen_<module>_srs.py out.html --inline  # one self-contained file
The page shell (styles, glossary, contents bar, lightbox) matches the reviewed
Dashboard SRS. No dependencies; Python 3.8+.
"""
import html
# Shared in-document AI assistant widget (dummy, scripted). Lives in
# docs/assistant/ — edit it there and every SRS picks it up on the next run.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(
    _os.path.dirname(_os.path.abspath(__file__)))), 'assistant'))
try:
    from assistant_widget import ASSISTANT
except ImportError:          # outside the SentriTec repo: no assistant widget
    ASSISTANT = ''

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


def dtable(headers, rows):
    """A decision table for a business rule's Behaviour: inputs first, result last."""
    return ('<table class="dt"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers)
            + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r)
            + '</tr>' for r in rows) + '</tbody></table>')


# ================================================================ DOCUMENT CONTENT
# ----------------------------------------------------------------------------
# HOW TO USE THIS TEMPLATE
#   1. Copy this file and rename it, e.g. gen_users_srs.py.
#   2. Fill in the blocks below, top to bottom. Everything a reader sees is in
#      this section; nothing below "PAGE" needs editing.
#   3. Run:  python3 gen_<module>_srs.py out.html
#      No libraries needed. Python 3.8+.
#   4. The output is a page fragment (no <html> wrapper) ready for the Artifact
#      platform. To open it as a local file, wrap it:
#         frag = open('out.html', encoding='utf-8').read()
#         open('standalone.html','w',encoding='utf-8').write(
#             '<!doctype html><html lang="en"><head><meta charset="utf-8">'
#             '<title>My SRS</title></head><body>' + frag + '</body></html>')
#
# THE WRITING RULES ARE IN references/writing-rules.md AND
# references/house-style.md (in the template folder, or the skill folder).
#   Read both whole before writing or changing a single word of document
#   content, including a one-word proofreading fix. This file holds none of
#   the rules, so there is one copy and nothing can drift.
#
# MECHANICS (how the blocks below are filled, not how to write them)
#   * FR IDs: FR-01, FR-02 ... Rule IDs are numbered automatically: BR-01 ...
#   * A Python string in steps= passes through as-is: use it when the steps
#     have their own headed sub-lists (two flows in one FR).
#   * alt= and err= are lists; a one-item list renders as plain text. Leave
#     err out when the FR has none and the Error paths row is dropped.
#   * B is the arrow used in alternate and error paths.
#   * DATA_MODEL[...] = [] drops the data model section.
#   * The style gate at the bottom scans this DOCUMENT CONTENT block and
#     refuses to write the page while a banned word from house-style.md is
#     in it.
# ----------------------------------------------------------------------------

MODULE = 'Roll Call'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST121126-1 - Sentritec One - (Roll Call) SRS'
DOC_TITLE_PLAIN = 'ST121126-1 - Sentritec One - (Roll Call) SRS'
_here = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:0] = [_here, _os.path.join(_here, '..')]   # beside this file, or docs/srs
from _last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
from _glossary import glossary
BYLINE = 'Prepared (by Siti Aisyah) 12/11/2026; Last Updated ' + LAST_UPDATED

B = '→'
KIV = lambda t: t
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
NYS = 'Not yet settled. Aisyah Razali settles it.'

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Roll Call module under Reports in Sentritec One, where an admin starts a roll call from a '
           'template and tracks who on a site is Safe and who is still Unknown.')
SCOPE = [
    '<b>Records:</b> the Records tab, which lists every roll call (<a href="#fr-01">FR-01</a>).',
    '<b>Templates:</b> the Templates tab, creating, editing and deleting a template, and a template&rsquo;s '
    'preview (<a href="#fr-02">FR-02</a> to <a href="#fr-05">FR-05</a>).',
    '<b>Roll calls:</b> starting a roll call, its report, marking a person Safe, ending a roll call and exporting '
    'its report (<a href="#fr-06">FR-06</a> to <a href="#fr-10">FR-10</a>).',
    '<b>Outside the page:</b> the Start roll call icon in the top bar (<a href="#fr-06">FR-06</a>).',
    '<b>Not covered:</b> Sentritec Pass is out of scope for now.',
]
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. Roll Call, under '
               'Reports, lists who is on a site from the doors each person entered and left by.')
OVERVIEW_SHOT = None
from _concept_figures import roll_call_figures
CONCEPT_FIGURES = roll_call_figures()
ROLES = [
    ('Admin', _ul(['Creates, edits and deletes roll call templates.',
                   'Starts and ends roll calls.',
                   'Marks a person Safe.',
                   'Exports a roll call&rsquo;s report.'])),
    ('Person on a roll call', 'A user or a temp key holder who came in at an Entrance Door. Becomes Safe at an '
                              'Exit Door, or by tapping &ldquo;I&rsquo;m safe&rdquo; in Sentritec Pass when the '
                              'template allows it (<a href="#br-11">BR-11</a>).'),
    ('Notified user', 'A user named under Select Who To Notify. Is notified when a roll call from the template '
                      'starts (<a href="#br-08">BR-08</a>).'),
]
CONSTRAINTS = [
    'An admin reaches Roll Call only when their admin role enables the Roll Call permission.'
    '<blockquote class="dev-note"><b>Note for developers:</b> the role editor does not list a Roll Call '
    'permission yet. Add it under Reports in Roles &amp; Permissions.</blockquote>',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_QUESTION = 'Who is still on the site, and who is safe?'
MODULE_INTRO = (
    '<p class="body">A roll call template names a site and two sets of its doors:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li><b>Entrance Doors</b> &mdash; where people present a credential to come in.</li>'
    '<li><b>Exit Doors</b> &mdash; where people present a credential on the way out.</li></ul>'
    '<p class="body" style="margin-top:10px">An admin creates a template ahead of time. In an emergency, the admin '
    'starts a roll call from it without entering any settings.</p>'
    '<p class="body" style="margin-top:10px">When a roll call starts, everyone who came in at an Entrance Door '
    'since the template&rsquo;s Start Time, and has not left, is on the roll call. Each person is Unknown until '
    'they become Safe. For example, on the KL HQ Fire Drill roll call:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li>Ali came in at Main Lobby Entrance in the morning, so he is on the roll call as Unknown.</li>'
    '<li>Ali presents his credential at Loading Bay Door, the template&rsquo;s Exit Door, and becomes Safe.</li></ul>'
    '<blockquote class="reader-note"><b>Note:</b> This list shows only people the system has recorded. Wardens must '
    'still check every floor.</blockquote>'
)
MODULE_PURPOSE = ('To give the admin, in an emergency, one list of the people on a site and whether each is '
                  'Safe or still Unknown.')
ACTORS = [
    ('Admin', 'View', 'The Records and Templates tabs, a template&rsquo;s preview and a roll call&rsquo;s report.'),
    ('Admin', 'Create / edit / delete', 'Roll call templates.'),
    ('Admin', 'Start / end', 'Roll calls, from a template.'),
    ('Admin', 'Mark Safe', 'A person who is Unknown, on a running or an ended roll call.'),
    ('Person on a roll call', 'Check in', 'Taps &ldquo;I&rsquo;m safe&rdquo; in Sentritec Pass, when the template '
                                          'allows it.'),
    ('Notified user', 'Receive notification', 'When a roll call from the template starts '
                                              '(<a href="#br-08">BR-08</a>).'),
]

# ---------------------------------------------------------------- diagrams, one per FR
figures = []
figures.append(dict(id='fr1', svg=None))
figures.append(dict(id='fr2', svg=None))
figures.append(dict(id='fr3', svg=None))
figures.append(dict(id='fr4', svg=None))
figures.append(dict(id='fr5', svg=None))

f = Flow(['Admin', 'System', 'Notified user'], 6)
f.n('sel', 0, 0, ['Template selected', 'as an Emergency or a Drill'], 'start')
f.n('chk', 1, 1, ['Running on the site?'], 'decision')
f.n('stop', 1, 0, ['Drill does not start', 'an Emergency is running'], 'stop')
f.n('ask', 2, 0, ['Admin confirms', 'the running roll call ends'], 'alt')
f.n('start', 3, 1, ['Roll call starts', 'Type, start time and admin kept'], 'system')
f.n('mail', 4, 2, ['Notified', 'app push and email'], 'email')
f.n('rep', 5, 0, ['Report opens', 'Status Running'], 'ok')
f.e('sel', 'chk')
f.e('chk', 'stop', kind='stop')
f.e('chk', 'ask', 'yes', kind='alt')
f.e('chk', 'start', 'no')
f.e('ask', 'start')
f.e('start', 'mail'); f.e('start', 'rep')
figures.append(dict(id='fr6', svg=f.render('The admin selects a template. If nothing is running on its site, the roll '
                                           'call starts. If a roll call is running there, the admin confirms first and '
                                           'the running one ends, except that a Drill never starts while an Emergency '
                                           'is running. The notified users are told and the report opens.')))
figures.append(dict(id='fr7', svg=None))
figures.append(dict(id='fr8', svg=None))
figures.append(dict(id='fr9', svg=None))
figures.append(dict(id='fr10', svg=None))
figures.append(dict(id='fr11', svg=None))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View roll call records',
    claim='An admin can see every roll call, running and ended, in one table on the Records tab: its Template '
          'Name, Type, Site, Status, Started, Ended and People. Clicking a row opens that roll call&rsquo;s report '
          '(<a href="#fr-07">FR-07</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks Reports &rsaquo; Roll Call in the sidebar.',
    pre=['The admin is signed in.'],
    steps=['Admin clicks Reports &rsaquo; Roll Call. The Roll Call page opens on the <b>Records</b> tab.',
           'Admin may filter by Type, Site, Status or Started, or sort by Template Name, Started or Ended.',
           'Admin clicks a row to open that roll call&rsquo;s report (<a href="#fr-07">FR-07</a>).'],
    post='&mdash;',
    alt=[f'A roll call is running {B} its Status shows <b>Running</b> in green, and its Ended cell shows '
         f'<b>Running for</b> and the elapsed time, such as <b>Running for 00:12:03</b>.',
         f'A date is selected in the Started filter {B} the table lists every roll call that ran on that date. A '
         f'running roll call counts as running up to today.',
         f'No roll call has run, or none matches the filters {B} the table shows <b>No rows match the current '
         f'filters.</b>']),

 'fr2': dict(fid='FR-02', name='View roll call templates',
    claim='An admin can see every roll call template on the Templates tab: its Name, Site, Exit Doors, Entrances, '
          'Notified and Status. Each row has an icon to run the template or to view its running roll call, and a '
          'More actions menu with Run as drill, Edit and Delete. Clicking a row opens the template&rsquo;s preview '
          '(<a href="#fr-05">FR-05</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks the <b>Templates</b> tab on the Roll Call page.',
    pre=['The admin is on the Roll Call page.'],
    steps=['Admin clicks the <b>Templates</b> tab.',
           'Admin may filter by Name, Site, Exit Doors or Status, or sort by Name or Site.',
           'Admin clicks a row to open its preview (<a href="#fr-05">FR-05</a>), or clicks a row action:'
           '<ul><li><b>Run roll call</b> (<a href="#fr-06">FR-06</a>)</li>'
           '<li><b>View the running roll call</b> (<a href="#fr-07">FR-07</a>)</li>'
           '<li>More actions &rsaquo; <b>Run as drill</b> (<a href="#fr-06">FR-06</a>)</li>'
           '<li>More actions &rsaquo; <b>Edit</b> (<a href="#fr-03">FR-03</a>)</li>'
           '<li>More actions &rsaquo; <b>Delete</b> (<a href="#fr-04">FR-04</a>)</li></ul>'],
    post='&mdash;',
    alt=[f'A roll call from the template is running {B} the row shows <b>View the running roll call</b> in place '
         f'of <b>Run roll call</b>. See <a href="#br-04">BR-04</a>.',
         f'No user is under Select Who To Notify {B} Notified shows <b>No one</b>.',
         f'No template exists {B} the table shows <b>No rows match the current filters.</b>']),

 'fr3': dict(fid='FR-03', name='Create or edit a roll call template',
    claim='An admin can create a roll call template in four steps, Name, Entrance Doors, Exit Doors and '
          'Notifications, and edit any template later in the same dialog. Editing a template does not change a '
          'roll call that has already started (<a href="#br-02">BR-02</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks one of:<ul><li><b>Create</b> at the top of the Roll Call page, on either tab.</li>'
            '<li>More actions &rsaquo; <b>Edit</b> on a template&rsquo;s row.</li></ul>',
    pre=['The admin is on the Roll Call page.'],
    steps='<b>CREATE A TEMPLATE</b><ol>'
          '<li>Admin clicks <b>Create</b>. The <b>Create Roll Call Template</b> dialog opens on step 1, Name.</li>'
          '<li>Admin types a <b>Roll Call Name</b> and selects a <b>Site</b>.</li>'
          '<li>Admin may change <b>Start Time Format</b>, <b>Start Time</b> and <b>Timezone</b> '
          '(<a href="#br-05">BR-05</a>), and clicks <b>Next</b>.</li>'
          '<li>Admin checks one or more doors under <b>Select Entrance Doors</b>, and clicks <b>Next</b>.</li>'
          '<li>Admin checks one or more doors under <b>Select Exit Doors</b>, and clicks <b>Next</b>.</li>'
          '<li>Admin may check users under <b>Select Who To Notify</b>, and may uncheck <b>Allow Sentritec Pass '
          'users to mark themselves Safe</b>.</li>'
          '<li>Admin clicks <b>Save</b>.</li></ol>'
          '<b style="display:block;margin-top:18px">EDIT A TEMPLATE</b><ol>'
          '<li>Admin clicks More actions &rsaquo; <b>Edit</b> on the template&rsquo;s row. The <b>Edit Roll Call '
          'Template</b> dialog opens on step 1, with every step open in the sidebar.</li>'
          '<li>Admin clicks a step in the sidebar and changes its fields.</li>'
          '<li>Admin clicks <b>Save</b> on step 4.</li></ol>',
    post='The template is saved and listed on the Templates tab.',
    alt=[f'The admin clicks a step in the sidebar {B} the step opens if the admin has reached it. Moving forward '
         f'checks the current step first, as <b>Next</b> does.',
         f'The admin selects a different Site {B} the checked Entrance Doors and Exit Doors are cleared.',
         f'A checked Entrance Door has no exit reader {B} a warning shows for that door: <b>&lt;door&gt; has no '
         f'exit reader. People who leave by it stay on the list. Use a short Start Time, for example 8&ndash;12 '  # srs-style: ok
         f'hours.</b> The template still saves.',
         f'A door is checked in the other door step {B} its checkbox is disabled and labelled <b>Exit Door</b> or '
         f'<b>Entrance Door</b>. See <a href="#br-06">BR-06</a>.',
         f'The site has no doors {B} the door step shows <b>This site has no doors yet.</b>',
         f'The admin clicks <b>Back</b> {B} the previous step opens, with its fields as they were.',
         f'The admin clicks <b>Cancel</b> on step 1, or the close icon {B} the dialog closes and nothing is saved.'],
    err=[f'<b>Roll Call Name</b> or <b>Site</b> is empty when <b>Next</b> is clicked {B} the field is outlined in '
         f'red and step 2 does not open.',
         f'No Entrance Door is checked when <b>Next</b> is clicked {B} the door search field is outlined in red and '
         f'step 3 does not open.',
         f'No Exit Door is checked when <b>Next</b> is clicked {B} the door search field is outlined in red and '
         f'step 4 does not open.',
         f'A step is incomplete when <b>Save</b> is clicked, such as after the Site of an edited template changes '
         f'{B} the first incomplete step opens with its field outlined in red, and nothing is saved.']),

 'fr4': dict(fid='FR-04', name='Delete a roll call template',
    claim='An admin can delete a roll call template after typing its name. The roll calls already started from '
          'the template are kept (<a href="#br-07">BR-07</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks More actions &rsaquo; <b>Delete</b> on a template&rsquo;s row.',
    pre=['The template exists.'],
    steps=['Admin clicks More actions &rsaquo; <b>Delete</b>. The confirmation <b>Delete &lt;template '
           'name&gt;?</b> opens, with <b>Past roll calls from this template are kept.</b>',
           'Admin types the template&rsquo;s name exactly.',
           'Admin clicks <b>Delete</b>.'],
    post='The template is removed from the Templates tab, the Run menu and the Start roll call menu in the top bar.',
    alt=[f'The admin clicks <b>Cancel</b> {B} the confirmation closes and the template is kept.'],
    err=[f'The typed name does not match the template&rsquo;s name exactly {B} <b>Delete</b> remains disabled '
         f'and nothing is deleted.']),

 'fr5': dict(fid='FR-05', name='Preview a roll call',
    claim='An admin can open a template&rsquo;s preview to see who would be on the roll call if it started now, '
          'with the same counts, details and list of people as a report (<a href="#fr-07">FR-07</a>). A yellow '
          'banner says <b>This is a preview of the roll call. In an emergency, run it right away.</b> and has a '
          '<b>Run</b> button.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks a row on the Templates tab.',
    pre=['The template exists.'],
    steps=['Admin clicks the template&rsquo;s row. The preview opens, marked <b>Preview</b> under the template '
           'name.',
           'Admin views the counts, the details and the people.',
           'Admin may click <b>Run</b> to start an Emergency roll call (<a href="#fr-06">FR-06</a>), or the back '
           'arrow to return to the Templates tab.'],
    post='&mdash;',
    alt=[f'The preview is open {B} <b>Started</b> shows <b>Not run yet</b>, the Action column is empty, and the '
         f'page has no Type, Duration, <b>End Report</b>, Export or <b>Add person</b>.',
         f'No one would be on the roll call {B} the list shows the same message as an empty report '
         f'(<a href="#fr-07">FR-07</a>).'
         '<blockquote class="dev-note"><b>Note for developers:</b> the empty message tells the admin to use Add '
         'person, which the preview does not have. Give the preview its own empty message.</blockquote>']),

 'fr6': dict(fid='FR-06', name='Start a roll call',
    claim='An admin can start a roll call from a template, as an Emergency or as a Drill. The Start roll call icon '
          'in the top bar starts one from any page of the portal. Only one roll call runs on a site at a time '
          '(<a href="#br-10">BR-10</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks one of:<ul>'
            '<li><b>Run</b> at the top of the Roll Call page, on either tab, and selects a template.</li>'
            '<li><b>Run roll call</b> on a template&rsquo;s row on the Templates tab.</li>'
            '<li><b>Run</b> on the banner of a template&rsquo;s preview (<a href="#fr-05">FR-05</a>).</li>'
            '<li><b>Start roll call</b> in the top bar, on any page, and selects a template.</li>'
            '<li>More actions &rsaquo; <b>Run as drill</b> on a template&rsquo;s row.</li></ul>'
            'Which of these starts an Emergency and which a Drill is in <a href="#br-09">BR-09</a>.',
    pre=['The template exists.'],
    steps=['Admin selects a template from one of the places in the trigger.',
           'The system starts the roll call (<a href="#br-10">BR-10</a>) and keeps its Type, its start time and '
           'the admin who started it.',
           'The system notifies every user under Select Who To Notify (<a href="#br-08">BR-08</a>).',
           'The roll call&rsquo;s report opens (<a href="#fr-07">FR-07</a>).'],
    post='The roll call is Running, is listed first on the Records tab, and its template&rsquo;s Status shows '
         '<b>&lt;Type&gt; running</b>.',
    alt=[f'A roll call is running on the template&rsquo;s site {B} the Run menu and the Start roll call menu show '
         f'<b>&lt;Type&gt; running</b> beside the template it started from, and <b>&lt;Type&gt; on site</b> beside '
         f'the other templates for that site.',
         f'A roll call of the same Type is running on the site {B} the confirmation <b>&lt;Type&gt;: &lt;template&gt; '
         f'is running</b> opens, with <b>Since &lt;date, time&gt; &middot; by &lt;admin&gt; &middot; &lt;n&gt; Safe '
         f'&middot; &lt;n&gt; Unknown &middot; Starting a new one ends it.</b> <b>Start new</b> ends the running roll '
         f'call and starts this one. <b>Open</b> opens the running roll call&rsquo;s report.',
         f'A Drill is running on the site and the admin starts an Emergency {B} the confirmation <b>Start an '
         f'emergency roll call?</b> opens, with <b>&lt;template&gt; drill ends.</b> <b>Start</b> ends the drill and '
         f'starts the Emergency.',
         f'The admin clicks <b>Cancel</b> in either confirmation {B} nothing starts, and the running roll call keeps '
         f'running.',
         f'No user is under Select Who To Notify {B} no one is notified, and the toast says only <b>Emergency: roll '
         f'call started.</b> or <b>Drill: roll call started.</b>',
         f'A roll call is running anywhere {B} the Start roll call icon shows a dot: green while any Emergency is '
         f'running, otherwise amber.',
         f'A lockdown is active {B} the Start roll call icon remains in the top bar.',
         f'No template exists {B} the Run menu and the Start roll call menu show <b>No templates yet</b>, '
         f'disabled.',
         f'The admin clicks <b>All roll calls</b> in the Start roll call menu {B} the Roll Call page opens on the '
         f'Records tab.'],
    err=[f'An Emergency is running on the site {B} More actions &rsaquo; <b>Run as drill</b> is disabled, with '
         f'<b>An emergency roll call is running on this site.</b> below it, and no drill starts.']),

 'fr7': dict(fid='FR-07', name='View a roll call report',
    claim='An admin can open a roll call&rsquo;s report to see who is Unknown, Not on site and Safe. The left '
          'panel shows the counts, the roll call&rsquo;s details and its Roll call setup. The right panel lists every '
          'person on the roll call with their Name, Last Location, Last Seen, Status and Action, under the line '
          '<b>Counting people who came in since &lt;Start Time&gt;</b>.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks a row on the Records tab, clicks <b>View the running roll call</b> on the Templates '
            'tab, or the report opens after a roll call starts (<a href="#fr-06">FR-06</a>).',
    pre=['The roll call exists.'],
    steps=['Admin opens the report. The header shows the template name, the Type, and <b>Running</b> or '
           '<b>Ended</b>.',
           'Admin may click <b>All</b>, <b>Unknown</b>, <b>Not on site</b> or <b>Safe</b> to list those people, '
           'and may check groups under <b>Groups</b>.',
           'Admin may filter by Name, Last Location or Last Seen, or sort by Name or Last Seen.',
           'Admin may click <b>Refresh</b> to sort the list again (<a href="#br-14">BR-14</a>).',
           'Admin may mark a person (<a href="#fr-08">FR-08</a>), or click <b>Add person</b> '
           '(<a href="#fr-09">FR-09</a>), <b>End Report</b> (<a href="#fr-10">FR-10</a>) or Export '
           '(<a href="#fr-11">FR-11</a>).'],
    post='&mdash;',
    alt=[f'The roll call is running {B} the header shows the elapsed time beside <b>End Report</b>, and Last Seen '
         f'shows how long ago, such as <b>3 hours ago</b> or <b>Just now</b>. Hovering shows the date and time.',  # srs-style: ok
         f'The roll call has ended {B} Last Seen shows the date and time, and the header has no <b>End Report</b>.',
         f'The roll call is a Drill {B} the line above the list starts <b>DRILL &middot;</b>.',
         f'Groups are checked {B} the list, and the counts on the All, Unknown, Not on site and Safe buttons, show '
         f'only people in those groups. The counts in the left panel do not change.',
         f'A person is a temp key holder {B} the row shows <b>TEMP KEY</b> beside the name and <b>Host: '
         f'&lt;name&gt;</b> below it. <b>Temp key holders</b> under Groups lists only them.',
         f'The admin hovers over a Last Location {B} a tooltip shows the door&rsquo;s building and floor, and its '
         f'site when the door is on another site.',
         f'The admin hovers over a Status {B} a tooltip shows what set the status (<a href="#br-12">BR-12</a>).',
         f'The roll call ends while the admin has the report open {B} a banner shows <b>This roll call ended at '
         f'&lt;time&gt; &middot; &lt;how it ended&gt;.</b>',
         f'A status view has no one in it {B} the list shows <b>No one is Unknown.</b>, <b>No one is Not on '
         f'site.</b> or <b>No one is Safe yet.</b>',
         f'No one is on the roll call {B} the list shows <b>No one has come in through an Entrance Door since '
         f'&lt;Start Time&gt;. Use Add person to add people.</b>',
         f'The column filters match no one {B} the list shows <b>No one matches the filters.</b>',
         f'The roll call does not exist {B} the page shows <b>Roll call not found</b> with <b>Back to Roll '
         f'Call</b>.']),

 'fr8': dict(fid='FR-08', name='Mark a person Safe, Not on site or Unknown',
    claim='An admin can mark a person on a running or an ended roll call Safe, Not on site or Unknown. The Status '
          'cell then shows which admin marked the person, and when.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks <b>Mark Safe</b> on an Unknown person&rsquo;s row, or clicks a mark under More '
            'actions on any row.',
    pre=['The person is on a running or an ended roll call.'],
    steps=['Admin clicks <b>Mark Safe</b>, or More actions &rsaquo; <b>Mark Safe</b>, <b>Mark not on site</b> or '
           '<b>Mark Unknown</b>.',
           'The person&rsquo;s Status changes, with <b>Marked by &lt;admin&gt; &middot; &lt;time&gt;</b> below it.',
           'Admin may click <b>Undo</b> on the row.'],
    post='The person has the new status, and the Status tooltip says <b>Marked &lt;status&gt; by an admin</b>.',
    alt=[f'The admin opens More actions on a row {B} the menu lists the marks for the two statuses the person does '
         f'not have.',
         f'The admin clicks <b>Undo</b> {B} the mark is removed, and the person&rsquo;s status is set by their latest '
         f'remaining event (<a href="#br-12">BR-12</a>).',
         f'The list is sorted again (<a href="#br-14">BR-14</a>) {B} <b>Undo</b> no longer shows. The admin changes '
         f'the status with another mark.',
         f'The roll call has ended {B} marking still works, and the People counts on the Records tab include the '
         f'mark.',
         f'The roll call ended while the admin had the report open {B} the confirmation <b>Mark &lt;name&gt; '
         f'&lt;status&gt;?</b> opens first, with <b>This roll call has ended.</b> <b>Mark</b> applies the mark. '
         f'<b>Cancel</b> leaves the status as it was.']),

 'fr9': dict(fid='FR-09', name='Add a person to a roll call',
    claim='An admin can add people to a roll call&rsquo;s list: users and temp key holders who are not on it, and '
          'anyone by name. Everyone added together gets one status, Unknown or Safe. An added person can be taken '
          'off the list again with Remove from list.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks <b>Add person</b> on a roll call&rsquo;s report.',
    pre=['The roll call is running or has ended.'],
    steps=['Admin clicks <b>Add person</b>. The <b>Add person</b> dialog opens.',
           'Admin types in <b>Search users and temp key holders&hellip;</b> and clicks a person. The person is '
           'listed under <b>To add</b>.',
           'Admin may click <b>Add by name</b>, type a <b>Name</b> and a <b>Note</b>, and click <b>Add to list</b>.',
           'Admin may select <b>Safe</b> in place of <b>Unknown</b> under <b>Status</b>.',
           'Admin clicks <b>Add</b>, which reads <b>Add &lt;n&gt; people</b> when more than one person is listed.'],  # srs-style: ok
    post='Each person is on the list with the status given, and the row shows <b>Added by &lt;admin&gt; &middot; '
         '&lt;time&gt;</b>.',
    alt=[f'A typed name is added {B} the row shows <b>ADDED BY NAME</b> beside the name, and <b>Note: '
         f'&lt;note&gt;</b> below it when a note was typed.',
         f'The search matches no one who is not on the list {B} the dialog shows <b>No one matches who is not on '
         f'the list.</b>',
         f'The admin clicks <b>Add by name</b> with text in the search {B} the Name field starts with that text.',
         f'The admin clicks <b>Remove</b> beside a person under To add {B} the person is no longer listed there.',
         f'The admin clicks <b>Back to search</b> {B} the search shows again, and To add keeps its people.',
         f'The admin clicks <b>Cancel</b> or the close icon {B} the dialog closes and no one is added.',
         f'The admin clicks More actions &rsaquo; <b>Remove from list</b> on an added person&rsquo;s row {B} the '
         f'confirmation <b>Remove &lt;name&gt; from the list?</b> opens, with <b>Their status on this roll call is '
         f'removed too.</b> <b>Remove</b> takes the person and their marks off the list.',
         f'The person is also on the list for another reason (<a href="#br-11">BR-11</a>) {B} <b>Remove from '
         f'list</b> is hidden.'],
    err=[f'No one is under To add when <b>Add</b> is clicked {B} the search field is outlined in red and no one is '
         f'added.',
         f'<b>Name</b> is empty when <b>Add to list</b> is clicked {B} the field is outlined in red and nothing is '
         f'listed under To add.']),

 'fr10': dict(fid='FR-10', name='End a roll call',
    claim='An admin can end a running roll call. The roll call then remains on the Records tab as Ended '
          '(<a href="#br-15">BR-15</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks <b>End Report</b> in the report&rsquo;s header.',
    pre=['The roll call is running.'],
    steps=['Admin clicks <b>End Report</b>. The confirmation <b>End roll call?</b> opens, with <b>Once it ends, it '
           'stays in Records as Ended.</b>',  # srs-style: ok
           'Admin clicks <b>End</b>.'],
    post='The roll call is Ended, and Ended shows the time with <b>Ended by &lt;admin&gt;</b>.',
    alt=[f'The admin clicks <b>Cancel</b> {B} the confirmation closes and the roll call keeps running.']),

 'fr11': dict(fid='FR-11', name='Export a roll call report',
    claim='An admin can export everyone on a running or an ended roll call as a CSV file.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks the Export icon in the report&rsquo;s header.',
    pre=['The roll call is running or has ended.'],
    steps=['Admin clicks the Export icon.',
           'The file downloads, named with the template name and the date the roll call started, such as <b>KL HQ '
           'Fire Evacuation 2026-05-19.csv</b>.'],
    post='&mdash;',
    alt=[f'A view, Groups or a column filter is set {B} the file still lists every person on the roll call, '
         f'Unknown first, then Not on site, then Safe (<a href="#br-14">BR-14</a>).']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/roll-call'
UI = {
 'fr1': [('01-records.webp', 'The Records tab. KL HQ Fire Evacuation is running as an Emergency; the two roll calls '
                             'below it have ended.', 'wide')],
 'fr2': [('02-templates.webp', 'The Templates tab. KL HQ Fire Evacuation is running, so its row shows View the '
                               'running roll call; Penang Branch Muster has never run.', 'wide')],
 'fr3': [('03-step-1-name.webp', 'Step 1, Name, of a new template, with Hours Ago and 24 hours ago selected.', 'modal group'),
         ('03-step-1-time-of-day.webp', 'Step 1 of Tower A Evacuation, which counts from 07:00 (Time of Day).', 'modal group'),
         ('03-step-2-entrance-doors.webp', 'Step 2, Entrance Doors, of KL HQ Fire Evacuation. Four of its Entrance '
                                           'Doors have no exit reader, so each shows a warning.', 'modal group'),
         ('03-step-3-exit-doors.webp', 'Step 3, Exit Doors, of KL HQ Fire Evacuation. The doors checked as Entrance '
                                       'Doors are disabled.', 'modal group'),
         ('03-step-4-notifications.webp', 'Step 4, Notifications, of KL HQ Fire Evacuation: two users notified, and '
                                          'check-in allowed.', 'modal group')],
 'fr4': [('04-delete-template.webp', 'Deleting Penang Branch Muster. Delete is disabled until the name is typed.', '')],
 'fr5': [('05-preview.webp', 'The preview of Tower A Evacuation, counting from 7:00 am.', 'wide')],
 'fr6': [('06-run-menu.webp', 'The Run menu. An Emergency from KL HQ Fire Evacuation is running on the KL HQ '
                              'site.', 'modal group'),
         ('06-top-bar-menu.webp', 'The Start roll call menu in the top bar.', 'modal group'),
         ('06-run-as-drill-disabled.webp', 'More actions on KL HQ Fire Evacuation. Run as drill is disabled while '
                                           'an Emergency is running on the site.', 'modal group'),
         ('06-already-running.webp', 'Tower A Evacuation run while an Emergency is running on the same site.', 'modal group')],
 'fr7': [('07-running.webp', 'A running Emergency, KL HQ Fire Evacuation, with Unknown listed first.', 'wide group'),
         ('07-ended.webp', 'An ended Drill, Tower A Evacuation. Last Seen shows the date and time.', 'wide group')],
 'fr8': [('08-mark-safe.webp', 'Nurul Aziz marked Safe. The row shows who marked him and Undo.', 'wide group'),
         ('08-row-menu.webp', 'More actions on an Unknown person&rsquo;s row.', 'modal group')],
 'fr9': [('09-add-person.webp', 'The Add person dialog. Unknown is selected by default.', '')],
 'fr10': [('10-end-roll-call.webp', 'The confirmation before a roll call ends.', '')],
 'fr11': [],
}

# ---------------------------------------------------------------- data model per FR
DM_HEAD = ['Field', 'Type', 'Required', 'Default', 'Rules']
DATA_MODEL = {
 'fr1': [
    ('Roll call', 'One roll call, started from a template. A roll call is never deleted.', [
        ('Template', 'Link to Roll call template', 'Yes', '&mdash;', 'The template the roll call started from. '
         'Shown as Template Name.'),
        ('Settings', 'List', 'Yes', '&mdash;', 'Every field of the template as it was when the roll call started. '
         'See <a href="#br-02">BR-02</a>.'),
        ('Type', 'Choice<div class="enum-vals">(Emergency &middot; Drill)</div>', 'Yes', '&mdash;',
         'See <a href="#br-09">BR-09</a>.'),
        ('Started', 'Date and time', 'Yes', '&mdash;', 'When the roll call started.'),
        ('Started by', 'Link to Admin', 'Yes', '&mdash;', 'The admin who started the roll call.'),
        ('Ended', 'Date and time', 'No', 'Empty', 'Empty while the roll call is running.'),
        ('Ended by', 'Link to Admin', 'No', 'Empty', 'The admin who ended the roll call, or who started the roll '
         'call that ended it.'),
        ('How it ended', 'Choice', 'No', 'Empty', 'See <a href="#br-03">BR-03</a>.'),
        ('Status', 'Choice<div class="enum-vals">(Running &middot; Ended)</div>', 'Yes', 'Running', 'Derived. See '
         '<a href="#br-03">BR-03</a>.'),
        ('People', 'Number', 'Yes', '&mdash;', 'Derived. How many people are Unknown, Not on site and Safe now, '
         'such as <b>1 Unknown</b> <b>0 Not on site</b> <b>7 Safe</b>. See <a href="#br-12">BR-12</a>.'),
        ('Marks', 'List', 'No', 'Empty', 'Each mark an admin made, with the person, the status, the admin and the '
         'time (<a href="#fr-08">FR-08</a>).'),
        ('Added people', 'List', 'No', 'Empty', 'Each person an admin added (<a href="#fr-09">FR-09</a>).'),
        ('Moved people', 'List', 'No', 'Empty', 'Everyone moved from the roll call this one ended '
         '(<a href="#br-11">BR-11</a>).'),
    ], DM_HEAD),
 ],
 'fr3': [
    ('Roll call template', 'The fields of the four steps. A missing required field is outlined in red; there is no '
     'helper text.', [
        ('Roll Call Name', '1 &mdash; Name', 'Text', 'Yes', '&mdash;', 'Spaces at the start and end are removed '
         'on save.'),
        ('Site', '1 &mdash; Name', 'Choice', 'Yes', '&mdash;', 'The site the roll call counts people in. Steps 2 '
         'and 3 list this site&rsquo;s doors, by building and floor.'),
        ('Start Time Format', '1 &mdash; Name', 'Choice<div class="enum-vals">(Hours Ago &middot; Time of '
         'Day)</div>', 'Yes', 'Hours Ago', 'Its info icon recommends Hours Ago for a site with night shifts. See '
         '<a href="#br-05">BR-05</a>.'),
        ('Start Time', '1 &mdash; Name', 'Choice', 'Yes', '24 hours ago, or 08:00', '<ul><li>With Hours Ago: 4, '
         '8, 12 or 24 hours ago.</li><li>With Time of Day: a time of day.</li></ul>See <a href="#br-05">BR-05</a>.'),
        ('Timezone', '1 &mdash; Name', 'Choice', 'No', 'Asia/Kuala_Lumpur (GMT+8)', 'See '
         '<a href="#br-05">BR-05</a>.'),
        ('Entrance Doors', '2 &mdash; Entrance Doors', 'List', 'Yes', 'Empty', 'At least one. The step says '
         '<b>Entrance Doors lead from outside into the site.</b> See <a href="#br-06">BR-06</a> and '  # srs-style: ok
         '<a href="#br-11">BR-11</a>.'),
        ('Exit Doors', '3 &mdash; Exit Doors', 'List', 'Yes', 'Empty', 'At least one. The step says <b>Use only '
         'doors people leave by in an evacuation.</b> See <a href="#br-06">BR-06</a> and '
         '<a href="#br-12">BR-12</a>.'),
        ('Select Who To Notify', '4 &mdash; Notifications', 'List', 'No', 'Empty', 'Any user, found by name or '
         'email. See <a href="#br-08">BR-08</a>.'),
        ('Allow Sentritec Pass users to mark themselves Safe', '4 &mdash; Notifications', 'Yes / No', 'No', 'Yes',
         'Whether a person&rsquo;s taps in Sentritec Pass set their status (<a href="#br-12">BR-12</a>). The report '
         'shows <b>Allowed in Sentritec Pass</b> or <b>Not allowed</b> beside Check-in.'),
    ], ['Field', 'Step', 'Type', 'Required', 'Default', 'Rules']),
 ],
 'fr7': [
    ('Person on a roll call', 'One row of the report: a user, a temp key holder, or a person added by name. Who '
     'is on the list is set by <a href="#br-11">BR-11</a>.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'A temp key holder&rsquo;s row shows <b>TEMP KEY</b> and <b>Host: '
         '&lt;name&gt;</b>. A typed name shows <b>ADDED BY NAME</b>.'),
        ('Person', 'Choice<div class="enum-vals">(User &middot; Temp key &middot; Added by name)</div>', 'Yes',
         '&mdash;', 'Shown in the export.'),
        ('Note', 'Text', 'No', 'Empty', 'For a person added by name. Shown as <b>Note: &lt;note&gt;</b>.'),
        ('Added by', 'Link to Admin', 'No', 'Empty', 'For an added person, with the time. Shown as <b>Added by '
         '&lt;admin&gt; &middot; &lt;time&gt;</b>.'),
        ('From', 'Link to Roll call', 'No', 'Empty', 'For a person moved from an ended roll call. Shown as <b>From '
         '&lt;template name&gt;</b>.'),
        ('Last Location', 'Link to Door', 'No', 'Empty', 'Derived. See <a href="#br-13">BR-13</a>.'),
        ('Last Seen', 'Date and time', 'No', 'Empty', 'Derived. See <a href="#br-13">BR-13</a>. Filtered by '
         '<b>Before the roll call</b>, <b>During the roll call</b> or <b>Never seen</b>.'),
        ('Status', 'Choice<div class="enum-vals">(Unknown &middot; Not on site &middot; Safe)</div>', 'Yes',
         'Unknown', 'Derived. See <a href="#br-12">BR-12</a>.'),
        ('Status set by', 'Choice', 'No', 'Empty', 'What set the status. Shown as the Status tooltip and in the '
         'export:<ul><li><b>Read at an Exit Door</b></li><li><b>Read at a door on the site</b></li>'
         '<li><b>Tapped I&rsquo;m safe in Sentritec Pass</b></li><li><b>Tapped I&rsquo;m not on site in Sentritec '
         'Pass</b></li><li><b>Marked &lt;status&gt; by an admin</b></li><li><b>Added as &lt;status&gt;</b></li>'
         '<li><b>No event since the look-back</b></li></ul>'),
        ('Status set at', 'Date and time', 'No', 'Empty', 'When the event that set the status happened. Shown in '
         'the export.'),
        ('Status history', 'List', 'No', 'Empty', 'Every event in the status window, with what set it, when it '
         'happened and when it arrived. See <a href="#br-12">BR-12</a>.'),
    ], DM_HEAD),
    ('Details panel', 'The left panel of a report or a preview.', [
        ('Unknown / Not on site / Safe', 'How many people on the roll call have each status.'),
        ('Type', '<b>Emergency</b> or <b>Drill</b>. Not shown on a preview.'),
        ('Duration', 'How long the roll call has run, or ran. Not shown on a preview.'),
        ('Started', 'The start time and the admin who started the roll call, such as <b>11:48 am &middot; Mei '
         'Ling Wong</b>. A preview shows <b>Not run yet</b>.'),
        ('Ended', 'The end time and how the roll call ended (<a href="#br-03">BR-03</a>). Shown only after it ends.'),
        ('Site', 'The template&rsquo;s site.'),
        ('Start Time', 'Where the counting window starts (<a href="#br-05">BR-05</a>), with the date when it is '
         'not today. Below it, the template&rsquo;s Start Time, such as <b>24 hours ago</b> or <b>From 07:00</b>.'),
        ('Entrance Doors / Exit Doors', 'The template&rsquo;s Entrance Doors and Exit Doors, by name.'),
        ('Check-in', '<b>Allowed in Sentritec Pass</b> or <b>Not allowed</b>.'),
        ('Notified', 'The users under Select Who To Notify, or <b>No one</b>.'),
    ], ['Field', 'Shows']),
 ],
 'fr9': [
    ('Add person form', 'The fields of the Add person dialog. A missing required field is outlined in red; there '
     'is no helper text.', [
        ('Search users and temp key holders&hellip;', 'Text', 'No', 'Empty', 'Matches name, email and host. Shows '
         'at most eight people, none of them already on the list or under To add.'),
        ('To add', 'List', 'Yes', 'Empty', 'At least one person.'),
        ('Name', 'Text', 'With Add by name', 'The search text', 'Spaces at the start and end are removed.'),
        ('Note', 'Text', 'No', 'Empty', 'Shown on the row as <b>Note: &lt;note&gt;</b>.'),
        ('Status', 'Choice<div class="enum-vals">(Unknown &middot; Safe)</div>', 'Yes', 'Unknown', 'Applies to '
         'everyone under To add.'),
    ], DM_HEAD),
 ],
 'fr11': [
    ('Exported CSV', 'One row per person on the roll call, with these columns.', [
        ('Roll Call Type', '<b>Emergency</b> or <b>Drill</b>.'),
        ('Name', 'First and last name, or the typed name.'),
        ('Person', '<b>User</b>, <b>Temp key</b> or <b>Added by name</b>.'),
        ('Groups / Host / Note', 'A user&rsquo;s groups, or <b>&mdash;</b>. For a temp key holder, the host and the '
         'purpose of the visit, such as <b>Host: Aisyah Razali &middot; Acme Suppliers</b>. For a typed name, its '
         'note.'),
        ('Last Location / Building / Floor', 'The door of Last Location, and its building and floor.'),
        ('Last Seen', 'Date and time, or <b>Never seen</b>.'),
        ('Status', '<b>Unknown</b>, <b>Not on site</b> or <b>Safe</b>.'),
        ('Status Set By / Status Set At', 'What set the status and when (<a href="#br-12">BR-12</a>). A mark or an '
         'added person also names the admin.'),
        ('Added By', 'For an added person, the admin and the time.'),
        ('From', 'For a moved person, the roll call they moved from.'),
    ], ['Column', 'Holds']),
 ],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('Order of roll calls on the Records tab',
     'Running roll calls are listed first, then ended ones. Within each, the most recently started is first.'),
    ('What a roll call keeps from its template',
     'A roll call keeps a copy of its template&rsquo;s settings from the moment it starts. Editing or deleting '
     'the template afterwards does not change the roll call.'),
    ('Roll call Status',
     '<ul><li><b>Running</b> &mdash; an admin started the roll call (<a href="#fr-06">FR-06</a>); door events and '
     'Sentritec Pass taps still set statuses.</li>'
     '<li><b>Ended</b> &mdash; the roll call stopped; see <a href="#br-15">BR-15</a> for what still changes. Ended '
     'shows how:<ul>'
     '<li><b>Ended by &lt;admin&gt;</b> &mdash; an admin clicked <b>End Report</b> (<a href="#fr-10">FR-10</a>).</li>'
     '<li><b>Ended by a new roll call &middot; &lt;admin&gt;</b> &mdash; an admin started a roll call of the same '
     'Type on the site (<a href="#br-10">BR-10</a>).</li>'
     '<li><b>Ended by an emergency roll call</b> &mdash; an admin started an Emergency on the site while this '
     'Drill was running (<a href="#br-10">BR-10</a>).</li></ul></li></ul>'
     'Nothing else ends a roll call: it has no time limit, and a lockdown never starts or ends one. A roll call '
     'never locks or unlocks a door.'),
 ],
 'fr2': [
    ('Template Status',
     '<ul><li><b>&lt;Type&gt; running &middot; &lt;elapsed time&gt;</b>, such as <b>Emergency running &middot; '
     '00:12:03</b> &mdash; a roll call from the template is running; the row shows <b>View the running roll '
     'call</b>.</li>'
     '<li><b>Last run (&lt;Type&gt;) &lt;date and time&gt;</b> &mdash; the template has run, and no roll call from '
     'it is running; the row shows <b>Run roll call</b>.</li>'
     '<li><b>Never run</b> &mdash; no roll call has started from the template; the row shows <b>Run roll '
     'call</b>.</li></ul>'
     'The Status filter offers <b>Running</b>, <b>Has run</b> and <b>Never run</b>. A roll call from another '
     'template on the same site does not change this Status.'),
 ],
 'fr3': [
    ('Where the counting window starts',
     'The Start Time is where a roll call&rsquo;s counting window starts. Start Time Format sets how it is worked '
     'out:'
     '<ul><li><b>Hours Ago</b> &mdash; that many hours before the roll call starts: 4, 8, 12 or 24. The default is '
     '24.</li>'
     '<li><b>Time of Day</b> &mdash; the latest time before the roll call starts with that time of day: today if '
     'the roll call starts after it, otherwise yesterday. A roll call that starts exactly at that time counts from '
     'the day before.</li></ul>'
     'The time of day is in the template&rsquo;s Timezone. Every other time in the module shows in the time zone of '
     'the admin&rsquo;s device.'
     '<blockquote class="dev-note"><b>Note for developers:</b> the prototype works out Time of Day in the time zone '
     'of the admin&rsquo;s device, not the template&rsquo;s Timezone. Use the template&rsquo;s Timezone.</blockquote>'
     '<div style="margin-top:10px"><b>Example:</b> Tower A Evacuation uses Time of Day, 07:00. Started at 9:00 AM, '
     'the roll call counts from 7:00 AM today. Started at 6:00 AM, it counts from 7:00 AM yesterday.</div>'),
    ('A door is an Entrance Door or an Exit Door, not both',
     'In one template, a door is checked under Entrance Doors or under Exit Doors, never both. Another template '
     'can use the same door either way.'),
 ],
 'fr4': [
    ('Deleting a template',
     'Deleting a template never changes a roll call started from it. Its roll calls remain on the Records tab with '
     'the settings they started with, and a running one keeps running.'),
 ],
 'fr6': [
    ('Who is notified',
     'When a roll call starts, every user under Select Who To Notify receives an app push notification and an '
     'email. The template has no setting for the channel.'
     '<ul><li>Each notification starts with <b>Emergency:</b> or <b>Drill:</b>, by the roll call&rsquo;s Type.</li>'
     '<li>Not yet settled: the rest of what the notification says. Aisyah Razali settles it.</li>'
     '<li>A prompt in Sentritec Pass to the people on the roll call is for a later phase.</li></ul>'),
    ('Type of a roll call',
     'A roll call is an Emergency or a Drill. The Type is set when the roll call starts and never changes.'
     '<ul><li><b>Emergency</b> &mdash; started by <b>Run</b>, <b>Run roll call</b>, the preview&rsquo;s <b>Run</b> '
     'or the <b>Start roll call</b> icon.</li>'
     '<li><b>Drill</b> &mdash; started by More actions &rsaquo; <b>Run as drill</b>.</li></ul>'
     'An Emergency outranks a Drill on the same site (<a href="#br-10">BR-10</a>). '
     'The Type shows on the report, in the Records Type column and filter, in the export, and in the '
     'template&rsquo;s Status.'),
    ('One running roll call per site',
     'Whether a roll call starts, by what is running on the template&rsquo;s site at that moment:'
     + dtable(['Running on the site', 'The admin starts', 'Result'], [
         ['Nothing', 'Any', 'The roll call starts.'],
         ['Emergency', 'Emergency', 'The roll call starts once the admin confirms. The running roll call ends.'],
         ['Drill', 'Drill', 'The roll call starts once the admin confirms. The running roll call ends.'],
         ['Drill', 'Emergency', 'The Emergency starts once the admin confirms. The drill ends.'],
         ['Emergency', 'Drill', 'The drill does not start.'],
     ]) +
     '<div style="margin-top:10px">A roll call on another site never affects this. Each site can run one roll call '
     'at the same time as the others. Everyone on the list of the roll call that ends moves to the new one '
     '(<a href="#br-11">BR-11</a>).</div>'),
 ],
 'fr7': [
    ('Who is on a roll call',
     'A person is on a roll call&rsquo;s list for any of these reasons, and is listed once:'
     '<ol><li><b>Inside at the start</b> &mdash; the person&rsquo;s latest granted read at an Entrance Door, between '
     'the Start Time (<a href="#br-05">BR-05</a>) and the moment the roll call starts, is at the door&rsquo;s entry '
     'reader. Either of these, later in that time, takes the person out:<ul>'
     '<li>a granted read at an Entrance Door&rsquo;s exit reader;</li>'
     '<li>any read at a door on another site.</li></ul>'
     'A read made while a roll call was running on the site never takes anyone out.</li>'
     '<li><b>Read on the site</b> &mdash; any read at any reader on the site, granted or not, from the start of the '
     'status window (<a href="#br-12">BR-12</a>) to the end of the roll call.</li>'
     '<li><b>Added by an admin</b> (<a href="#fr-09">FR-09</a>).</li>'
     '<li><b>Moved from an ended roll call</b> &mdash; everyone on the list of a roll call this one ended '
     '(<a href="#br-10">BR-10</a>). Their marks do not move with them.</li></ol>'
     'Users and temp key holders are listed alike.'
     '<blockquote class="reader-note"><b>Note:</b> People who enter without using their card at an Entrance Door are '
     'not on the list, unless they use a card later or an admin adds them.</blockquote>'
     '<div style="margin-top:10px"><b>Example:</b> Ali came in at Main Lobby Entrance at 8:42 AM. During the Tower A '
     'Evacuation drill at 9:10 AM he went out by its exit reader, and came back in without using his card. He is still on the '
     '11:48 AM roll call, because his exit read was made while the drill was running. A person who came in at Main '
     'Lobby Entrance and went out by its exit reader with no roll call running is not on it '
     '(<a href="#fig-1">Figure 1</a>).</div>'),
    ('Status of a person',
     'A person&rsquo;s status is set by their latest event, by when the event happened. A person with no event is '
     'Unknown.'
     '<ul><li>Granted read at an Exit Door&rsquo;s exit reader ' + B + ' Safe.</li>'
     '<li>Tapping I&rsquo;m safe in Sentritec Pass, or Mark Safe ' + B + ' Safe.</li>'
     '<li>Any other read at a door on the site, granted or not ' + B + ' Unknown.</li>'
     '<li>Tapping I&rsquo;m not on site in Sentritec Pass, or Mark not on site ' + B + ' Not on site.</li>'
     '<li>Mark Unknown ' + B + ' Unknown.</li>'
     '<li>Added by an admin ' + B + ' the status the admin gave (<a href="#fr-09">FR-09</a>).</li></ul>'
     'Only events in the status window count. The window runs from 10 minutes before the roll call starts to its '
     'end. The window never starts before the moment an admin last ended a roll call on the site.'
     '<ul><li>A Sentritec Pass tap counts only on the roll call it was made for, only while Allow Sentritec Pass '
     'users to mark themselves Safe is checked, and only until that roll call ends.</li>'
     '<li>A mark or an added person counts only on its own roll call.</li>'
     '<li>A read after the roll call ends does not count. A mark or an added person after the end does '
     '(<a href="#br-15">BR-15</a>).</li>'
     '<li>Every event is kept with what set it, when it happened and when it arrived.</li></ul>'
     'What each status means:'
     '<ul><li><b>Unknown</b> &mdash; the person has no event, or their latest event leaves them Unknown; the person '
     'needs action, and the row shows <b>Mark Safe</b>.</li>'
     '<li><b>Not on site</b> &mdash; the person is reported away from the site; no action is needed.</li>'
     '<li><b>Safe</b> &mdash; the person is reported safe; no action is needed.</li></ul>'
     '<div style="margin-top:10px"><b>Example:</b> Ali taps I&rsquo;m safe at 12:02 PM. His card is then read at '
     'Finance &amp; Legal Entry at 12:05 PM. He is Unknown again, because the read is his latest event.</div>'
     '<div style="margin-top:10px">Not yet settled:</div><ul>'
     '<li>Whether a read at an Exit Door that has no exit reader, such as Loading Bay Door, sets Safe. Aisyah Razali '
     'settles it.</li>'
     '<li>Whether a roll call ended by <b>Start new</b> counts as ended by an admin for the status window. Aisyah '
     'Razali settles it.</li></ul>'
     '<blockquote class="dev-note"><b>Note for developers:</b> the prototype sets Safe on a granted read at an Exit '
     'Door unless the read is at an entry reader, so a read at Loading Bay Door sets Safe. For the status window, it '
     'counts only a roll call ended with <b>End Report</b>.</blockquote>'),
    ('Last Location and Last Seen',
     '<ul><li><b>Last Location</b> &mdash; the door of the person&rsquo;s latest read, granted or not, at any door on '
     'any site, from the Start Time (<a href="#br-05">BR-05</a>) to the end of the roll call.</li>'
     '<li><b>Last Seen</b> &mdash; when that read happened. <b>Never seen</b> when there is no such read.</li></ul>'
     'A Sentritec Pass tap, a mark or being added changes neither value.'),
    ('Order of people',
     'Unknown people are listed first, then Not on site, then Safe. Within each status, the most recently seen '
     'person is first, and people never seen are last.'
     '<ul><li>The order is set when the report opens, when the view or Groups change, and when the admin clicks '
     '<b>Refresh</b>.</li>'
     '<li>Until the next of those, every row remains where it is, and a person new to the list is added at the '
     'end.</li>'
     '<li>In a status view, a row the admin marks remains, showing its new status. A row whose status changes '
     'any other way leaves the view.</li></ul>'),
 ],
 'fr10': [
    ('What changes after a roll call ends',
     'An ended roll call keeps its list. A read or a Sentritec Pass tap after the end no longer changes a status.'
     '<ul><li>Admins can still mark people (<a href="#fr-08">FR-08</a>) and add people '
     '(<a href="#fr-09">FR-09</a>).</li>'
     '<li>Duration stops at the end.</li></ul>'),
 ],
}

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('email', 'Notification'), ('ok', 'End point'), ('alt', 'Other outcome')]

FOOTER = ''

# Page shell taken verbatim from the reviewed SRS (styles, glossary widget, page badge).
# Edit the document content above, not this.
SHELL_HEAD = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ST220926-1 - Sentritec One - (Dashboard) SRS</title></head><body>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>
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
.gloss-btn svg{width:21px;height:21px;flex:none;color:var(--chrome);transition:color .15s}
.gloss-btn[aria-expanded=true]{background:var(--chrome);color:#fff;border-color:var(--chrome)}
.gloss-btn[aria-expanded=true] svg{color:#fff}
.gloss-panel{width:min(380px,calc(100vw - 36px));max-height:min(70vh,560px);overflow:auto;padding:16px 18px;background:var(--surface);border:1px solid var(--rule-strong);border-radius:12px;box-shadow:0 2px 6px rgba(25,25,25,.06),0 18px 44px -18px rgba(25,25,25,.4);animation:glossIn .18s cubic-bezier(.2,.7,.3,1) both}
@keyframes glossIn{from{opacity:0;transform:translateY(-6px) scale(.985)}to{opacity:1;transform:none}}
.gloss-panel>b{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600}
.gloss-search{position:sticky;top:-16px;margin:12px -2px 0;padding:4px 2px 6px;background:var(--surface);display:flex;align-items:center}
.gloss-search svg{position:absolute;left:12px;width:15px;height:15px;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round}
.gloss-search input{width:100%;padding:8px 10px 8px 32px;border:1px solid var(--rule-strong);border-radius:18px;font:inherit;font-size:13.5px;color:var(--ink);background:var(--ground);transition:border-color .15s,box-shadow .15s}
.gloss-search input:focus{outline:none;border-color:var(--chrome-soft);box-shadow:0 0 0 3px #EDEEF4;background:var(--surface)}
/* The native search clear control renders as a bare square in some
   browsers — replace it with a proper x drawn as a mask. */
.gloss-search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none;height:14px;width:14px;cursor:pointer;background-color:var(--muted);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 6l12 12M18 6L6 18'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 6l12 12M18 6L6 18'/%3E%3C/svg%3E") center/contain no-repeat}
.gloss-search input::-webkit-search-cancel-button:hover{background-color:var(--ink)}
.gloss-panel dt[hidden],.gloss-panel dd[hidden]{display:none}
.gloss-empty{margin:12px 0 2px;font-size:13px;color:var(--muted)}
.gloss-panel dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:16px 18px;font-size:13.2px;line-height:1.55}
.gloss-panel dt{font-weight:600;color:var(--ink);white-space:nowrap}
.gloss-panel dd{margin:0;color:var(--muted)}
@media (max-width:620px){.gloss-fab{top:12px;right:12px}.gloss-btn span{display:none}.gloss-btn{padding:10px;gap:0}.gloss-panel dl{grid-template-columns:1fr;gap:3px}.gloss-panel dd{margin-bottom:13px}}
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
table.sub td:first-child{width:30%;font-weight:600;color:var(--ink)}table.sub tr.cont td:first-child{width:auto;font-weight:400;color:var(--ink-soft)}table.sub td a,table.spec td a{color:var(--chrome);font-weight:500;text-decoration:underline;text-underline-offset:2px}table.sub td a:hover,table.spec td a:hover{color:var(--chrome-soft)}figure[id^="fig-"],span[id^="br-"],h4[id^="ent-"]{scroll-margin-top:64px}
table.sub td p{margin:0 0 6px}
.cell-note{display:block;margin-top:7px;padding:6px 10px;background:#F7F6F3;border-left:2px solid var(--chrome-soft);border-radius:0 4px 4px 0;color:var(--muted);font-size:12.4px;line-height:1.5}
.cell-note b{font-weight:600;color:var(--ink-soft)}
.col-list{margin:7px 0 2px;padding-left:20px}
.col-list li{margin-bottom:5px}
.col-list li::marker{color:var(--chrome-soft);font-weight:600}
.state-list{margin:5px 0 2px;padding-left:18px;list-style:disc}
blockquote.dev-note,blockquote.reader-note{margin:6px 0 2px;padding:6px 12px;border-left:3px solid var(--chrome-soft);background:var(--sunk);color:var(--ink-soft);font-size:12.5px;border-radius:0 4px 4px 0}
.state-list li{margin-bottom:2px}
table.sub td p.note{margin:6px 0 0;font-size:12.3px;color:var(--muted)}
table.sub td ul{margin:0;padding-left:16px}
table.sub td li+li{margin-top:3px}
table.mini{width:100%;border-collapse:collapse;font-size:12.6px;margin:2px 0}
table.mini th{text-align:left;font-weight:600;color:var(--muted);background:#FAF9F7;padding:4px 8px;border:1px solid var(--rule)}
table.mini td{padding:4px 8px;border:1px solid var(--rule);vertical-align:top;color:var(--ink-soft)}
table.mini td:first-child{width:44%;font-weight:500;color:var(--ink)}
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
figure.shot img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow);background:#fff;transition:transform .2s}figure.shot.modal img{width:auto;max-width:min(100%,400px);margin:0 auto}
figure.shot a:hover img{transform:translateY(-2px)}
figure.shot figcaption{margin-top:7px;font-size:12.8px;color:var(--muted)}
figure.shot figcaption b{color:var(--ink-soft)}
@media (max-width:760px){.shots{grid-template-columns:1fr}}
table.spec li ol{margin:6px 0 2px;padding-left:20px}
table.spec li ol li{margin-top:4px}
@media (max-width:820px){table.spec>tbody>tr>th{width:120px}}
footer{margin-top:64px;padding-top:22px;border-top:1px solid var(--rule);font-size:12.5px;color:var(--muted);max-width:74ch}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (max-width:760px){.wrap{margin:0;gap:0}.masthead,section.sec{border:0;border-radius:0;box-shadow:none;min-height:0;padding:24px 16px 48px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

.sw.stop{border-style:solid}
.doc-code{font-family:"IBM Plex Mono",monospace;font-size:12.5px;color:var(--chrome);margin-bottom:10px}
.doc-kind{margin-top:10px;font-size:17px;color:var(--muted);font-weight:500}
.meta{margin-top:24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));border:1px solid var(--rule);border-radius:10px;background:var(--surface);overflow:hidden}
.masthead h1{text-align:center;white-space:nowrap;font-size:22.5px}
/* figures, screenshots and their captions sit centred on the sheet */
.fig figcaption,figure.shot figcaption{text-align:center}
.shots{justify-items:center}
.shots>.shot:not(.wide):only-child,.shots>.shot:not(.wide):last-child:nth-child(odd){grid-column:1/-1;justify-self:center;width:100%;max-width:min(100%,560px)}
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
table.dt{width:auto;margin:6px 0 2px;border-collapse:collapse;font-size:12.5px}
table.dt th,table.br table.dt td{width:auto;padding:4px 10px;border:1px solid var(--rule);text-align:left;vertical-align:top;white-space:normal;font-family:inherit;font-size:inherit;font-weight:400;color:var(--ink-soft)}
table.dt th{background:#F7F6F3;font-weight:600;color:var(--ink)}
table.br table.dt td:last-child{font-weight:600;color:var(--ink)}
figure.fig{padding-top:14px}
figure.fig figcaption{margin-top:8px;font-size:12.8px;color:var(--muted);overflow:visible}
figure.fig figcaption b{color:var(--ink-soft)}
.entity{margin-top:20px}
.entity h4{margin:0 0 2px}
.entity p{font-size:12.8px;color:var(--muted);margin-bottom:6px}
table.dm td:first-child{font-weight:600;color:var(--ink);width:16%}.dm-foot{margin:8px 0 0;font-size:12.8px;color:var(--muted)}
table.dm td:nth-child(2),table.dm td:nth-child(3):not(:last-child){white-space:nowrap}table.dm .enum-vals{white-space:normal;max-width:200px;font-size:12.3px;line-height:1.5;color:var(--muted);margin-top:3px}.car{position:relative;margin-top:8px}.car-vp{overflow:hidden}.car-track{display:flex;transition:transform .35s cubic-bezier(.2,.7,.3,1)}.car-track>figure{flex:0 0 100%;min-width:100%;margin:0;padding-top:8px;animation:none}.car-btn{position:absolute;top:45%;transform:translateY(-50%);width:36px;height:36px;border-radius:50%;border:1px solid var(--rule-strong);background:var(--surface);color:var(--chrome);font-size:20px;line-height:1;cursor:pointer;box-shadow:var(--shadow);z-index:2;display:flex;align-items:center;justify-content:center;padding:0}.car-prev{left:10px}.car-next{right:10px}.car-btn:hover:not(:disabled){background:var(--sunk);border-color:var(--chrome-soft);color:var(--chrome)}.car-btn:disabled{opacity:.3;cursor:default}.car-dots{display:flex;gap:7px;justify-content:center;margin-top:10px}.car-dots span{width:8px;height:8px;border-radius:50%;background:var(--rule-strong);cursor:pointer}.car-dots span.on{background:var(--chrome)}
table.dm th:last-child,table.dm td:last-child{width:38%;min-width:220px}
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
</style>
<div class="gloss-fab">
  <button type="button" class="gloss-btn" id="glossBtn" aria-expanded="false" aria-controls="glossPanel">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.5 3.2H19.7v17H6.5a2.1 2.1 0 0 1 0-4.2H19.7"/><path d="M6.5 3.2a2.1 2.1 0 0 0-2.1 2.1v12.9a2.1 2.1 0 0 0 2.1 2.1"/><path d="M9 8.5h7.5M9 11.9h5"/></svg>
    <span>Glossary</span>
  </button>
  <div class="gloss-panel" id="glossPanel" hidden>
    <b>Definitions &amp; Acronyms</b>
    <div class="gloss-search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" id="glossQ" placeholder="Search terms" aria-label="Search definitions and acronyms" autocomplete="off"></div>
    <dl id="glossList">{GLOSS_DL}</dl>
    <p class="gloss-empty" id="glossEmpty" hidden>No matching term.</p>
  </div>
</div>
<script>
(function(){
  var b=document.getElementById('glossBtn'),p=document.getElementById('glossPanel');
  if(!b||!p)return;
  function set(open){b.setAttribute('aria-expanded',open?'true':'false');p.hidden=!open;}
  var q=document.getElementById('glossQ'),empty=document.getElementById('glossEmpty');
  var dts=[].slice.call(p.querySelectorAll('dt'));
  q.addEventListener('input',function(){
    var t=q.value.trim().toLowerCase(),n=0;
    dts.forEach(function(dt){var dd=dt.nextElementSibling;
      var hit=!t||(dt.textContent+' '+dd.textContent).toLowerCase().indexOf(t)>-1;
      dt.hidden=dd.hidden=!hit;if(hit)n++;});
    empty.hidden=n>0;
  });
  b.addEventListener('click',function(e){e.stopPropagation();set(p.hidden);if(!p.hidden)q.focus();});
  document.addEventListener('click',function(e){if(!p.hidden&&!p.contains(e.target)&&!b.contains(e.target))set(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!p.hidden){set(false);b.focus();}});
})();
</script>
<div class="wrap">
'''

SHELL_TAIL = r'''
</div>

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
</script>

<div class="lightbox" id="lightbox" hidden><img alt=""></div>
<style>
.lightbox{position:fixed;inset:0;z-index:80;background:rgba(20,19,17,.85);display:flex;align-items:center;justify-content:center;padding:28px;cursor:zoom-out}
.lightbox[hidden]{display:none}
.lightbox img{max-width:96%;max-height:96%;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);background:#fff}
figure a:has(img){cursor:zoom-in}a.zoom{cursor:zoom-in;display:block}figcaption a{cursor:pointer}
figure.fig .canvas{cursor:zoom-in}
.lightbox .lb-svg{width:min(96vw,1500px);height:auto;max-height:94vh;background:#fff;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);padding:18px;box-sizing:border-box}.lightbox .lb-nav{position:fixed;top:50%;transform:translateY(-50%);width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:rgba(0,0,0,.45);color:#fff;font-size:26px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;z-index:81;padding:0}.lightbox .lb-prev{left:22px}.lightbox .lb-next{right:22px}.lightbox .lb-nav:hover:not(:disabled){background:rgba(255,255,255,.22);border-color:rgba(255,255,255,.6)}.lightbox .lb-nav:disabled{opacity:.3;cursor:default}
@media print{.lightbox{display:none}}
</style>
<script>
(function(){var lb=document.getElementById('lightbox'),im=lb.querySelector('img');
var gal=null,gi=0;
var prev=document.createElement('button');prev.type='button';prev.className='lb-nav lb-prev';prev.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>';
var next=document.createElement('button');next.type='button';next.className='lb-nav lb-next';next.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>';
lb.appendChild(prev);lb.appendChild(next);
function sync(){var has=!!(gal&&gal.length>1);prev.style.display=has?'':'none';next.style.display=has?'':'none';
if(has){prev.disabled=gi===0;next.disabled=gi===gal.length-1}}
function openAt(n){gi=Math.max(0,Math.min(gal.length-1,n));var g=gal[gi];im.src=g.src;im.alt=g.alt||'';sync()}
function show(){lb.hidden=false;document.body.style.overflow='hidden';try{parent.postMessage({sentritecLightbox:true},'*')}catch(err){}}
document.addEventListener('click',function(e){
var a=e.target.closest('figure a, a.zoom');
if(a){var img=a.querySelector('img');if(!img)return;e.preventDefault();
var track=a.closest('.car-track');
if(track){gal=Array.prototype.slice.call(track.querySelectorAll('figure a img'));gi=gal.indexOf(img)}else{gal=null}
im.src=img.src;im.alt=img.alt||'';im.style.display='';sync();show();return}
var cv=e.target.closest('figure.fig .canvas');
if(cv){var svg=cv.querySelector('svg');if(!svg)return;var cl=svg.cloneNode(true);cl.setAttribute('class','lb-svg');im.style.display='none';gal=null;sync();lb.appendChild(cl);show()}
});
prev.addEventListener('click',function(e){e.stopPropagation();if(gal)openAt(gi-1)});
next.addEventListener('click',function(e){e.stopPropagation();if(gal)openAt(gi+1)});
function close(){lb.hidden=true;im.removeAttribute('src');im.style.display='';gal=null;var cl=lb.querySelector('.lb-svg');if(cl)cl.remove();document.body.style.overflow='';try{parent.postMessage({sentritecLightbox:false},'*')}catch(err){}}
lb.addEventListener('click',close);
document.addEventListener('keydown',function(e){
if(lb.hidden)return;
if(e.key==='Escape')close();
if(gal&&e.key==='ArrowRight')openAt(gi+1);
if(gal&&e.key==='ArrowLeft')openAt(gi-1);
});
})();
</script>

<div class="page-badge" id="page-badge" aria-hidden="true">Page 1</div>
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
</script>
<script>
/* Masthead title always sits on one line: shrink it until it fits the sheet. */
(function(){var h=document.querySelector('.masthead h1');if(!h)return;
function fit(){h.style.fontSize='';var s=parseFloat(getComputedStyle(h).fontSize);
while(h.scrollWidth>h.clientWidth&&s>13){s-=0.5;h.style.fontSize=s+'px'}}
fit();if(document.fonts&&document.fonts.ready){document.fonts.ready.then(fit)}
addEventListener('resize',fit);})();
</script>
<script>
(function(){var k='srs.scroll:'+location.pathname;
if(!location.hash)try{var y=parseFloat(localStorage.getItem(k));if(!isNaN(y)&&y>0)requestAnimationFrame(function(){window.scrollTo(0,y)})}catch(e){}
var t;addEventListener('scroll',function(){clearTimeout(t);t=setTimeout(function(){try{localStorage.setItem(k,window.scrollY)}catch(e){}},150)},{passive:true})
})();
</script>
<div class="zoom-ctl" id="zoom-ctl" aria-label="Zoom">
  <button type="button" id="zoom-out" title="Zoom out">−</button>
  <button type="button" id="zoom-val" title="Reset zoom">100%</button>
  <button type="button" id="zoom-in" title="Zoom in">+</button>
</div>
<style>
.zoom-ctl{position:fixed;right:18px;bottom:18px;z-index:60;display:flex;align-items:stretch;background:#fff;border:1px solid var(--rule);border-radius:999px;box-shadow:0 2px 12px rgba(25,25,25,.10);overflow:hidden}
.zoom-ctl button{border:0;background:none;cursor:pointer;font-family:"IBM Plex Mono",monospace;font-size:14px;color:var(--ink-soft);padding:8px 13px;line-height:1}
.zoom-ctl button:hover{background:var(--surface-sunk);color:var(--ink)}
#zoom-val{font-size:11.5px;min-width:54px;text-align:center;border-left:1px solid var(--rule);border-right:1px solid var(--rule)}
@media print{.zoom-ctl{display:none}.wrap{zoom:1!important}}
</style>
<script>
(function(){var w=document.querySelector('.wrap');if(!w)return;
var K='srs.zoom',z=parseFloat(localStorage.getItem(K))||1;
function apply(){z=Math.min(1.6,Math.max(0.6,Math.round(z*10)/10));w.style.zoom=z;
document.getElementById('zoom-val').textContent=Math.round(z*100)+'%';
try{localStorage.setItem(K,z)}catch(e){}}
document.getElementById('zoom-in').addEventListener('click',function(){z+=0.1;apply()});
document.getElementById('zoom-out').addEventListener('click',function(){z-=0.1;apply()});
document.getElementById('zoom-val').addEventListener('click',function(){z=1;apply()});
apply();
})();
</script>
<script>document.querySelectorAll(".car").forEach(function(car){var track=car.querySelector(".car-track");var slides=track.children.length;var prev=car.querySelector(".car-prev"),next=car.querySelector(".car-next");var dots=car.querySelectorAll(".car-dots span");var i=0;function go(n){i=Math.max(0,Math.min(slides-1,n));track.style.transform="translateX(-"+(i*100)+"%)";prev.disabled=i===0;next.disabled=i===slides-1;dots.forEach(function(d,k){d.classList.toggle("on",k===i)});}prev.addEventListener("click",function(){go(i-1)});next.addEventListener("click",function(){go(i+1)});dots.forEach(function(d,k){d.addEventListener("click",function(){go(k)})});go(0);});</script>''' + ASSISTANT + r'''</body></html>'''

# ================================================================ PAGE (no edits needed below)
def li(t):
    if t.startswith('[KIV] '):
        return f'<li>{t[6:]}</li>'
    return f'<li>{t}</li>'

def table(headers, rows, cls='sub', merge_first=False):
    # merge_first: consecutive rows sharing the first cell share it via rowspan.
    body, i, rows = [], 0, list(rows)
    while i < len(rows):
        r = rows[i]
        cls_ = ''
        span = 1
        if merge_first:
            while i + span < len(rows) and rows[i + span][0] == r[0]:
                span += 1
        first = f'<td rowspan="{span}">{r[0]}</td>' if span > 1 else f'<td>{r[0]}</td>'
        body.append(f'<tr{cls_}>' + first + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>')
        for j in range(1, span):
            rj = rows[i + j]
            body.append('<tr class="cont">' + ''.join(f'<td>{c}</td>' for c in rj[1:]) + '</tr>')
        i += span
    return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join(body) + '</tbody></table>')

def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

FIG = [len(CONCEPT_FIGURES)]  # concept figures in the module box take Figure 1..n
CAPTURE_SCALE = 2   # screenshots are captured at 2x (capture_srs_ui.py SCALE)

def image_width(path):
    """Pixel width of a WebP or PNG, read from its header. None if unknown."""
    try:
        with open(path, 'rb') as fh:
            h = fh.read(32)
    except OSError:
        return None
    if h[:8] == b'\x89PNG\r\n\x1a\n':
        return int.from_bytes(h[16:20], 'big')
    if h[:4] == b'RIFF' and h[8:12] == b'WEBP':
        if h[12:16] == b'VP8 ':
            return int.from_bytes(h[26:28], 'little') & 0x3FFF
        if h[12:16] == b'VP8L':
            return 1 + (int.from_bytes(h[21:23], 'little') & 0x3FFF)
        if h[12:16] == b'VP8X':
            return 1 + int.from_bytes(h[24:27], 'little')
    return None

def shot(file, caption, cls=''):
    FIG[0] += 1
    # A pop-up is shown at the size it has on screen, never stretched to the
    # column: a small confirmation blown up to 560px reads as oversized.
    size = ''
    if 'wide' not in cls:
        w = image_width(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), UI_DIR, file))
        if w:
            size = f' style="width:{w // CAPTURE_SCALE}px;max-width:100%;margin:0 auto"'
    return (f'<figure class="shot {cls}"><a href="{UI_DIR}/{file}" target="_blank" rel="noopener">'
            f'<img src="{UI_DIR}/{file}" alt="{esc(caption)}" loading="lazy"{size}></a>'
            f'<figcaption><b>Figure {FIG[0]}</b> — {esc(caption)}</figcaption></figure>')

NAV = [('s1', '1', 'Introduction', [('n1-1', '1.1', 'Purpose'), ('n1-2', '1.2', 'Scope')]),
       ('s2', '2', 'System Overview', [('n2-1', '2.1', 'Product Perspective'), ('n2-2', '2.2', 'User Roles'),
                                       ('n2-3', '2.3', 'Assumptions &amp; Constraints')]),
       ('s3', '3', 'Module Specification', [('n3-1', '3.1', 'Purpose'), ('n3-2', '3.2', 'Actors'),
                                            ('frs', '3.3', 'Functional Requirements')]),
       ('frs', '3.3', 'Functional Requirements',
        [(f"fr-{i + 1:02d}", FRS[fg['id']]['fid'], esc(FRS[fg['id']]['name'])) for i, fg in enumerate(figures)])]

gloss_dl = ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in GLOSSARY)
parts = [SHELL_HEAD.replace('{GLOSS_DL}', gloss_dl).replace(
    '<title>ST220926-1 - Sentritec One - (Dashboard) SRS</title>', f'<title>{DOC_TITLE_PLAIN}</title>')]

toc = ['<div class="toc-title">Table of Contents</div>']
for a, n, t, kids in NAV[:3]:
    toc.append(f'<a href="#{a}"><span class="k">{n}</span>{t}</a>')
    for ka, kn, kt in kids:
        toc.append(f'<a href="#{ka}" class="sub"><span class="k">{kn}</span>{kt}</a>')
for ka, kn, kt in NAV[3][3]:
    toc.append(f'<a href="#{ka}" class="sub2"><span class="k">{kn}</span>{kt}</a>')
parts.append(f'''<header class="masthead">
  <h1>{DOC_TITLE}</h1>
  <p class="meta-line">{esc(BYLINE)}</p>
  <nav class="toc" aria-label="Table of Contents">{''.join(toc)}</nav></header>''')

# 1 Introduction
parts.append(f'''<section class="sec" id="s1"><h2><span class="num">1</span>Introduction</h2>
<h3 id="n1-1"><span class="num">1.1</span>Purpose</h3><p class="body">{PURPOSE}</p>
<h3 id="n1-2"><span class="num">1.2</span>Scope</h3>
<ul class="body">{''.join(li(x) for x in SCOPE)}</ul>
</section>''')

# 2 System Overview
parts.append(f'''<section class="sec" id="s2"><h2><span class="num">2</span>System Overview</h2>
<h3 id="n2-1"><span class="num">2.1</span>Product Perspective</h3><p class="body">{PERSPECTIVE}</p>
{shot(*OVERVIEW_SHOT) if OVERVIEW_SHOT else ''}
<h3 id="n2-2"><span class="num">2.2</span>User Roles</h3>
<p class="hint">Every role that interacts with this module and what it does here.</p>
{table(['Role', 'Primary responsibilities'], ROLES)}
<h3 id="n2-3"><span class="num">2.3</span>Assumptions &amp; Constraints</h3>
<ul class="body">{''.join(li(x) for x in CONSTRAINTS)}</ul>
</section>''')

# 3 Module Specification
if not CONCEPT_FIGURES:
    print('  ! no concept figure in the module box - every SRS needs one or two (see CONCEPT_FIGURES)')
concept_figs = ''.join(
    f'<figure class="fig" id="fig-{i + 1}" style="margin:18px 0 0">'
    f'<div class="canvas" style="max-width:660px;margin:0 auto;padding:18px">{svg}</div>'
    f'<figcaption><b>Figure {i + 1}</b> — {esc(cap)}</figcaption></figure>'
    for i, (svg, cap) in enumerate(CONCEPT_FIGURES))
parts.append(f'''<section class="sec" id="s3"><h2><span class="num">3</span>Module Specification</h2>
<div class="module"><h3>{esc(MODULE_QUESTION)}</h3>{MODULE_INTRO}{concept_figs}</div>
<h3 id="n3-1"><span class="num">3.1</span>Purpose</h3><p class="body">{MODULE_PURPOSE}</p>
<h3 id="n3-2"><span class="num">3.2</span>Actors</h3>
{table(['Role', 'Interaction', 'Where'], ACTORS, merge_first=True)}
<h3 id="frs"><span class="num">3.3</span>Functional Requirements</h3>
</section>''')

# one sheet per functional requirement: table, diagram, screens, data model, rules
legend = ''.join(f'<span><i class="sw {k}"></i>{esc(v)}</span>' for k, v in LEGEND)
BR = [0]
for i, fg in enumerate(figures):
    fr = FRS[fg['id']]
    rows = [('Actor', fr['actor']), ('Surface', fr['surface']), ('Trigger', fr['trigger']),
            # A one-item list renders as plain text — no lone bullet.
            ('Preconditions', ul(fr['pre']) if len(fr['pre']) > 1 else fr['pre'][0]),
            # A string passes through as-is — used when the steps carry their own headed sub-lists.
            ('Main steps', fr['steps'] if isinstance(fr['steps'], str) else ol(fr['steps'])),
            ('Postcondition', fr['post']),
            ('Alternate paths', (ul(fr['alt']) if len(fr['alt']) > 1 else fr['alt'][0])
                                if fr.get('alt') else '&mdash;')]
    # Error paths: input is invalid or missing, or the action is refused
    # or blocked — nothing is saved or done. Shown only when listed.
    if fr.get('err'):
        rows.append(('Error paths', ul(fr['err']) if len(fr['err']) > 1 else fr['err'][0]))
    body = ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in rows)
    # A linear FR has no flow diagram; it must not consume a figure number.
    fig_html = ''
    if fg['svg']:
        FIG[0] += 1
        fig_html = (f'<figure class="fig" style="animation-delay:{0.04 * i:.2f}s">'
                    f'<div class="flow-card"><div class="canvas">{fg["svg"]}</div>'
                    f'<div class="legend" style="margin:14px 0 4px">{legend}</div></div>'
                    f'<figcaption><b>Figure {FIG[0]}</b> — {esc(fr["name"])} — flow</figcaption></figure>')

    shots = ''.join(shot(*u) for u in UI.get(fg['id'], []))
    shots_html = f'<p class="ui-label">SCREENS</p><div class="shots">{shots}</div>' if shots else ''

    # An entity may carry its own headers as a 4th element. Default is the
    # form-style set; list/record entities use Field/Type/Filter/Rules.
    def _ent(e):
        nm, note, rws = e[0], e[1], e[2]
        hdrs = e[3] if len(e) > 3 else ['Field', 'Type', 'Required', 'Default', 'Rules']
        foot = f'<p class="dm-foot">{e[4]}</p>' if len(e) > 4 else ''
        # slug id so prose can deep-link an entity table ("see ...")
        import re as _slugre
        slug = _slugre.sub(r'[^a-z0-9]+', '-', _slugre.sub(r'<[^>]*>', '', nm).lower()).strip('-')
        return (f'<div class="entity"><h4 id="ent-{slug}">{esc(nm)}</h4><p>{note}</p><div style="overflow-x:auto">'
                + table(hdrs, rws, 'sub dm') + '</div>' + foot + '</div>')
    # A table with a Required column specifies a form's inputs, not a
    # stored record — label the section accordingly.
    def _kind(e):
        nm = e[0].lower()
        return 'FORM FIELDS' if ('form' in nm or 'spreadsheet' in nm or 'file' in nm) else 'DATA MODEL'
    ents, last_kind = '', None
    for e in DATA_MODEL.get(fg['id'], []):
        k = _kind(e)
        if k != last_kind:
            ents += f'<p class="ui-label">{k}</p>'
            last_kind = k
        ents += _ent(e)
    data_html = ents

    brs = []
    for case, beh in RULES.get(fg['id'], []):
        BR[0] += 1
        brs.append((f'<span id="br-{BR[0]:02d}">BR-{BR[0]:02d}</span>', esc(case), beh))
    rules_html = ('<p class="ui-label">BUSINESS RULES</p><div style="overflow-x:auto">'
                  + table(['ID', 'Rule', 'Behaviour'], brs, 'sub br') + '</div>') if brs else ''

    parts.append(f'''<section class="sec flow-sheet"><div class="flow-block" id="{fg['id']}">
<h4 id="fr-{i + 1:02d}"><span class="fid">{fr['fid']}</span>{esc(fr['name'])}</h4>
<p class="claim">{fr['claim']}</p>
{fig_html}<div style="margin-top:12px;overflow-x:auto"><table class="spec flow"><thead><tr><th>Field</th><th>Details</th></tr></thead><tbody>{body}</tbody></table></div>
{shots_html}
{data_html}
{rules_html}
</div></section>''')

# sticky contents bar, then the shell's styles and scripts
bar = ['<div class="toc-bar" id="toc-bar"><div class="in"><span class="lbl">Contents</span>']
for a, n, t, kids in NAV:
    menu = ''.join(f'<a href="#{ka}"><span class="k">{kn}</span>{kt}</a>' for ka, kn, kt in kids)
    bar.append(f'<span class="tb-item"><a href="#{a}"><span class="k">{n}</span>{t}</a>'
               f'<span class="tb-menu">{menu}</span></span>')
bar.append('</div></div>')
parts.append(''.join(bar))
parts.append(SHELL_TAIL)

import os, sys, base64, mimetypes
args = [a for a in sys.argv[1:] if not a.startswith('-')]
inline = '--inline' in sys.argv          # embed the screenshots, for a single sendable file
here = os.path.dirname(os.path.abspath(__file__))
out = args[0] if args else os.path.join(here, 'srs.html')
html = '\n'.join(parts)
if inline:
    base = os.path.dirname(os.path.abspath(out)) or here
    def embed(m):
        path = os.path.join(base, m.group(1))
        if not os.path.exists(path):
            print('  ! missing', m.group(1)); return m.group(1)
        kind = mimetypes.guess_type(path)[0] or 'image/webp'
        return 'data:' + kind + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()
    import re as _re
    html = _re.sub(r'(' + _re.escape(UI_DIR) + r'/[^"\']+)', embed, html)
# --- style gate -------------------------------------------------------------
# The writing rules are mechanical here so a banned word cannot reach the
# page. Scans the DOCUMENT CONTENT block above and exits without writing
# if anything fails. See docs/srs/_srs_style.py.
_here = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:0] = [_here, _os.path.join(_here, '..')]   # beside this file, or docs/srs
import _srs_style
_src = open(_os.path.abspath(__file__), encoding='utf-8').read().splitlines()
_srs_style.check(_os.path.abspath(__file__),
                 next(n for n, l in enumerate(_src, 1) if l.startswith('# =') and 'DOCUMENT CONTENT' in l),
                 next(n for n, l in enumerate(_src, 1) if l.startswith('# Page shell')))

import _last_updated
import _changelog
html = _changelog.apply(html, out, _last_updated.TOKEN)   # confirmed SRSs only; see _changelog.py
html = _last_updated.stamp(html, out)
open(out, 'w', encoding='utf-8').write(html)
print('ok', out, f'({len(html)//1024} KB)')
