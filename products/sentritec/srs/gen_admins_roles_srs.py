#!/usr/bin/env python3
"""Sentritec SRS — Admins, Roles & Permissions. One page per functional
requirement, each with its diagram, screens, data model and business rules.

Run:
    python gen_admins_roles_srs.py admins-roles-srs.html            # screenshots read from ui/
    python gen_admins_roles_srs.py admins-roles-srs.html --inline   # one self-contained file
Built from .claude/skills/write-srs/assets/template.py. Edit this file, never the HTML.
"""
import html
# Shared in-document AI assistant widget (dummy, scripted). Lives in
# docs/assistant/ — edit it there and every SRS picks it up on the next run.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(
    _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'assistant'))
try:
    from assistant_widget import ASSISTANT
except ImportError:          # pm-documentation has no Otus widget
    ASSISTANT = ''
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from _glossary import glossary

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


# ================================================================ DOCUMENT CONTENT
# ----------------------------------------------------------------------------
# Generated from gen_srs_template.py. Edit this block, not the page below.
# Conventions: one FR per behaviour; plain product language; 1.1 starts
# "This document specifies ...", 3.1 starts "To ..."; anything unsettled is
# written as ordinary prose. Diagrams: keep the first line of a node short, and use
# via='down' only when both nodes sit in the same column.
# ----------------------------------------------------------------------------

MODULE = 'Admins, Roles & Permissions'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST220926-3 - SentriTec One - (Admins, Roles &amp; Permissions) SRS'
DOC_TITLE_PLAIN = 'ST220926-3 - SentriTec One - (Admins, Roles & Permissions) SRS'
from _last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = 'Prepared (by Siti Aisyah) 22/09/2026; Last Updated ' + LAST_UPDATED

B = '→'
# No KIV marking: an unsettled point is written as ordinary prose, naming what
# is undecided. The helper is a no-op, kept only so an older copy still runs.
KIV = lambda t: t

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Admins &amp; Roles module of Sentritec One: the admin list, the roles list, '
           'the permissions each role grants, and how a role is created and assigned.')
SCOPE = [
    '<b>Admins:</b> the admin list, making an existing user an admin, changing the role an admin holds, and removing an admin.',
    '<b>Roles:</b> the roles list, and creating, editing or deleting a role.',
    '<b>Permissions:</b> the modules a role has access to, the actions it allows, and the personal information the role may see and change.',
    '<b>Assignment:</b> assigning a role to an admin or to a user who is not yet an admin, and removing it.',
    '<b>Notifications:</b> the email and the app notification a user receives when they are made an admin, their role changes, or their admin role is removed.',
]
# Stated after the list, as exclusions rather than coverage.
SCOPE_NOTE = ('Adding users, groups and credentials, and making a user an admin from Add User or Edit User, are specified separately, in the '
              '<a href="org-admin-users-srs.html" style="color:var(--chrome);font-weight:500;'
              'text-decoration:underline;text-underline-offset:2px">Users &amp; User Groups SRS</a>.')
# Every SRS shares one glossary — see _glossary.py.
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. Admins &amp; Roles is where '
               'an organisation determines who may operate the portal and which parts of it each admin has access to. It grants portal '
               'rights only; door access is never part of an admin role and is managed in the Users module.')
OVERVIEW_SHOT = None
ROLES = [
    ('Full Access Admin', 'Has access to every module. The only role that can assign Full Access Admin, or change or remove an admin who holds it. Cannot be edited or deleted.'),
    ('Admin holding a custom role', 'Has access only to the modules their role allows, and the permissions it grants within them. '
     'A role that allows Admins or Roles &amp; Permissions can manage admins or roles, within the limits in <a href="#br-22">BR-22</a>.'),
    ('User (not an admin)', 'Has no portal access. Appears in Admins &amp; Roles only as a candidate when an admin is being added.'),
]
CONSTRAINTS = [
    'The module is not available in the Sentritec Pass app.',
    'An admin holds exactly one role at a time. Roles are not cumulative and cannot be combined.',
    'A role grants portal permissions only. It never grants door access, credentials or access to the Sentritec Pass app.',
    'Full Access Admin cannot be renamed, modified or deleted.',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_QUESTION = 'Who has access to the web portal?'
MODULE_INTRO = (
    '<p class="body">Door access and portal access are separate rights. This module manages the second: '
    'who may sign in to Sentritec One, and which parts of it they may access.</p>'
    '<p class="body" style="margin-top:10px">Each admin holds exactly one admin role, and the role lists the '
    'modules it has access to and the actions it allows. For example, Ali is:</p>'
    '<ul class="body" style="margin-top:4px"><li>a user in <b>Finance</b>, which opens doors for him \u2014 managed in the Users module</li>'
    '<li>an admin holding <b>Full Access Admin</b>, which gives him access to every module of the portal — managed here, in Settings &rarr; Admins &amp; Roles</li></ul>'
)
CONCEPT_FIG = '<svg viewBox="0 0 720 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="An admin holds one role; the role determines which modules of the portal they may access. Some of the modules are shown." font-family="IBM Plex Sans, sans-serif" style="min-width:0"><text x="100" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">ADMIN</text><text x="360" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">ROLE</text><text x="600" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">PORTAL MODULES</text><circle cx="100" cy="130" r="11" fill="#191919"/><path d="M83 167 a17 17 0 0 1 34 0 z" fill="#191919"/><text x="100" y="196" text-anchor="middle" font-size="13" fill="#191919" font-weight="600">Ali</text><path d="M140 150 L280 150" stroke="#CFCBC2" stroke-width="2" fill="none"/><text x="205" y="138" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="1.5" fill="#6E6B66">HOLDS ONE</text><rect x="280" y="123" width="160" height="54" rx="10" fill="none" stroke="#8389B5" stroke-width="1.8"/><text x="360" y="147" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Full Access Admin</text><text x="360" y="163" text-anchor="middle" font-size="10.5" fill="#6E6B66">a named set of permissions</text><path d="M440 150 L530 77" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="530" y="58" width="150" height="38" rx="10" fill="none" stroke="#191919" stroke-width="1.6"/><text x="605" y="82" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Users</text><path d="M440 150 L530 135" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="530" y="116" width="150" height="38" rx="10" fill="none" stroke="#191919" stroke-width="1.6"/><text x="605" y="140" text-anchor="middle" font-size="11" fill="#3E3E3C">Doors / Access Levels</text><path d="M440 150 L530 193" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="530" y="174" width="150" height="38" rx="10" fill="none" stroke="#191919" stroke-width="1.6"/><text x="605" y="198" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Devices</text><path d="M440 150 L530 251" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="530" y="232" width="150" height="38" rx="10" fill="none" stroke="#191919" stroke-width="1.6"/><text x="605" y="256" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Settings</text><text x="605" y="290" text-anchor="middle" font-size="15" fill="#6E6B66" letter-spacing="2">&#8230;</text><text x="487" y="108" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="1.5" fill="#6E6B66">GRANTS</text></svg>'
MODULE_PURPOSE = ('To let the admin grant portal access to an existing user, remove it, and control which modules each role can access.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('Full Access Admin', 'View', 'The <b>Admins</b> and <b>Roles &amp; Permissions</b> tabs, every role, and the admins holding each role.'),
    ('Full Access Admin', 'Create / edit', 'Admins, roles, the permissions on a role, and which admins hold it.'),
    ('Admin holding a custom role', 'View', 'Only the modules their own role has access to.'),
    ('Admin holding a custom role', 'Create / edit', 'Admins, if their role allows Admins. Roles, if their role allows Roles &amp; Permissions. Both within the limits in <a href="#br-22">BR-22</a>.'),
    ('User being promoted', 'Receive notification', 'An email (<a href="../mailers/admin-access-granted.html" target="_blank" rel="noopener">Admin Access Granted</a>, <a href="../mailers/admin-role-changed.html" target="_blank" rel="noopener">Admin Role Changed</a> or <a href="../mailers/admin-access-removed.html" target="_blank" rel="noopener">Admin Access Removed</a>) and a notification in the Sentritec Pass app. They sign in with the account they already have. See <a href="#br-05">BR-05</a>.'),
]
FRS_HINT = ('Seven requirements: FR-01 to FR-03 cover the admins, FR-04 to FR-07 cover the roles. Each has its own '
            'screens, records and rules; a flow diagram appears only where the flow branches.')

# ---------------------------------------------------------------- diagrams, one per FR
figures = []

# FR-01, FR-02 and FR-04 to FR-06 are linear — no flow diagram.
figures.append(dict(id='fr1', svg=None))
figures.append(dict(id='fr2', svg=None))

# FR-03 is linear — no flow diagram.
figures.append(dict(id='fr3', svg=None))

figures.append(dict(id='fr4', svg=None))
figures.append(dict(id='fr5', svg=None))
figures.append(dict(id='fr6', svg=None))

f = Flow(['System role', 'Edit', 'Delete'], 5)
f.n('s_row', 0, 0, ['Full Access Admin', 'row'], 'start')
f.n('s_view', 1, 0, ['More actions offers', 'Assign admin only'], 'stop')
f.n('s_end', 2, 0, ['Assigned Admin pane', 'only holders change'], 'ok')

f.n('e_menu', 0, 1, ['Edit role clicked'], 'start')
f.n('e_edit', 1, 1, ['Name, permissions', 'or holders changed'], 'step')
f.n('e_save', 2, 1, ['Save clicked'], 'system')
f.n('e_end', 3, 1, ['Applies to holders', 'at once'], 'ok')

f.n('d_menu', 0, 2, ['Delete role clicked'], 'start')
f.n('d_go', 1, 2, ['Confirmation asked', 'what happens to holders'], 'alt')
f.n('d_end', 2, 2, ['Role leaves the list'], 'ok')

f.e('s_row', 's_view'); f.e('s_view', 's_end')
f.e('e_menu', 'e_edit'); f.e('e_edit', 'e_save'); f.e('e_save', 'e_end')
f.e('d_menu', 'd_go'); f.e('d_go', 'd_end')
figures.append(dict(id='fr7', svg=f.render('The system role can only be viewed; a custom role can be edited, which applies to its holders at once, or deleted behind a confirmation.')))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View admin list',
    claim='A Full Access Admin can see every admin in one table — their name, email and admin role. The Admins list answers who operates the portal, not who opens doors; door access is managed in the Users module.',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin opens the <b>Admins</b> tab in Settings &rarr; Admins &amp; Roles.',
    pre=['The admin is signed in and their role allows Settings &rarr; Admins.'],
    steps=['Admin opens Settings &rarr; Admins &amp; Roles and clicks the <b>Admins</b> tab, beside Roles &amp; Permissions.',
           'Admin narrows the list with a column filter.',
           'Admin clicks a name to open that user&rsquo;s details page.'],
    post='&mdash;',
    alt=[f'The admin clicks the back arrow on the user&rsquo;s details page {B} the <b>Admins</b> tab opens, not the Users list.']),

 'fr2': dict(fid='FR-02', name='Add / edit admin',
    claim='A Full Access Admin can grant portal access to an existing user by giving them an admin role, and can later '
          'change which role an admin holds. An admin’s name and email are changed in the Users module, not on the Admins tab.',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin uses one of two controls on the Admins tab:<ul>'
            '<li><b>Add Admin</b>, above the list.</li>'
            '<li>The <b>Edit admin</b> icon at the end of an admin&rsquo;s row, before the <b>Remove admin</b> icon.</li>'
            '</ul>',
    pre=['For <b>Add Admin</b>: the user already exists in Users and does not already hold portal access.',
         'For <b>Edit admin</b>: the admin exists on the Admins list.'],
    steps='<b>ADD ADMIN</b><ol>'
          '<li>Admin clicks <b>Add Admin</b>. The dialog opens with <b>Name</b>, <b>Email</b> and <b>Role</b> empty.</li>'
          '<li>Admin types three or more letters of the user&rsquo;s name.</li>'
          '<li>Admin selects the user from the list. Their <b>Email</b> is filled in and cannot be edited.</li>'
          '<li>Admin selects the <b>Role</b> the user will hold.</li>'
          '<li>Admin clicks <b>Add</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">EDIT ADMIN</b><ol>'
          '<li>Admin clicks the <b>Edit admin</b> icon on the admin&rsquo;s row. '
          'The dialog opens with the admin&rsquo;s <b>Name</b> and <b>Email</b> shown but not editable, and '
          '<b>Role</b> showing the role they hold.</li>'
          '<li>Admin selects a different <b>Role</b>.</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>',
    post='<ul><li><b>Add</b> &mdash; the user holds portal access under the selected role and is notified (<a href="#br-05">BR-05</a>).</li>'
         '<li><b>Save</b> &mdash; the admin holds the selected role, the <b>Admin Role</b> column shows it, and the admin is notified.</li></ul>',
    alt=[f'The role shown in <b>Edit Admin</b> is not changed {B} <b>Save</b> cannot be clicked.'],
    err=[f'In <b>Add Admin</b>, no user is selected in <b>Name</b>, or no option is selected in <b>Role</b> {B} <b>Add</b> remains disabled.',
         f'Ali holds a custom role {B} Full Access Admin is hidden from the <b>Role</b> options. See <a href="#br-22">BR-22</a>.',
         f'Ali holds a custom role {B} <b>Edit admin</b> is disabled on every row whose <b>Admin Role</b> is Full Access Admin. See <a href="#br-22">BR-22</a>.']),

 'fr3': dict(fid='FR-03', name='Remove admin',
    claim='A Full Access Admin can remove an admin. The user loses the admin role and cannot sign in to Sentritec One, but remains a user in Users with their door access, credentials and group memberships.',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin clicks the <b>Remove admin</b> icon at the end of an admin&rsquo;s row, after the <b>Edit admin</b> icon.'
            '<img src="ui/admins-roles/03-trigger-remove.webp" alt="Admin row icons, with the Remove admin icon marked" style="display:block;margin:6px 0 2px;max-width:200px;border:1px solid var(--rule);border-radius:8px;background:#fff">',
    pre=['The admin exists on the Admins list.'],
    steps=['Admin clicks the <b>Remove admin</b> icon on the admin&rsquo;s row.',
           'A confirmation is displayed.',
           'Admin clicks <b>Remove</b>. The row leaves the Admins list.'],
    post='The user no longer holds an admin role and cannot sign in to Sentritec One. They remain a user in Users and are notified (<a href="#br-05">BR-05</a>).',
    alt=[f'The admin cancels the confirmation {B} nothing changes.',
         f'The user is deleted from their details page instead {B} the <b>Admins</b> tab opens, and the user is no longer on the Admins list.'],
    err=[f'Ali holds a custom role {B} <b>Remove admin</b> is disabled on every row whose <b>Admin Role</b> is Full Access Admin. See <a href="#br-22">BR-22</a>.']),

 'fr4': dict(fid='FR-04', name='View roles list',
    claim='A Full Access Admin can see every role in one table \u2014 its name, how many permissions it grants, how many admins hold it, and who last modified it, and when. Each row has a view icon, then an <b>Assign admin</b> icon on the system role or a <b>More actions</b> icon on a custom role.',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin opens the <b>Roles &amp; Permissions</b> tab.',
    pre=['The admin is signed in and their role allows Settings &rarr; Roles &amp; Permissions.'],
    steps=['Admin opens Settings &rarr; Admins &amp; Roles. The <b>Roles &amp; Permissions</b> tab opens first.',
           'Admin clicks the view icon to open the role read-only.'],
    post='&mdash;',
    alt=[f'The role is <b>Full Access Admin</b> {B} a crown marks the name, and an <b>Assign admin</b> icon takes the place of the <b>More actions</b> icon. See <a href="#br-07">BR-07</a>.',
         f'No admin holds the role {B} the <b>Admin</b> count shows 0. The role can be given to an admin later from its <b>Assigned Admin</b> pane (<a href="#fr-06">FR-06</a>).']),

 'fr5': dict(fid='FR-05', name='Create role',
    claim='A Full Access Admin can create a role by naming it and selecting the modules and permissions it grants.',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin clicks <b>New Role</b> on the Roles &amp; Permissions tab.',
    pre=['The admin is on the Roles &amp; Permissions tab.'],
    steps=['Admin clicks <b>New Role</b>. The editor opens with every module and permission enabled.',
           'Admin types the <b>Role Name</b>.',
           'On <b>Modules</b>, admin toggles off a whole module, or expands one and unchecks the permissions the role should not have.',
           'On <b>Privacy &amp; Personal Info</b>, admin sets which personal fields the role may see and change.',
           'Admin clicks <b>Create</b>.'],
    post='The role is on the roles list. Its <b>Last Modified</b> shows the admin who created it, with the date and time.',
    alt=[f'A permission is hard to find {B} the search box narrows the list to modules and features matching what is typed.',
         f'The role grants few permissions {B} <b>Disable All</b> clears every module, and the admin checks only the ones the role needs. <b>Enable All</b> restores them.',
         f'A module is toggled off {B} the count on its card drops to zero and its permissions cannot be checked until it is toggled back on.',
         f'A permission is marked amber {B} granting it has a real-world consequence. See <a href="#br-11">BR-11</a>.',
         f'The admin clicks <b>Cancel</b> {B} nothing is created.'],
    err=[f'The <b>Role Name</b> is empty {B} the field is outlined in red and the role is not created.']),

 'fr6': dict(fid='FR-06', name='Assign role',
    claim='A Full Access Admin can set which admins hold a role from its Assigned Admin pane. Assigning a role to a user who is not yet an admin makes them one when the role is saved.',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin does one of:<ul>'
            '<li>Clicks the <b>Assign admin</b> icon on the system role, or <b>Assign admin</b> in a custom role&rsquo;s <b>More actions</b> menu. The role opens on its Assigned Admin pane, with its permissions read-only.'
            + '<div><img src="ui/admins-roles/06-trigger-assign-icon.webp" alt="Assign admin icon on the system role" style="max-width:85px;display:inline-block;vertical-align:top;margin:6px 10px 2px 0;border:1px solid var(--rule);border-radius:8px;background:#fff">'
            + '<img src="ui/admins-roles/06-trigger-assign-menu.webp" alt="Assign admin in the More actions menu" style="max-width:162px;display:inline-block;vertical-align:top;margin:6px 10px 2px 0;border:1px solid var(--rule);border-radius:8px;background:#fff"></div></li>'
            '<li>Opens an existing role and selects <b>Assigned Admin</b> in the left rail.'
            + '<img src="ui/admins-roles/06-trigger-pane.webp" alt="Assigned Admin in the role editor left rail" style="display:block;margin:6px 0 2px;max-width:240px;border:1px solid var(--rule);border-radius:8px;background:#fff"></li></ul>',
    pre=['The role already exists. The pane is not offered while a role is being created.'],
    steps=['Admin opens the role on its <b>Assigned Admin</b> pane. The admins holding the role are listed by name and email.',
           'Admin clicks the edit icon to change who holds the role.'
           + '<img src="ui/admins-roles/06-trigger-edit.webp" alt="Edit assigned admins icon" style="display:block;margin:6px 0 2px;max-width:56px;border:1px solid var(--rule);border-radius:8px;background:#fff">',
           'Admin searches for a user to assign the role to, or unchecks an admin to remove their admin access.',
           'Admin clicks <b>Save</b>.'],
    post='Every admin checked holds the role. Every admin unchecked no longer holds an admin role and cannot sign in to Sentritec One.',
    alt=[f'The role is <b>Full Access Admin</b> {B} the pane offers the same edit icon and <b>Save</b>, so who holds it can be changed. Its name and permissions remain locked. See <a href="#br-07">BR-07</a>.',
         f'No admin holds the role {B} the pane lists nobody.',
         f'The admin clicks <b>Cancel</b> {B} the assignment is not saved. See <a href="#br-14">BR-14</a>.',
         f'A user who is not an admin is given the role {B} they become an admin when the role is saved, and they are notified (<a href="#br-05">BR-05</a>).'],
    err=[f'Ali holds a custom role {B} <b>Assign admin</b> is disabled on the Full Access Admin row. See <a href="#br-22">BR-22</a>.',
         f'Ali holds a custom role {B} admins whose <b>Admin Role</b> is Full Access Admin are hidden from the search. See <a href="#br-22">BR-22</a>.']),

 'fr7': dict(fid='FR-07', name='Edit / delete role',
    claim='A Full Access Admin can edit or delete a custom role from its More actions menu. The menu also offers <b>Assign admin</b> (<a href="#fr-06">FR-06</a>).',
    actor='Full Access Admin',
    surface='Web',
    trigger='The admin opens the <b>More actions</b> menu on a custom role.',
    pre=['The role is a custom role, not the system role.'],
    steps='<b>EDIT ROLE</b><ol>'
          '<li>Admin opens the <b>More actions</b> menu and clicks <b>Edit role</b>.</li>'
          '<li>Admin renames the role, changes its permissions, or changes who holds it.</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE ROLE</b><ol>'
          '<li>Admin opens the <b>More actions</b> menu and clicks <b>Delete role</b>.</li>'
          '<li>A confirmation is displayed. If admins hold the role, it asks what happens to them.</li>'
          '<li>Admin clicks <b>Delete</b>. The role leaves the list.</li>'
          '</ol>',
    post='<ul><li><b>Edit role</b> &mdash; the role has the new name and permissions. Its <b>Last Modified</b> shows the admin who saved it, with the date and time.</li>'
         '<li><b>Delete role</b> &mdash; the role no longer exists.</li></ul>',
    alt=[f'The role is <b>Full Access Admin</b> {B} it has no <b>More actions</b> menu, only an <b>Assign admin</b> icon, so the role can be neither edited nor deleted. See <a href="#br-07">BR-07</a>.',
         f'An admin holds the role {B} the confirmation asks whether they move to another role or lose portal access, and <b>Delete</b> is refused until one is chosen. See <a href="#br-20">BR-20</a>.',
         f'The admin cancels the delete confirmation {B} the role is not deleted.',
         f'The admin clicks <b>Cancel</b> {B} the changes are not saved.'],
    err=[f'Ali opens the <b>More actions</b> menu on his own role {B} <b>Edit role</b> and <b>Delete role</b> are disabled. See <a href="#br-22">BR-22</a>.']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/admins-roles'
UI = {
 'fr1': [('01-admin-list.webp', 'Settings → Admins & Roles, Admins tab. Five admins, each with their name, email and admin role.', 'wide')],
 'fr2': [('02-add-admin.webp', 'Add Admin. The name field searches users who are not yet admins; the email fills in read-only.', 'group'),
         ('02-edit-admin.webp', 'Edit Admin. The name and email identify the admin and cannot be changed; Save remains disabled until a different role is selected.', 'group')],
 'fr3': [],
 'fr4': [('04-roles-list.webp', 'The Roles & Permissions tab. The crown marks the system role, which cannot be edited or deleted.', 'wide')],
 'fr5': [('05-new-role.webp', 'New Role — every module enabled, each card showing how many of its permissions are granted.', 'wide group'),
         ('05-new-role-users-module.webp', 'The Users module opened, with its features and their View and Edit checkboxes.', 'wide group'),
         ('05-new-role-search.webp', 'Searching the catalogue. Amber marks a permission with a real-world consequence; an action has one check under Edit, not a View and an Edit.', 'wide group'),
         ('05-privacy-pane.webp', 'Privacy & Personal Info — what the role may see and change about a user.', 'wide group')],
 'fr6': [('06-assigned-admin.webp', 'The Assigned Admin pane of a custom role.', 'wide')],
 'fr7': [('07-view-role.webp', 'The system role opened. Its name and permissions are locked; the Assigned Admin pane still allows changes.', 'wide'),
         ('07-delete-role.webp', 'Deleting a role admins still hold: the confirmation asks whether they move to another role or lose portal access.', 'modal')],
}

# ---------------------------------------------------------------- data model per FR
DATA_MODEL = {
 'fr1': [
    ('Admin', 'One user who may operate the portal. Not a record of its own: it is a user in Users holding a role.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'The user&rsquo;s first and last name from Users. Shown in the <b>Name</b> column and changed in the Edit User dialog on the user&rsquo;s details page.'),
        ('Email', 'Text', 'Yes', '&mdash;', 'The user&rsquo;s email from Users. Shown in the <b>Email</b> column and changed in the Edit User dialog on the user&rsquo;s details page.'),
        ('Admin role', 'Link to Admin role', 'Yes', 'Full Access Admin', 'Exactly one.'),
    ]),
 ],
 'fr2': [
    ('Add Admin / Edit Admin', 'The fields of the <b>Add Admin</b> and <b>Edit Admin</b> dialogs. Both dialogs have the same three fields.', [
        ('Name', 'Link to User', 'Yes', '&mdash;',
         '<ul><li><b>Add Admin</b> &mdash; searches users who do not already hold portal access. The options appear once three letters are typed.</li>'
         '<li><b>Edit Admin</b> &mdash; shows the admin&rsquo;s name. It cannot be changed.</li></ul>'),
        ('Email', 'Text', '&mdash;', '&mdash;',
         '<ul><li><b>Add Admin</b> &mdash; filled from the selected user. It cannot be changed.</li>'
         '<li><b>Edit Admin</b> &mdash; shows the admin&rsquo;s email. It cannot be changed.</li></ul>'),
        ('Role', 'Link to Admin role', 'Yes', '<b>Add Admin</b>: empty<br><b>Edit Admin</b>: the role the admin holds',
         '<ul><li><b>Add Admin</b> &mdash; <b>Add</b> remains disabled until a role is selected.</li>'
         '<li><b>Edit Admin</b> &mdash; <b>Save</b> remains disabled until a different role is selected.</li></ul>'
         'Full Access Admin is hidden from the options unless the admin filling in the dialog holds Full Access Admin. See <a href="#br-22">BR-22</a>.'),
    ]),
 ],
 'fr3': [],
 'fr4': [
    ('Admin role', 'A named set of permissions. It determines which parts of the portal an admin may open and what they may do there.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown on the roles list, and in the <b>Admin Role</b> column of the Admins tab.'),
        ('System role', 'Yes / No', 'Yes', 'No', 'Yes only for Full Access Admin. See <a href="#br-07">BR-07</a>.'),
        ('Modules', 'List of Permission', 'Yes', 'All enabled', 'The portal modules the role opens, and the permissions it grants inside each. '
         'Set on the <b>Modules</b> pane of the role editor. See <a href="#br-06">BR-06</a>.'),
        ('Privacy &amp; Personal Info', 'List of Permission', 'Yes', 'All enabled', 'The personal fields the role may see and change about a user. '
         'Set on the <b>Privacy &amp; Personal Info</b> pane of the role editor. See <a href="#br-06">BR-06</a>.'),
        ('Permission', 'Number', 'Yes', 'Derived', 'How many permissions the role grants, out of all permissions. For example, 35/71. '
         'Privacy &amp; Personal Info is included.'),
        ('Admin', 'Number', 'Yes', 'Derived', 'How many admins hold the role. '
         'The role&rsquo;s <b>Assigned Admin</b> pane lists them (<a href="#fr-06">FR-06</a>).'),
        ('Last Modified', 'Admin, date and time', 'Yes', 'On create', 'Who last modified the role, and when. Changing who holds the role counts as a change.'),
    ]),
 ],
 'fr5': [
    ('Permission', 'One entry of the catalogue. A module contains features, and a feature has a View, an Edit, or both.', [
        ('Module', 'Enum', 'Yes', 'Enabled', '<ul><li>Organization</li><li>Devices</li><li>Users</li><li>Doors / Access Levels</li><li>Schedules</li><li>Temporary Keys</li><li>Reports</li><li>Settings</li><li>Privacy &amp; Personal Info</li></ul>Each module is enabled or disabled. A disabled module grants none of its permissions.'),
        ('Feature', 'Text', 'Yes', '&mdash;', 'Something inside the module that the role can be granted:'
         '<ul><li>a page, such as Doors</li><li>an action, such as Remote Unlock</li>'
         '<li>a personal field, such as Profile photo</li></ul>'),
        ('View', 'Yes / No', 'No', 'Yes', 'The role may see the feature. See <a href="#br-09">BR-09</a>.'),
        ('Edit', 'Yes / No', 'No', 'Yes', 'The role may change the feature, or run the action. See <a href="#br-09">BR-09</a>.'),
        ('Danger', 'Yes / No', 'Yes', 'No', 'Marked amber in the editor. See <a href="#br-11">BR-11</a> for the features marked this way.'),
    ]),
 ],
 'fr6': [],
 'fr7': [],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('The Admins list and the Users list answer different questions',
     'The Admins list shows the users who operate the portal and the admin role that each admin holds. '
     'The Users list shows every user, admins included, with their door access, app access and Status.'),
    ('Portal access is separate from door and app access',
     '<ul><li><b>Portal access</b> &mdash; determines whether the user can sign in to Sentritec One. A user has it while they hold an admin role. '
     'Removing the admin leaves their door access, app access, credentials and group memberships untouched.</li>'
     '<li><b>Door access, app access, credentials and group memberships</b> &mdash; changing any of them leaves the user&rsquo;s portal access untouched.</li></ul>'),
 ],
 'fr2': [
    ('Add Admin never creates a user',
     '<b>Add Admin</b> promotes a user who already exists in Users. '
     'A new user is created as an admin with <b>Assign as admin</b> in the Users module&rsquo;s Add User dialog.'),
 ],
 'fr3': [
    ('Removing an admin removes the admin role only',
     '<b>Remove admin</b> removes the user from the Admins list and removes their portal access. '
     'It never deletes the user, who remains in Users. '
     'They can be made an admin again through <b>Add Admin</b> or <b>Assign as admin</b> in Users.'),
    ('A change to portal access notifies the user',
     'The user is notified by email and in the Sentritec Pass app. '
     'No invitation is sent. The user signs in with the account they already have. '
     'The app notification shows this title and body. '
     '<i>role</i> is the name of the user&rsquo;s admin role.'
     '<table class="sub"><thead><tr><th>Scenario</th><th>Title</th><th>Body</th><th>Email</th></tr></thead><tbody>'
     '<tr><td><b>Made an admin</b></td><td>You are now an admin</td><td>You have been assigned as <i>role</i> in Sentritec One.</td>'
     '<td><a href="../mailers/admin-access-granted.html" target="_blank" rel="noopener">Admin Access Granted</a></td></tr>'
     '<tr><td><b>Role changed</b></td><td>Your admin role has changed</td><td>Your role in Sentritec One has been updated to <i>role</i>.</td>'
     '<td><a href="../mailers/admin-role-changed.html" target="_blank" rel="noopener">Admin Role Changed</a></td></tr>'
     '<tr><td><b>Admin role removed</b></td><td>You are no longer an admin</td><td>You can no longer sign in to Sentritec One. Your door access is not affected.</td>'
     '<td><a href="../mailers/admin-access-removed.html" target="_blank" rel="noopener">Admin Access Removed</a></td></tr>'
     '</tbody></table>'),
 ],
 'fr4': [
    ('The modules',
     '<ul><li>The portal modules are Organization, Devices, Users, Doors / Access Levels, Schedules, '
     'Temporary Keys, Reports and Settings.</li>'
     '<li>Privacy &amp; Personal Info is listed with them. It sets what the role may see and change about a '
     'person, rather than which pages the role opens. Not yet settled: what an admin sees in place of a '
     'personal field that their role cannot view. Aisyah Razali settles it.</li>'
     '<li>The <b>Permission</b> column does not count modules. It counts the permissions granted inside them, '
     'out of every permission in the catalogue.</li>'
     '<li>The role editor shows the portal modules on its <b>Modules</b> pane, and Privacy &amp; Personal Info '
     'on a pane of its own.</li></ul>'),
    ('The system role cannot be edited or deleted',
     'Full Access Admin is the only system role. A crown marks it on the roles list. Every other role is a '
     'custom role.'
     '<ul><li>Its name and permissions cannot be changed, and it cannot be deleted.</li>'
     '<li>Which admins hold it is changed from its <b>Assigned Admin</b> pane (<a href="#fr-06">FR-06</a>), '
     'and only by a Full Access Admin. See <a href="#br-22">BR-22</a>.</li></ul>'),
 ],
 'fr5': [
    ('A new role starts fully enabled',
     'Every module and permission is enabled when the editor opens. The admin unchecks what the role does not need.'
     '<ul><li><b>Disable All</b> clears every module, including Privacy &amp; Personal Info.</li>'
     '<li>For an admin holding a custom role, only the permissions their own role grants are enabled. See <a href="#br-22">BR-22</a>.</li></ul>'),
    ('What a permission is',
     'A permission is one grant on one feature: a <b>View</b>, an <b>Edit</b>, or both. '
     '<ul><li><b>View</b> &mdash; the role may open the feature and read it.</li>'
     '<li><b>Edit</b> &mdash; the role may add, change and delete in it.</li></ul>'
     '<b>Edit</b> cannot be granted without <b>View</b>. A role may be granted View alone, which is read-only access.'),
    ('Some features offer one checkbox, not two',
     '<ul><li>A feature an admin runs, such as sending an invitation or rebooting a device, has an <b>Edit</b> only. '
     'There is nothing to view.</li>'
     '<li>A feature that can only be read, such as the Audit Trail or a user&rsquo;s Email address, has a <b>View</b> only.</li>'
     '<li>Every other feature has both.</li></ul>'),
    ('A danger permission is marked, not blocked',
     'Eight permissions are marked amber because granting them has a real-world consequence:'
     '<ol><li>Bind Access Levels</li><li>Remote Unlock</li><li>Activate / Release Lockdown</li><li>Revoke Key</li><li>Set Data Retention</li><li>Admins</li><li>Roles &amp; Permissions</li><li>Single Sign-On</li></ol>'
     'The mark is a warning, and the permission can still be granted.'),
    ('A disabled module keeps its permissions',
     'While the module is disabled, its permissions cannot be checked and the count on its card drops to zero. '
     'Toggling the module back on restores every permission that was granted.'),
    ('A role grants portal permissions only',
     'A role never grants door access, credentials or access to the Sentritec Pass app. Those are managed for '
     'everyone in the Users module.'),
 ],
 'fr6': [
    ('Assignment is saved with the role',
     'Assigning the role to a user or unchecking an admin changes nothing until <b>Save</b> is clicked. <b>Cancel</b> '
     'discards the assignment change and every permission change made since the role was opened.'),
    ('Assigning a role can also grant portal access',
     'The search lists every user, not only the admins. Giving the role to a user who does not hold portal access '
     'grants it when the role is saved, which is the same grant <b>Add Admin</b> makes (<a href="#fr-02">FR-02</a>).'),
    ('A role can be given to an admin from three places',
     '<ul><li>From the role &mdash; its <b>Assigned Admin</b> pane lists the admins holding it, and admins can be added to or removed from that list.'
     '<div><img src="ui/admins-roles/06-trigger-pane.webp" alt="Assigned Admin in the role editor left rail" style="max-width:240px;display:inline-block;vertical-align:top;margin:6px 10px 2px 0;border:1px solid var(--rule);border-radius:8px;background:#fff"></div></li>'
     '<li>From the admin &mdash; the <b>Role</b> field on <b>Add Admin</b> sets the one role a new admin holds, and '
     '<b>Edit admin</b> on their row changes it afterwards.'
     '<div><img src="ui/admins-roles/02-add-admin.webp" alt="The Add Admin dialog" style="max-width:300px;display:inline-block;vertical-align:top;margin:6px 10px 2px 0;border:1px solid var(--rule);border-radius:8px;background:#fff"><img src="ui/admins-roles/06-from-admin-edit.webp" alt="Edit admin icon on an admin row" style="max-width:135px;display:inline-block;vertical-align:top;margin:6px 10px 2px 0;border:1px solid var(--rule);border-radius:8px;background:#fff"></div></li>'
     '<li>From Users &mdash; <b>Assign as admin</b> in the Add User and Edit User dialogs gives, changes or removes the role. '
     'The result and the notification are the same as <b>Add Admin</b>, <b>Edit admin</b> and <b>Remove admin</b>.'
     '<div><img src="ui/admins-roles/06-from-users.webp" alt="Assign as admin and Role in the Add User dialog" style="max-width:300px;display:inline-block;vertical-align:top;margin:6px 10px 2px 0;border:1px solid var(--rule);border-radius:8px;background:#fff"></div></li></ul>'
     'All three work for every role. Only a Full Access Admin can give a user the system role. See <a href="#br-22">BR-22</a>.'),
    ('The Assigned Admin pane appears once the role exists',
     'It is not offered while a role is being created, because there is no role yet to assign. It is available '
     'every time the role is opened afterwards.'),
 ],
 'fr7': [
    ('A change to a role applies to its holders at once',
     'An admin holding the role gets the new permissions on the next page they open. They are not signed out and '
     'are not asked to sign in again.'),
    ('Deleting a role is confirmed first',
     'Deleting cannot be undone.'),
    ('Deleting a role that admins hold',
     'The confirmation names how many admins hold the role and offers two outcomes. <b>Move them to another role</b> '
     'is selected first, and <b>Delete</b> remains disabled until a role is selected for it, so an admin is never left without a role.'
     '<ul><li><b>Move them to another role</b> &mdash; the admins hold the role selected in the confirmation as soon as the delete '
     'completes, and keep portal access throughout. They are notified that their role has changed.</li>'
     '<li><b>Revoke their portal access</b> &mdash; the admins can no longer sign in. They remain users in '
     'Users, with their door access and credentials. They are notified that they are no longer an admin.</li></ul>'),
    ('A new permission is granted to every existing role',
     'Every existing role grants a new permission as soon as it is added to the portal. '
     'To remove it from a role, the admin edits the role and unchecks the permission.'),
    ('What only a Full Access Admin can do',
     'A custom role that allows Admins or Roles &amp; Permissions lets its admins manage admins or roles, with four limits. '
     'An admin who holds Full Access Admin has none of these limits.'
     '<ul><li><b>Giving Full Access Admin</b> &mdash; they cannot make any user a Full Access Admin.</li>'
     '<li><b>Changing a Full Access Admin</b> &mdash; they cannot change the role of an admin who holds Full Access Admin, or remove that admin.</li>'
     '<li><b>Their own role</b> &mdash; they cannot edit or delete the role they hold.</li>'
     '<li><b>Permissions they do not hold</b> &mdash; they cannot give a role a permission that their own role does not grant.</li></ul>'
     'For example, Ali holds a custom role that allows Admins and Roles &amp; Permissions, but not Devices. He can create a role and assign admins to it. '
     'He cannot give that role access to Devices, make any user a Full Access Admin, remove a Full Access Admin, or edit his own role.'),
 ],
}

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Refused')]

FOOTER = ''
# Page shell taken verbatim from the reviewed SRS (styles, glossary widget, page badge).
# Edit the document content above, not this.
SHELL_HEAD = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{DOC_TITLE_PLAIN}</title></head><body>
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
td code{overflow-wrap:anywhere}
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
table.spec{width:100%;border-collapse:separate;border-spacing:0;font-size:13.3px;line-height:1.5;background:var(--surface);border:1px solid #e6e8ec;border-radius:8px;overflow:hidden}
table.spec>thead th{background:#f3f4f6;color:var(--muted);text-align:left;padding:9px 12px;font-weight:400;font-size:13px;border-bottom:1px solid #e6e8ec;border-right:1px solid #e6e8ec}
table.spec>tbody>tr>th{width:190px;text-align:left;vertical-align:top;padding:11px 12px;background:#fafafb;border-bottom:1px solid #e6e8ec;border-right:1px solid #e6e8ec;font-weight:500;font-size:13.5px;color:var(--ink)}
table.spec>tbody>tr>td{vertical-align:top;padding:10px 12px;border-bottom:1px solid #e6e8ec;border-right:1px solid #e6e8ec;color:var(--ink-soft)}
table.spec tr>:last-child,table.sub>*>tr>:last-child{border-right:0}
table.spec>tbody>tr:last-child>*,table.sub>tbody>tr:last-child>*{border-bottom:0}
table.spec ul,table.spec ol{margin:0;padding-left:18px}
table.spec li+li{margin-top:4px}
table.sub{width:100%;border-collapse:separate;border-spacing:0;font-size:13px;border:1px solid #e6e8ec;border-radius:8px;overflow:hidden}
table.sub th{text-align:left;font-weight:400;color:var(--muted);background:#f3f4f6;padding:7px 10px;border-bottom:1px solid #e6e8ec;border-right:1px solid #e6e8ec}
table.sub td{vertical-align:top;padding:7px 10px;border-bottom:1px solid #e6e8ec;border-right:1px solid #e6e8ec;color:var(--ink-soft)}
table.sub td:first-child{width:30%;font-weight:600;color:var(--ink)}table.sub tr.cont td:first-child{width:auto;font-weight:400;color:var(--ink-soft)}table.sub td a,table.spec td a{color:var(--chrome);font-weight:500;text-decoration:underline;text-underline-offset:2px}table.sub td a:hover,table.spec td a:hover{color:var(--chrome-soft)}figure[id^="fig-"],span[id^="br-"],h4[id^="ent-"]{scroll-margin-top:64px}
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
table.mini th{text-align:left;font-weight:400;color:var(--muted);background:#f3f4f6;padding:4px 8px;border:1px solid #e6e8ec}
table.mini td{padding:4px 8px;border:1px solid #e6e8ec;vertical-align:top;color:var(--ink-soft)}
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
figure.shot img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow);background:#fff;transition:transform .2s}figure.shot.modal img{width:min(100%,400px);margin:0 auto}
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
table.br table.sub td,table.br table.sub td:first-child{width:auto;white-space:normal;font-family:inherit;font-size:inherit;font-weight:400;color:var(--ink-soft)}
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
.toc-bar .tb-close{order:99;margin-left:auto;border:0;background:none;cursor:pointer;font-size:16px;line-height:1;color:var(--muted);padding:4px 8px;border-radius:6px}
.toc-bar .tb-close:hover{color:var(--ink);background:var(--surface-sunk)}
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
(function(){var t=document.querySelector('nav.toc');if(!t)return;function sync(on){document.body.classList.toggle('tocbar-on',on);try{parent.postMessage({sentritecTocbar:on},'*')}catch(err){}}new IntersectionObserver(function(e){var r=e[0];sync(!r.isIntersecting&&r.boundingClientRect.top<0&&!window.__tocbarHidden)},{threshold:0}).observe(t);var c=document.getElementById('tb-close');if(c)c.addEventListener('click',function(){window.__tocbarHidden=true;sync(false)});})();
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
var h=sheets[idx]?sheets[idx].querySelector('h4[id^="fr-"]'):null;var fr=h?h.id:null;if(fr!==window.__lastFr){window.__lastFr=fr;try{parent.postMessage({sentritecActiveFr:fr},'*')}catch(e){}}badge.textContent='Page '+(idx+1);badge.classList.add('on');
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

FIG = [1]  # Figure 1 is the module concept diagram in section 3
def shot(file, caption, cls=''):
    FIG[0] += 1
    return (f'<figure class="shot {cls}"><a href="{UI_DIR}/{file}" target="_blank" rel="noopener">'
            f'<img src="{UI_DIR}/{file}" alt="{esc(caption)}" loading="lazy"></a>'
            f'<figcaption><b>Figure {FIG[0]}</b> — {esc(caption)}</figcaption></figure>')

NAV = [('s1', '1', 'Introduction', [('n1-1', '1.1', 'Purpose'), ('n1-2', '1.2', 'Scope')]),
       ('s2', '2', 'System Overview', [('n2-1', '2.1', 'Product Perspective'), ('n2-2', '2.2', 'User Roles'),
                                       ('n2-3', '2.3', 'Assumptions &amp; Constraints')]),
       ('s3', '3', 'Module Specification', [('n3-1', '3.1', 'Purpose'), ('n3-2', '3.2', 'Actors'),
                                            ('frs', '3.3', 'Functional Requirements')]),
       ('frs', '3.3', 'Functional Requirements',
        [(f"fr-{i + 1:02d}", FRS[fg['id']]['fid'], esc(FRS[fg['id']]['name'])) for i, fg in enumerate(figures)])]

gloss_dl = ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in GLOSSARY)
parts = [SHELL_HEAD.replace('{GLOSS_DL}', gloss_dl).replace('{DOC_TITLE_PLAIN}', DOC_TITLE_PLAIN)]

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
<p class="body" style="margin-top:10px">{SCOPE_NOTE}</p>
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
parts.append(f'''<section class="sec" id="s3"><h2><span class="num">3</span>Module Specification</h2>
<div class="module"><h3>{MODULE_QUESTION}</h3>{MODULE_INTRO}<figure class="fig" id="fig-1" style="margin:18px 0 0"><div class="canvas" style="max-width:660px;margin:0 auto;padding:18px">{CONCEPT_FIG}</div><figcaption><b>Figure 1</b> — an admin holds one role; the role determines which modules of the portal they may access</figcaption></figure></div>
<h3 id="n3-1"><span class="num">3.1</span>Purpose</h3><p class="body">{MODULE_PURPOSE}</p>
<h3 id="n3-2"><span class="num">3.2</span>Actors</h3>
{table(['Role', 'Interaction', 'Where'], ACTORS, merge_first=True)}
<h3 id="frs"><span class="num">3.3</span>Functional Requirements</h3>
<p class="hint">{FRS_HINT}</p>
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
    # A linear FR carries no flow diagram (svg=None) — skip the figure
    # and its number so the remaining figures stay in sequence.
    fig_html = ''
    if fg['svg']:
        FIG[0] += 1
        fig_html = (f'<figure class="fig" id="fig-{FIG[0]}" style="animation-delay:{0.04 * i:.2f}s">'
                    f'<div class="flow-card"><div class="canvas">{fg["svg"]}</div>'
                    f'<div class="legend" style="margin:14px 0 4px">{legend}</div></div>'
                    f'<figcaption><b>Figure {FIG[0]}</b> — {esc(fr["name"])} — flow</figcaption></figure>')

    # Screens live in ONE place per FR: consecutive shots marked "group"
    # become a single carousel (one frame, arrows + dots) instead of
    # stacked figures, so the reader scrolls one block.
    ui_list = UI.get(fg['id'], [])

    def _grp(u):
        return 'group' if 'group' in (u[2] if len(u) > 2 else '').split() else None

    def _shot(u):
        cls = ' '.join(c for c in (u[2] if len(u) > 2 else '').split() if c != 'group')
        return shot(u[0], u[1], cls)

    segs = []
    for u in ui_list:
        k = _grp(u)
        if segs and segs[-1][0] == k and k is not None:
            segs[-1][1].append(u)
        else:
            segs.append([k, [u]])

    CHEV_L = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
              'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>')
    CHEV_R = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
              'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>')
    parts_html = ''
    for k, us in segs:
        if k is not None and len(us) > 1:
            figs = ''.join(_shot(u) for u in us)
            dots = ''.join('<span></span>' for _ in us)
            parts_html += ('<div class="car"><div class="car-vp"><div class="car-track">' + figs + '</div></div>'
                           '<button type="button" class="car-btn car-prev" aria-label="Previous">' + CHEV_L + '</button>'
                           '<button type="button" class="car-btn car-next" aria-label="Next">' + CHEV_R + '</button>'
                           '<div class="car-dots">' + dots + '</div></div>')
        else:
            parts_html += '<div class="shots">' + ''.join(_shot(u) for u in us) + '</div>'
    shots_html = ('<p class="ui-label">SCREENS</p>' + parts_html) if parts_html else ''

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
    rules_html = ('<p class="ui-label">BUSINESS RULES &amp; EDGE CASES</p><div style="overflow-x:auto">'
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
bar = ['<div class="toc-bar" id="toc-bar"><div class="in"><button type="button" class="tb-close" id="tb-close" title="Hide contents bar" aria-label="Hide contents bar">×</button><span class="lbl">Contents</span>']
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
# if anything fails. See _srs_style.py.
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.'))
import _srs_style
_src = open(_os.path.abspath(__file__), encoding='utf-8').read().splitlines()
_srs_style.check(_os.path.abspath(__file__),
                 next(n for n, l in enumerate(_src, 1) if l.startswith('# =') and 'DOCUMENT CONTENT' in l),
                 next(n for n, l in enumerate(_src, 1) if l.startswith('# Page shell')))

import _last_updated
import _changelog
html = _changelog.apply(html, out, _last_updated.TOKEN)   # confirmed SRSs only; see _changelog.py
html = _last_updated.stamp(html, out)
import page_layout as _page_layout   # toolkit/srs/: the docs' page layout, around the finished document
html = _page_layout.wrap(html, out)
open(out, 'w', encoding='utf-8').write(html)
print('ok', out, f'({len(html)//1024} KB)')
