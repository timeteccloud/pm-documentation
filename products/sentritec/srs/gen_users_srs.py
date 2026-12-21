#!/usr/bin/env python3
"""Sentritec SRS — Users & User Groups. One page per functional
requirement, each with its diagram, screens, data model and business rules.

Run:
    python gen_users_srs.py users-srs.html            # screenshots read from ui/
    python gen_users_srs.py users-srs.html --inline   # one self-contained file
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

MODULE = 'Users & User Groups'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST220926-2 - SentriTec One - (Users &amp; User Groups) SRS'
DOC_TITLE_PLAIN = 'ST220926-2 - SentriTec One - (Users & User Groups) SRS'
from _last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = 'Prepared (by Siti Aisyah) 22/09/2026; Last Updated ' + LAST_UPDATED

B = '→'
# No KIV marking: an unsettled point is written as ordinary prose, naming what
# is undecided. The helper is a no-op, kept only so an older copy still runs.
KIV = lambda t: t

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Users module of Sentritec One: the user list and the group list, '
           'and what an admin can do on each.')
SCOPE = [
    '<b>Users:</b> the user list, adding users manually, importing users from a spreadsheet, assigning an admin role to a user, and each user&rsquo;s detail page.',
    '<b>User groups:</b> creating and editing groups, binding access levels, and importing groups from the company directory.',
    '<b>Credentials:</b> PIN, keycard, face and app credentials &mdash; assigning, replacing and importing them.',
    '<b>Invitations:</b> sending and resending the app invitation, singly or in bulk.',
]
# Every SRS shares one glossary — see _glossary.py.
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. The Users module is '
               'where an admin manages users, their group memberships and their door credentials.')
OVERVIEW_SHOT = None
ROLES = [
    ('User Admin', '<ul style="margin:0;padding-left:18px"><li>Adds, edits and removes users and groups</li><li>Enrols credentials</li><li>Sends invitations</li><li>Assigns an admin role to a user</li><li>Binds access levels to groups</li></ul>'),
    ('Normal user', 'Appears on the list. Receives the invitation, signs in to the app, and presents a credential at a door.'),
    ('Company directory', 'The identity provider (IdP). Supplies the users and groups marked SCIM; their names and membership sync from it and cannot be changed here.'),
]
CONSTRAINTS = [
    'Web only. The module is not available in the Sentritec Pass app.',
    'Admin roles are created and edited in Settings &rarr; Admins &amp; Roles. This module only assigns an existing role to a user, and only for an admin whose role has access to Settings &rarr; Admins.',
    'The CCTV footage cards on the Events tab (<a href="#fr-04">FR-04</a>) are a visual preview only. They will not be implemented until the CCTV product line is available.',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_ONE_LINE = (
    '<p class="body">All users who need door access are kept in one list. Each user can join one or '
    'more user groups, such as <b>All Employees</b>, <b>Finance</b> or <b>HR</b>. A user gets door '
    'access from every group they belong to.</p>'
    '<p class="body" style="margin-top:10px">The admin sets access once for the whole group instead of once per user. '
    'For example, Ali is in:</p>'
    '<ul class="body" style="margin-top:4px"><li><b>All Employees</b>, which gives him access to the main doors</li>'
    '<li><b>Finance</b>, which also gives him access to the finance office</li></ul>'
    '<p class="body" style="margin-top:10px">Groups determine which doors a user may open. To open one, '
    'the user presents a credential assigned to them — a PIN, a keycard, a face, or the Sentritec Pass app (remote or Bluetooth unlock). '
    'A user without a credential opens nothing, whatever groups they are in.</p>'
)
MODULE_PURPOSE = ('To give the admin a single place to add users, organise them into groups, '
                  'and issue their door credentials.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('User Admin', 'View', 'The <b>User</b> and <b>Group</b> tabs, a user&rsquo;s page and a group&rsquo;s page.'),
    ('User Admin', 'Create / edit', 'Users, groups, credentials, who belongs to which group, and which doors each group can open.'),
    ('User Admin', 'Send invitation', _ul(['When: a user is ready to start using the Sentritec Pass app',
                                           'Where: (1) the send icon on the row, (2) the bulk-actions bar for several users at once, or (3) the Mobile App section on the user&rsquo;s page'])),
    ('Normal user', 'Receive invitation', 'By the <a href="../mailers/user-invitation.html" target="_blank" rel="noopener">Pass User Invitation</a> email. It shows how to get the Sentritec Pass app.'),
]
FRS_HINT = ('Ten requirements: FR-01 to FR-07 cover users, FR-08 to FR-10 cover user groups. '
            'Each has its own screens, records and rules; a flow diagram appears only where the flow branches.')

# ---------------------------------------------------------------- diagrams, one per FR
figures = []

# FR-01 is view-only — no flow diagram; the sheet renders without a figure.
figures.append(dict(id='fr1', svg=None))

# FR-02 is a straight form submit — no flow diagram.
figures.append(dict(id='fr2', svg=None))

f = Flow(['Admin', 'System'], 10)
f.n('open', 0, 0, ['Import → Import users (CSV)'], 'start')
f.n('file', 1, 0, ['CSV dropped', 'or browsed'])
f.n('config', 2, 0, ['Options set', 'overwrite · invitation'])
f.n('check', 3, 1, ['Every row checked', 'matches classified'], 'system')
f.n('review', 4, 0, ['Review shown', 'Update marks · failure reasons'])
f.n('ow', 5, 1, ['Overwrite on?'], 'decision')
f.n('upd', 6, 1, ['New users created', 'matched users updated'], 'system')
f.n('ins', 6, 0, ['New users created', 'matched rows not imported'], 'alt')
f.n('invite', 7, 1, ['Invitation option?'], 'decision')
f.n('mail', 8, 1, ['Invitation mailer sent', 'to all · to new users only'], 'system')
f.n('nomail', 8, 0, ['No mailer sent'], 'alt')
f.n('done', 9, 0, ['Result pop-up', 'counts · error CSV'], 'ok')
f.e('open', 'file'); f.e('file', 'config'); f.e('config', 'check')
f.e('check', 'review'); f.e('review', 'ow', 'confirm')
f.e('ow', 'upd', 'yes'); f.e('ow', 'ins', 'no', via='up', kind='alt')
f.e('upd', 'invite'); f.e('ins', 'invite', via='down', kind='alt')
f.e('invite', 'mail', 'send'); f.e('invite', 'nomail', 'don’t send', via='up', kind='alt')
f.e('mail', 'done'); f.e('nomail', 'done', kind='alt')
figures.append(dict(id='fr3', svg=f.render('The admin uploads the CSV, confirms the review, and the overwrite and invitation options determine what happens to matched rows and who is emailed.')))

# FR-04 is view-only — no flow diagram; the sheet renders without a figure.
figures.append(dict(id='fr4', svg=None))

# FR-05 is linear — no flow diagram.
figures.append(dict(id='fr5', svg=None))

f = Flow(['Admin', 'System', 'User'], 6)
f.n('click', 0, 0, ['Send invitation clicked', 'row icon · bulk bar · Mobile App section'], 'start')
f.n('mail', 1, 1, ['Invitation emailed', 'send time recorded'], 'email')
f.n('invited', 2, 1, ['Status: Pending'], 'system')
f.n('setup', 3, 2, ['App downloaded', 'user signs in with their email'])
f.n('inuse', 4, 1, ['Status: Active'], 'ok')
f.e('click', 'mail'); f.e('mail', 'invited'); f.e('invited', 'setup')
f.e('setup', 'inuse')
figures.append(dict(id='fr6', svg=f.render('The admin sends the invitation, the user signs in to the app and their Status moves from Pending to Active.')))

# FR-07 is linear — no flow diagram.
figures.append(dict(id='fr7', svg=None))

# FR-08 is a straight form submit — no flow diagram.
figures.append(dict(id='fr8', svg=None))

# FR-09 is linear — no flow diagram.
figures.append(dict(id='fr9', svg=None))

# FR-10 is linear — no flow diagram.
figures.append(dict(id='fr10', svg=None))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View user list',
    claim='An admin can see every user in one table, whether or not they have door access — their role, source, validity period, credentials, door access, app access and status. Each row also has actions to send the app invitation or delete the user.',
    actor='User Admin',
    surface='Web',
    trigger='The admin opens Users from the sidebar, or returns to the page.',
    pre=['The admin is signed in and has permission to view the Users module.'],
    steps=['Admin opens Users. The page opens on the tab used last; on the first visit it opens the User tab.',
           'Admin narrows the list with the search box or a column filter, or sorts a column.',
           'Admin clicks a name to open that user&rsquo;s details page, sends the app invitation from the row (<a href="#fr-06">FR-06</a>), or clicks the row&rsquo;s delete icon to delete the user. A SCIM row has no delete icon.'],
    post='&mdash;',
    alt=[f'No users yet {B} the page shows its empty state, with <b>Add a user</b> and <b>Import from CSV</b> in place of the table.',
         f'Rows are selected and exported {B} the spreadsheet contains the selected users, with the columns First Name, Last Name, Email, Role, Source, Validity, Pin, Keycard, Face Unlock, Bluetooth Unlock, Remote Unlock, Door Access, App Access and Status (refer to <a href="#fig-4">Figure 4</a>).']),

 'fr2': dict(fid='FR-02', name='Add user',
    claim='An admin can add a user record with a first name, last name and email. At the same time the admin may assign user groups, set a validity period, make the user an admin and send the app invitation. Credentials are assigned separately afterwards.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Add User</b> on the User tab.',
    pre=['The admin is on the Users page, User tab.'],
    steps=['Admin clicks <b>Add User</b>.',
           'Admin types a first name, a last name and an email address. All three are required.',
           'Admin may assign the user to one or more user groups.',
           'Admin may check <b>Set validity period</b> and enter a start and an end date.',
           'Admin may check <b>Assign as admin</b> and select a <b>Role</b>.',
           'Admin may check <b>Send invitation mailer now</b>.',
           'Admin clicks <b>Create</b>. The user appears on the list.'],
    post='The user exists with door access enabled. A user can access a door once they hold a credential and belong to a group that has access to that door.',
    alt=[f'No group is selected {B} the user is created without access to any door; groups can be added later from the list or their respective details page.',
         f'<b>Send invitation mailer now</b> is checked {B} the invitation is emailed as the user is created, the send time is recorded, and their Status is <b>Pending</b> (<a href="#fr-06">FR-06</a>).',
         f'<b>Send invitation mailer now</b> is unchecked {B} no email is sent and their Status is <b>Not invited</b> until an admin sends the invitation (<a href="#fr-06">FR-06</a>). See <a href="#br-05">BR-05</a>.',
         f'<b>Assign as admin</b> is checked and a role is selected {B} after <b>Create</b>, the user is an admin and is notified (<a href="org-admin-admins-roles-srs.html#br-07" target="_blank" rel="noopener">Admins, Roles &amp; Permissions SRS, BR-07</a>).',
         f'The admin&rsquo;s role has no access to Settings &rarr; Admins {B} <b>Assign as admin</b> is not shown.'],
    err=[f'A required field is empty, or the email is not a valid address {B} the field is outlined in red and nothing is created.',
         f'A validity period is checked with no end date {B} the end date field is outlined in red and nothing is created.',
         f'<b>Assign as admin</b> is checked with no role selected {B} the <b>Role</b> field is outlined in red and nothing is created.']),

 'fr3': dict(fid='FR-03', name='Import users',
    claim='An admin can import multiple users at once from a CSV spreadsheet.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Import</b> &rarr; <b>Import users (CSV)</b> on the User tab.',
    pre=['A spreadsheet saved as CSV. A ready-made file can be downloaded via <b>Import</b> &rarr; <b>Import users (CSV)</b> &rarr; <b>Download template</b>.'],
    steps=['Admin clicks <b>Import</b> &rarr; <b>Import users (CSV)</b>.',
           'Admin downloads the template, fills it in, and drops the file on the page.',
           'Admin toggles <b>Overwrite existing users</b> on or off. New users are created either way.<ul><li><b>On</b> &mdash; a row that matches an existing user updates that user&rsquo;s record.</li><li><b>Off</b> &mdash; a row that matches an existing user is not imported.</li></ul>',
           'Admin selects one option under <b>Send invitation mailer</b>:<ul><li><b>Send to all users in the CSV</b></li><li><b>Send to new users only</b></li><li><b>Don&rsquo;t send invitations</b></li></ul>',
           'The system checks every row and marks the ones that cannot be imported, with the reason.',
           'Admin confirms. Only the rows that passed are imported, and a result pop-up reports the counts; with failures it offers the error CSV to fix and reupload.'],
    post='The users in the accepted rows are created with door access enabled. Their groups and invitations match the options set in the import.',
    alt=[f'A row matches an existing user (same email or external ID) {B} <b>Overwrite existing users</b> determines:<ul><li><b>On</b> &mdash; the existing user is updated.</li><li><b>Off</b> &mdash; the row is skipped and not imported.</li></ul>',
         f'Nobody is invited {B} the users exist and the invitations are sent later (<a href="#fr-06">FR-06</a>).'],
    err=[f'A row is missing a required field (first_name, last_name or email) {B} that row is flagged in the review step and not imported; the other rows still import.',
         f'An email or external ID appears twice in the file {B} the second row is not imported.',
         f'A date is not written DD-MM-YYYY, or the end date falls before the start date {B} the row is not imported.',
         f'A group name in the file does not exist {B} the row is not imported and the unknown name is given in the reason.']),

 'fr4': dict(fid='FR-04', name='View user details',
    claim='An admin can open a user’s details page to review everything about one user: the profile header with the Door Access toggle, and the Credentials, Door Access and Events tabs.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks a name on the user list.',
    pre=['The user exists.'],
    steps=['Admin clicks a name on the user list. The details page opens on the <b>Credentials</b> tab.',
           'Admin views the <b>User Details</b> card:<ul><li>Email</li><li>Role</li><li>Joined and last seen dates</li><li>User groups</li><li>Active credentials &mdash; a purple icon marks a credential the user holds; a grey icon marks one they do not</li><li><b>Door Access</b> toggle (<a href="#br-01">BR-01</a>)</li></ul>',
           'Admin clicks the <b>Door Access</b> tab to see every door the user can open and which group grants it.',
           'Admin clicks the <b>Events</b> tab for the user’s door history.'],
    post='&mdash;',
    alt=[f'The record came from the company directory {B} the header marks the user <b>SCIM</b>; profile fields sync from the directory and cannot be edited here.',
         f'The admin clicks the delete icon {B} a confirmation pop-up appears; confirming deletes the user and returns to the user list.']),

 'fr5': dict(fid='FR-05', name='Manage credentials',
    claim='An admin can manage a user’s credentials — PIN, keycard, face and the Sentritec Pass app — on the Credentials tab. A credential only opens the doors the user’s groups and their access levels grant: a user can hold all credentials and still open nothing.',
    actor='User Admin',
    surface='Web',
    trigger='The admin opens the <b>Credentials</b> tab (<a href="#fr-04">FR-04</a>).',
    pre=['The user exists.'],
    steps=['Admin manages the credential:<ul>'
           '<li><b>PIN</b> &mdash; sets, replaces or removes it.</li>'
           '<li><b>Keycard</b> &mdash; adds one, deactivates or reactivates one, or removes one.</li>'
           '<li><b>Face</b> &mdash; uploads, replaces or removes the user&rsquo;s photo.</li>'
           '<li><b>Sentritec Pass app</b> &mdash; toggles Remote Unlock and Bluetooth Unlock, or revokes the app with <b>Revoke access</b>.</li></ul>'],
    post='The credential changes are saved to the user&rsquo;s record, and the Credentials column on the user list reflects them. A removed, deactivated or revoked credential stops working at once.',
    alt=[f'A credential is removed, deactivated or revoked {B} a confirmation is displayed first. Clicking <b>Cancel</b> changes nothing.',
         f'A keycard is deactivated rather than removed {B} it stops working immediately but remains on the record with its last-used time, and can be reactivated.',
         f'Several users need the same credential change {B} the bulk-actions bar applies it to every selected row (<a href="#fr-07">FR-07</a>).',
         f'The user has permission to unlock a door but lacks the credential it requires {B} a credential gap:<ul><li>The user list&rsquo;s Credentials filter can show the <b>Has credential gap</b> rows.</li><li>The details page shows an amber <b>Action needed &middot; Credential gap</b> banner naming how many doors are affected.</li></ul>'],
    err=[f'The typed PIN is already held by another user or a temporary key {B} the save is refused with <b>PIN is already in use</b>.']),

 'fr6': dict(fid='FR-06', name='Send invitation',
    claim='An admin can send a user the invitation email for the Sentritec Pass app. The invitation affects only the app: a user who never signs in can still open doors with their other credentials, and their door access does not change.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks one of:<ul><li>The send icon on a user&rsquo;s row.<img src="ui/users/06-trigger-row.webp" alt="Row send icon" style="display:block;margin:6px 0 2px;max-width:120px;border:1px solid var(--rule);border-radius:8px;background:#fff"></li><li>The send action on the bulk-actions bar, for several users at once.<img src="ui/users/06-trigger-bulk.webp" alt="Bulk-actions bar" style="display:block;margin:6px 0 2px;max-width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></li><li><b>Send invitation</b> in the Mobile App section of the user&rsquo;s details page.<img src="ui/users/06-trigger-mobile.webp" alt="Mobile App section" style="display:block;margin:6px 0 2px;max-width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></li></ul>',
    pre=['The user has an email address.'],
    steps=['Admin clicks the send icon on the user&rsquo;s row.',
           'The system emails the invitation and records the send time.',
           'Status changes from <b>Not invited</b> to <b>Pending</b>.',
           'The user downloads the Sentritec Pass app, using the QR code or a store button in the email, and signs in with their email address. Status then changes to <b>Active</b>.'],
    post='The invitation is sent and the send time is recorded on the user.',
    alt=[f'The user has already been invited {B} the send icon&rsquo;s tooltip says <b>Resend invitation</b>. Sending again updates the recorded send time.',
         f'Several users are selected {B} the bulk-actions bar sends the invitation to all of them.']),

 'fr7': dict(fid='FR-07', name='Edit users',
    claim='An admin can edit one user from their details page, or many at once from the bulk-actions bar.',
    actor='User Admin',
    surface='Web',
    trigger='The admin does one of:<ul><li>Clicks the edit icon on the <b>User Details</b> card.<img src="ui/users/07-trigger-edit.webp" alt="User Details card edit icon" style="display:block;margin:6px 0 2px;max-width:420px;border:1px solid var(--rule);border-radius:8px;background:#fff"></li><li>Selects one or more rows on the <b>user list</b>.<img src="ui/users/07-trigger-rows.webp" alt="Rows selected on the user list" style="display:block;margin:6px 0 2px;max-width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></li></ul>',
    pre=['The user exists.'],
    steps='<b>EDIT ONE USER</b><ol>'
          '<li>Admin clicks the edit icon on the <b>User Details</b> card. The <b>Edit User</b> dialog opens with the fields of <a href="#fig-5">Add User</a> except <b>Send invitation mailer now</b>.</li>'
          '<li>Admin updates the fields and clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">EDIT MANY USERS AT ONCE</b><ol>'
          '<li>Admin selects the rows to change. The bulk-actions bar appears above the table.</li>'
          '<li>Admin clicks an action:<ul><li>Enrol or revoke a PIN or a face photo.</li><li>Switch an app permission, Bluetooth Unlock or Remote Unlock, on or off.</li><li>Add the users to groups.</li><li>Enable or disable door access.</li><li>Send invitations.</li><li>Delete the users.</li></ul><img src="ui/users/07-step-actions.webp" alt="Bulk-actions bar" style="display:block;margin:6px 0 2px;max-width:420px;border:1px solid var(--rule);border-radius:8px;background:#fff">Each action opens its own pop-up:<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:8px 0 2px;max-width:560px"><div><span style="display:block;font-size:11px;font-weight:600;color:#6B7280;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:3px">Enroll Pin</span><a class="zoom" href="ui/users/07-action-pin.webp" target="_blank" rel="noopener"><img src="ui/users/07-action-pin.webp" alt="Enroll Pin" style="width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></a></div><div><span style="display:block;font-size:11px;font-weight:600;color:#6B7280;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:3px">Enroll Face Unlock</span><a class="zoom" href="ui/users/07-action-face.webp" target="_blank" rel="noopener"><img src="ui/users/07-action-face.webp" alt="Enroll Face Unlock" style="width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></a></div><div><span style="display:block;font-size:11px;font-weight:600;color:#6B7280;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:3px">Assign to group</span><a class="zoom" href="ui/users/07-action-group.webp" target="_blank" rel="noopener"><img src="ui/users/07-action-group.webp" alt="Assign to group" style="width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></a></div><div><span style="display:block;font-size:11px;font-weight:600;color:#6B7280;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:3px">Door access</span><a class="zoom" href="ui/users/07-action-status.webp" target="_blank" rel="noopener"><img src="ui/users/07-action-status.webp" alt="Door access" style="width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></a></div><div><span style="display:block;font-size:11px;font-weight:600;color:#6B7280;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:3px">Send invitation</span><a class="zoom" href="ui/users/07-action-send.webp" target="_blank" rel="noopener"><img src="ui/users/07-action-send.webp" alt="Send invitation" style="width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></a></div><div><span style="display:block;font-size:11px;font-weight:600;color:#6B7280;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:3px">Delete users</span><a class="zoom" href="ui/users/07-action-delete.webp" target="_blank" rel="noopener"><img src="ui/users/07-action-delete.webp" alt="Delete users" style="width:100%;border:1px solid var(--rule);border-radius:8px;background:#fff"></a></div></div></li>'
          '<li>For a credential or an app permission, the admin selects <b>Enroll</b> or <b>Revoke</b> and confirms.<img src="ui/users/07-step-enroll.webp" alt="Enroll or Revoke menu" style="display:block;margin:6px 0 2px;max-width:260px;border:1px solid var(--rule);border-radius:8px;background:#fff"></li>'
          '<li>The system applies the change to every selected row.</li>'
          '</ol>',
    post='The change is saved to every selected user.',
    alt=[f'The user is a SCIM record {B} the edit icon is hidden and the profile syncs from the company directory.',
         f'The user is an admin {B} <b>Assign as admin</b> is checked and <b>Role</b> shows the admin role they hold. Selecting another role shows the notification text under <b>Role</b>, and clicking <b>Save</b> changes the role and notifies the user.',
         f'<b>Assign as admin</b> is unchecked on an admin and <b>Save</b> is clicked {B} a confirmation is displayed. After <b>Remove</b>, the user can no longer sign in to Sentritec One, the Role column shows Normal User, and the user is notified.',
         f'Delete is clicked {B} a confirmation shows the number of users to be removed and warns that they lose access immediately. SCIM users are excluded from the deletion.']),

 'fr8': dict(fid='FR-08', name='Create user group',
    claim='An admin can create a user group, select its members and assign its access levels. Every member opens the doors those access levels grant.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>New Group</b> on the Group tab.',
    pre=['At least one user exists.'],
    steps=['Admin opens the <b>Group</b> tab and clicks <b>New Group</b>.',
           'Admin names the group and selects its members.',
           'Admin may assign access levels to the group. Each access level can be expanded to show its doors.',
           'Admin clicks <b>Create</b>. The group appears at the top of the list.'],
    post='The group is created. Every member gains access to the doors covered by its access levels.',
    alt=[f'No access level is selected {B} the group is created with <b>No access levels</b> and grants no doors.',
         f'No access level is available {B} the list shows <b>No access levels available</b>; the group can still be created.',
         f'No users exist {B} the dialog’s user list shows <b>No users available</b> with <b>Add User</b>, which closes the dialog, opens the User tab and highlights the <b>Add User</b> button.'],
    err=[f'The name is empty {B} the field is outlined in red and nothing is created.']),

 'fr9': dict(fid='FR-09', name='Import SCIM groups',
    claim='An admin can import groups from the company directory. The import brings each group’s name and members; the access levels are assigned here.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>New Group</b> (chevron icon) &rarr; <b>Import SCIM Group</b>.',
    pre=['The company directory is connected in Settings &rarr; Authentication &rarr; SCIM Provisioning.'],
    steps=['Admin clicks <b>New Group</b> (chevron icon) &rarr; <b>Import SCIM Group</b>.',
           'The dialog lists the directory groups, with each group&rsquo;s member count.',
           'Admin selects the groups to import.',
           'Admin may select the access levels to assign.',
           'Admin clicks <b>Create</b>. The groups appear on the list marked <b>SCIM</b>.'],
    post='Each imported group is assigned the selected access levels and its membership syncs from the company directory.',
    alt=[f'Several directory groups are selected {B} each one is imported as a single record with the shared access levels; they are never combined into one.',
         f'No access level is selected {B} the groups are imported with <b>No access levels</b> and grant no doors until access levels are assigned.']),

 'fr10': dict(fid='FR-10', name='Edit user group',
    claim='An admin can edit a group’s name, members and access levels. For a SCIM group, the name and members belong to the company directory; only the access levels are editable.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks the edit icon on a group row.',
    pre=['The group exists.'],
    steps=['Admin clicks the edit icon. The group opens with its users on the left and its access levels on the right.',
           'Admin renames the group, moves users in and out, or both.',
           'Admin selects or deselects the access levels the group grants.',
           'Admin clicks <b>Save</b>.'],
    post='The changes are saved. Every member immediately gains or loses the doors affected by the change.',
    alt=[f'The group is a SCIM record {B} the name and members are locked; only the access levels are editable.',
         f'Nothing is changed {B} <b>Save</b> remains disabled.',
         f'A user is removed from their only group {B} their credentials are kept, but they can no longer open any door. Their door access remains <b>Enabled</b>.',
         f'A group is deleted {B} the admin clicks <b>Delete group</b> in the row menu, or uses the bulk-actions bar, and confirms.'],
    err=[f'The group to delete is a SCIM record {B} deletion is blocked in Sentritec One. The admin deletes it in the identity provider and the deletion syncs to Sentritec One.']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/users'
UI = {
 'fr1': [('01-user-list.webp', 'The Users page, User tab. Each column has its own filter above the rows.', 'wide'),
         ('01-export-spreadsheet.webp', 'The exported list opened in Excel.', 'wide')],
 'fr2': [('02-add-user.webp', 'Add User. Name and email are required; the groups, the validity period, the admin role and the invitation are not.', '')],
 'fr3': [('03-import-1-upload.webp', 'Step 1 — Upload. The CSV columns are listed with their examples; the template downloads from here.', 'wide'),
         ('03-import-2-configure.webp', 'Step 2 — Configure. The Overwrite existing users toggle (shown on, with its match rules) and the Send invitation mailer options.', 'wide'),
         ('03-import-3-review.webp', 'Step 3 — Review. A row that updates an existing user is marked Update; a failed row shows its reason.', 'wide'),
         ('03-import-3b-review-errors.webp', 'Step 3 — Review with errors. A failed row shows the column, the value and the reason; the admin can still proceed with the valid rows.', 'wide'),
         ('03-import-result-loading.webp', 'Result pop-up — while the import commits.', 'modal'),
         ('03-import-result-success.webp', 'Result pop-up — after a clean import.', 'modal'),
         ('03-import-result-errors.webp', 'Result pop-up — with failures: the counts, and the error CSV to fix and reupload.', 'modal')],
 'fr4': [('04-user-details.webp', 'The details page header and the Credentials tab.', 'wide group'),
         ('04-door-access-tab.webp', 'The Door Access tab: every door the user can open and the group that grants it.', 'wide group'),
         ('04-events-tab.webp', 'The Events tab: the user’s door history.', 'wide group', 'CCTV preview only &mdash; see <a href="#n2-3">2.3 Assumptions &amp; Constraints</a>.')],
 'fr5': [('05-credentials.webp', 'The Credentials tab — PIN, three keycards, face unlock and the Sentritec Pass app.', 'wide group'),
         ('05-credentials-empty.webp', 'The Credentials tab before anything is enrolled.', 'wide group'),
         ('05-set-pin.webp', 'The Set Pin dialog — 4–6 digits typed at the keypad.', 'modal group'),
         ('05-add-keycard.webp', 'The Add keycard dialog.', 'modal group'),
         ('05-upload-face.webp', 'The Upload photo dialog for face unlock.', 'modal group'),
         ('05-send-invitation.webp', 'The Send invitation confirmation.', 'modal group')],
 'fr6': [],
 'fr7': [('07-edit-user.webp', 'The Edit User dialog — the fields of Add User except the invitation checkbox.', 'modal group'),
         ('07-bulk-actions.webp', 'Three rows selected. The bulk-actions bar appears above the table, with delete kept apart from the rest.', 'wide group')],
 'fr8': [('08-group-list.webp', 'The Group tab. One row per group, with its member count, source, access levels and when it last changed.', 'wide group'),
         ('08-new-group.webp', 'New Group — users on the left, access levels on the right.', 'wide group')],
 'fr9': [('09-add-scim-group.webp', 'Import SCIM group. The groups on the left are the groups in the company directory that Sentritec One has not yet imported.', 'wide')],
 'fr10': [('10-edit-group.webp', 'Editing a group created here: users move between Available and Members.', 'wide group'),
         ('10-edit-group-scim.webp', 'Editing a group from the company directory: the members are locked, the access levels are not.', 'wide group')],
}

# ---------------------------------------------------------------- data model per FR
SCIM_LOCK = '<span style="color:#ED5145;font-weight:700">*</span>'

DATA_MODEL = {
 'fr1': [
    ('User', 'One record per user. A user can be (1) added manually, (2) imported from a spreadsheet, or (3) synced from the company directory. This record underlies every FR in this document.', [
        ('First name ' + SCIM_LOCK, 'Text', 'Ali', 'Shown with the last name wherever the user appears.'),
        ('Last name ' + SCIM_LOCK, 'Text', 'Rahman', '&mdash;'),
        ('Email ' + SCIM_LOCK, 'Text', 'ali.rahman@example.com', 'Unique across the organisation. The invitation goes here.'),
        ('External ID ' + SCIM_LOCK, 'Text', 'EMP-1001', 'A stable identifier from the HRIS or IdP. On import it is checked before email to recognise an existing user.'),
        ('Groups ' + SCIM_LOCK, 'List', 'All Employees; Finance', 'Link to User group. A user may belong to any number of groups.'),
        ('Role', 'Enum<div class="enum-vals">(Normal User &middot; Admin)</div>', 'Normal User', 'A user is a Normal User unless <b>Assign as admin</b> is checked in Add User or Edit User, or the user is added in Settings &rarr; Admins &amp; Roles. An admin&rsquo;s row shows the admin role they hold.'),
        ('Source', 'Enum<div class="enum-vals">(Manual &middot; SCIM)</div>', 'Manual', '<ul><li><b>Manual</b> &mdash; created in this portal.</li><li><b>SCIM</b> &mdash; syncs automatically from the company directory; cannot be edited or deleted in Sentritec One.</li></ul>'),
        ('Start date', 'Date', '01-06-2026', 'Blank means the user is effective as soon as the record exists. Before this date the user&rsquo;s credentials are denied; Status is unchanged. See <a href="#br-03">BR-03</a>. With the end date it forms the validity period shown in the Validity column.'),
        ('End date', 'Date', '31-12-2026', 'Blank when no validity period is set; within one, the end date is required. Access stops the day after this date, and Status becomes Inactive; see <a href="#br-03">BR-03</a>.'),
        ('Credentials', 'List', 'Keycard; Sentritec Pass app', 'Link to Credential. PIN &middot; Keycard &middot; Face &middot; Sentritec Pass app.'),
        ('Door access', 'Enum<div class="enum-vals">(Enabled &middot; Disabled)</div>', 'Enabled', 'Changed by an admin, on the user details page or the bulk-actions bar. Disabled blocks the user at every door. See <a href="#br-01">BR-01</a> for the status change rule.<img src="ui/users/01-door-access-toggle.webp" alt="The Door Access toggle on the user details page" style="display:block;margin-top:8px;max-width:280px;width:100%;border:1px solid var(--rule);border-radius:8px;padding:6px 10px;background:#fff">'),
        ('App access', 'Enum<div class="enum-vals">(Enabled &middot; Disabled)</div>', 'Enabled', 'Derived from the Remote Unlock and Bluetooth Unlock permissions in the Mobile App section. See <a href="#br-02">BR-02</a>.'),
        ('Status', 'Enum<div class="enum-vals">(Not invited &middot; Pending &middot; Active &middot; Inactive)</div>', 'Active', 'Derived from the invitation, the user&rsquo;s sign-ins and the end date. See <a href="#br-03">BR-03</a>.'),
        ('Invitation sent', 'Date and time', '12-09-2026 09:41', 'When the invitation was last sent. Resending overwrites it.'),
        ('Last seen', 'Date and time', '29-09-2026 08:12', 'Derived. The last time the user was seen at a door or in the app.'),
    ], ['Field', 'Type', 'Example', 'Rules'],
     SCIM_LOCK + ' Cannot be edited on a SCIM user &mdash; the value syncs from the company directory.'),
 ],
 'fr2': [
    ('Add User form', 'The fields of the dialog. A missing required field is outlined in red; there is no helper text.', [
        ('First name', 'Text', 'Yes', '&mdash;', 'Outlined red when left empty.'),
        ('Last name', 'Text', 'Yes', '&mdash;', 'Outlined red when left empty.'),
        ('Email', 'Text', 'Yes', '&mdash;', 'Must be a valid email address.'),
        ('User groups', 'Multi-select', 'No', 'Empty', 'Any number of groups. Can be assigned later.'),
        ('Set validity period', 'Checkbox', 'No', 'Off', 'Checking it shows the two date fields; unchecking it hides them.'),
        ('Start date', 'Date', 'No', 'Today', 'Filled in when the period is checked. It can be changed but not cleared.'),
        ('End date', 'Date', 'When the period is on', '&mdash;', 'Must be on or after the start date.'),
        ('Assign as admin', 'Checkbox', 'No', 'Off', 'Checking it shows the Role field; unchecking it hides the field. Shown only to an admin whose role has access to Settings &rarr; Admins.'),
        ('Role', 'Select', 'When Assign as admin is on', 'Empty', 'The admin roles listed in Settings &rarr; Admins &amp; Roles. Once a role is selected, the notification the user will receive is shown beneath.'),
        ('Send invitation mailer now', 'Checkbox', 'No', 'Off', 'Checked: the invitation is emailed as the user is created. Unchecked: no email is sent and the invitation can be sent later. See <a href="#br-05">BR-05</a>.'),
    ]),
 ],
 'fr3': [
    ('Import Users form', 'Every input across the wizard, with the step it belongs to.', [
        ('CSV file', '1 &mdash; Upload', 'File', 'Yes', '&mdash;', 'Dropped on the page or picked via <b>Browse files</b>. Must parse as CSV and contain the first_name, last_name and email columns.'),
        ('Overwrite existing users', '2 &mdash; Configure', 'Toggle', 'No', 'Off', '<ul><li><b>On</b> &mdash; a row that matches an existing user updates that user&rsquo;s record.</li><li><b>Off</b> &mdash; a row that matches an existing user is not imported.</li></ul>New users are created either way.'),
        ("Send invitation mailer", '2 &mdash; Configure', 'Enum<div class="enum-vals">(Send to all users in the CSV &middot; Send to new users only &middot; Don&rsquo;t send invitations)</div>', 'Yes', 'Send to new users only', '<ul><li><b>Send to all users in the CSV</b> &mdash; every user in the file will receive the invitation email, new or existing.</li><li><b>Send to new users only</b> &mdash; only newly created users will receive the invitation email.</li><li><b>Don&rsquo;t send invitations</b> &mdash; no invitation email is sent; users can be invited later (<a href="#fr-06">FR-06</a>).</li></ul>'),
    ], ['Field', 'Step', 'Type', 'Required', 'Default', 'Rules']),
    ('Spreadsheet row', 'One row of the import file. One user per row; the column names are fixed.', [
        ('first_name', 'Text', 'Yes', '&mdash;', '&mdash;'),
        ('last_name', 'Text', 'Yes', '&mdash;', '&mdash;'),
        ('email', 'Text', 'Yes', '&mdash;', 'Identifies the user: an email that matches an existing user makes the row an update (see <a href="#ent-import-users-form"><b>Overwrite existing users</b></a>).'),
        ('external_id', 'Text', 'No', '&mdash;', 'A stable identifier from the HRIS or IdP. Also recognises an existing user, and is never overwritten once set.'),
        ('groups', 'Text', 'No', '&mdash;', 'Group names separated by a semicolon. Every name must already exist.'),
        ('start_date', 'Date', 'No', '&mdash;', 'Written DD-MM-YYYY. Stored as the user&rsquo;s start date.'),
        ('end_date', 'Date', 'No', '&mdash;', 'Written DD-MM-YYYY, on or after start_date. Stored as the user&rsquo;s end date.'),
    ]),
 ],
 'fr5': [
    ('Credential', 'One thing a user can present at a door: a PIN, a keycard, a face, or the Sentritec Pass app. A user may hold several keycards and one of everything else. The Credential column names which kind each field belongs to.', [
        ('PIN', 'PIN', 'Number', '&mdash;', '4&ndash;6 digits. One per user; unique across the organisation, including temporary key PINs. Replacing it takes effect at once.'),
        ('Card UID', 'Keycard', 'Text', '&mdash;', 'The card&rsquo;s UID, typed in or scanned; unique across the organisation.'),
        ('Card status', 'Keycard', 'Enum<div class="enum-vals">(Active &middot; Deactivated)</div>', 'Active', 'A deactivated card is kept for the record.'),
        ('Card last used', 'Keycard', 'Date and time', '&mdash;', 'Shown on each card tile: the last time that card opened a door.'),
        ('Face photo', 'Face', 'Image', '&mdash;', 'The reference photo matched at the reader &mdash; enrolled by the user from the app, or uploaded by an admin.'),
        ('Face enrolled on', 'Face', 'Date and time', '&mdash;', 'Set when the face photo is enrolled.'),
        ('Remote unlock', 'App', 'Yes / No', 'No', 'The user may open a door from the app, subject to the restrictions in Settings &rarr; Mobile Restriction:<ul><li><b>Geofence</b> &mdash; the phone must be inside the drawn area.</li><li><b>Wi-Fi</b> &mdash; the phone must be on an approved network.</li></ul>'),
        ('Bluetooth unlock', 'App', 'Yes / No', 'No', 'The user&rsquo;s phone unlocks a nearby door over Bluetooth automatically, without the app being opened.'),
        ('Bluetooth code', 'App', 'Text', 'Generated when the user is added', 'The code the system generates for the user&rsquo;s Bluetooth Unlock. It opens a door only while Bluetooth unlock is Yes. To regenerate it, an admin toggles Bluetooth Unlock off and on again. The old code then stops working at once.'),
    ], ['Field', 'Credential', 'Type', 'Default', 'Rules']),
 ],
 'fr6': [],
 'fr7': [],
 'fr8': [
    ('User group', 'A named set of users assigned the access levels its members get.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Displayed on the group list and on each member&rsquo;s details page.'),
        ('Source', 'Enum<div class="enum-vals">(Manual &middot; SCIM)</div>', 'Yes', 'Manual', '&mdash;'),
        ('Members', 'List', 'Yes', '&mdash;', 'References User records; at least one member is required. For a SCIM group the membership syncs from the company directory.'),
        ('Access levels', 'List', 'No', 'Empty', 'References Access level records. When empty, the group grants no doors.'),
        ('Last modified', 'Date and time', 'Yes', 'On create', 'Updated whenever the name, members or access levels change; for a SCIM group, also on each successful sync.'),
    ]),
 ],
 'fr9': [],
 'fr10': [],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('Door access',
     '<ul><li><b>Enabled</b> &mdash; the Door Access toggle on the user details page is on; the user&rsquo;s credentials are accepted at the doors their groups grant, within the user&rsquo;s validity period (<a href="#br-03">BR-03</a>).</li>'
     '<li><b>Disabled</b> &mdash; an admin switched the toggle off; every credential the user holds is denied at every reader.</li></ul>'
     'Default: <b>Enabled</b>.<br>'
     'Changed by: an admin, on the user details page or the bulk-actions bar. A passed end date changes Status (<a href="#br-03">BR-03</a>), not Door Access.'),
    ('App access',
     '<ul>'
     '<li><b>Enabled</b> &mdash; Remote Unlock or Bluetooth Unlock is on in the Mobile App section of the user details page; the user can unlock doors with the Sentritec Pass app.</li>'
     '<li><b>Disabled</b> &mdash; both permissions are off: switched off in the Mobile App section or from the bulk-actions bar, or by <b>Revoke access</b>; the app unlocks no door, but the user&rsquo;s keycard, PIN and face still open doors.</li>'
     '</ul>'
     'Default: <b>Disabled</b>.<br>'
     'App Access does not change Status: a user whose app access is revoked after signing in remains <b>Active</b>.'),
    ('Status',
     '<ul>'
     '<li><b>Not invited</b> &mdash; no invitation has been sent; the admin can send one from the row (<a href="#fr-06">FR-06</a>).</li>'
     '<li><b>Pending</b> &mdash; the invitation has been sent, but the user has not signed in to the Sentritec Pass app yet.</li>'
     '<li><b>Active</b> &mdash; the user has signed in to the Sentritec Pass app at least once.</li>'
     '<li><b>Inactive</b> &mdash; the end date has passed. From the day after the end date, every credential the user holds is denied at every reader.</li>'
     '</ul>'
     'A user whose end date has passed is <b>Inactive</b> even if they were never invited. A user whose start date has not come yet keeps their Status; every credential they hold is denied at every reader until the start date. Status does not change Door Access or App Access.'),
    ('Who appears on the list',
     'Every user in the organisation, admins included. An admin row differs only in the Role column.'), ],
 'fr2': [
    ('What a new user starts with',
     '<ul><li>Door Access <b>Enabled</b> and App Access <b>Disabled</b>.</li>'
     '<li>No PIN, keycard or face.</li>'
     '<li>A Bluetooth code, generated by the system. Bluetooth Unlock remains off until an admin toggles it on (<a href="#fr-05">FR-05</a>).</li>'
     '<li>The groups selected in the dialog.</li>'
     '<li>Role <b>Normal User</b>, or the selected admin role when <b>Assign as admin</b> is checked.</li>'
     '<li>Status <b>Not invited</b>, or <b>Pending</b> when <b>Send invitation mailer now</b> is checked.</li></ul>'
     'Emails sent:'
     '<ul><li><a href="../mailers/user-invitation.html" target="_blank" rel="noopener"><b>App invitation</b></a> &mdash; only when <b>Send invitation mailer now</b> is checked. The box is unchecked by default.</li>'
     '<li><a href="../mailers/admin-access-granted.html" target="_blank" rel="noopener"><b>Admin Access Granted</b></a> &mdash; when <b>Assign as admin</b> is checked '
     '(<a href="org-admin-admins-roles-srs.html#br-07" target="_blank" rel="noopener">Admins, Roles &amp; Permissions SRS, BR-07</a>).</li></ul>'),
 ],
 'fr3': [
    ('Groups are only ever added',
     'An import can add a user to groups, but it never removes a user from a group they are already in.'),
    ('The whole file is checked before anything is written',
     'Rows that failed remain on screen with their reason, so the admin can correct the file and reupload.'),
 ],
 'fr5': [
    ('A PIN is unique across the organisation',
     '<ul>'
     '<li>A user’s PIN must differ from every other PIN in the organisation. This covers both user PINs and temporary key PINs.</li>'
     '<li>The check also counts deleted users and expired temporary keys.</li>'
     '<li>Typed in by an admin → a duplicate is refused with <b>PIN is already in use</b>.</li>'
     '<li>Randomly generated (temporary keys) → the system silently regenerates until the PIN is unique; the admin only sees the final PIN.</li>'
     '<li>Two admins generate the same PIN at the same moment → the later save is refused with <b>PIN is already in use</b>.</li>'
     '</ul>'),
    ('A credential on its own opens nothing',
     'A credential only tells the reader who the user is. The access levels of the user&rsquo;s groups determine which doors open. So a user who holds a credential but belongs to no group cannot open any door.'
     '<div style="margin-top:10px"><b>Example:</b> Ali holds a keycard and is in the Finance group. The keycard opens only the doors in Finance&rsquo;s access levels.</div>'),
 ],
 'fr6': [
 ],
 'fr7': [
    ('Every bulk action can be repeated safely',
     'A bulk action changes only the selected users who are not already in that state; the others are left as they are. Running the same action again changes nothing.'
     '<div style="margin-top:10px"><b>Example:</b> 10 users are selected and door access is enabled. 3 of them already had door access Enabled, so only the other 7 change.</div>'),
    ('Delete cannot be undone',
     'A deleted user loses access immediately. Their group memberships and credential records are removed with them.'),
 ],
 'fr8': [
    ('Doors are granted only through an access level',
     'Doors cannot be added to a group one by one. The group is given access levels, and each access level names its own set of doors.'),
    ('A user may belong to several groups',
     'A user’s door access is the combined access of all the groups they belong to.'),
    ('Group membership alone opens nothing',
     'Membership determines which doors a user may open. To open one, the user must also:'
     '<ul><li>hold a credential required by that door,</li>'
     '<li>be within their validity period, and</li>'
     '<li>present the credential during the access level’s allowed times (access granted duration).</li></ul>'),
 ],
 'fr9': [
    ('One group per directory group',
     'Each imported group maps exclusively to a single directory group — directory groups are never combined or nested here. To group users from several directory groups, nest those groups in the identity provider.'),
    ('The directory owns the membership',
     'Members sync from the company directory and cannot be edited here. Access levels are assigned in Sentritec One and are never sent back to the directory.'),
 ],
 'fr10': [
    ('Changes take effect immediately',
     'The next credential presented at a door is checked against the new access.'),
    ('The directory owns the name and members',
     'For a SCIM group, the name and member list sync from the company directory and cannot be edited here. Only the access levels are assigned in Sentritec One.'),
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
table.sub td:first-child{width:30%;font-weight:600;color:var(--ink)}table.sub tr.cont td:first-child{width:auto;font-weight:400;color:var(--ink-soft)}table.sub td a,table.spec td a,figcaption a{color:var(--chrome);font-weight:500;text-decoration:underline;text-underline-offset:2px}table.sub td a:hover,table.spec td a:hover{color:var(--chrome-soft)}figure[id^="fig-"],span[id^="br-"],h4[id^="fr-"],h4[id^="ent-"],h3[id]{scroll-margin-top:64px}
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

FIG = [2]  # Figures 1 and 2 are the hand-drawn module diagrams in section 3
def shot(file, caption, cls='', note=''):
    FIG[0] += 1
    tail = f' {note}' if note else ''
    return (f'<figure class="shot {cls}" id="fig-{FIG[0]}"><a href="{UI_DIR}/{file}" target="_blank" rel="noopener">'
            f'<img src="{UI_DIR}/{file}" alt="{esc(caption)}" loading="lazy"></a>'
            f'<figcaption><b>Figure {FIG[0]}</b> — {esc(caption)}{tail}</figcaption></figure>')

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
<div class="module"><h3>Who gets door access?</h3>{MODULE_ONE_LINE}<figure class="fig" id="fig-1" style="margin:18px 0 0"><div class="canvas" style="max-width:660px;margin:0 auto;padding:18px"><svg viewBox="0 0 720 430" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Users on the left are organised into user groups on the right; Ali appears in All Employees and Finance" font-family="IBM Plex Sans, sans-serif" style="min-width:0"><text x="96" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">USERS</text><text x="520" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">GROUPS</text><circle cx="72" cy="68" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 91 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="68" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 91 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="126" r="7.5" fill="#191919"/><path d="M61 150 a11 11 0 0 1 22 0 z" fill="#191919"/><circle cx="120" cy="126" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 149 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="242" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 265 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="242" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 265 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="300" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 323 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="300" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 323 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="358" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 381 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="358" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 381 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><text x="72" y="168" text-anchor="middle" font-size="12" fill="#191919" font-weight="600">Ali</text><path d="M172 220 h64" stroke="#CFCBC2" stroke-width="8" stroke-linecap="round"/><path d="M232 204 L260 220 L232 236 Z" fill="#CFCBC2"/><rect x="296" y="52" width="128" height="340" rx="14" fill="none" stroke="#8389B5" stroke-width="1.8" stroke-dasharray="5 5"/><text x="360.0" y="414" text-anchor="middle" font-size="13" fill="#3E3E3C">All Employees</text><circle cx="338" cy="78" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 101 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="78" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 101 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="131" r="7.5" fill="#191919"/><path d="M327 155 a11 11 0 0 1 22 0 z" fill="#191919"/><circle cx="382" cy="131" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 154 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="237" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 260 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="237" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 260 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="290" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 313 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="290" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 313 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="343" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 366 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="343" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 366 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><rect x="462" y="52" width="168" height="118" rx="14" fill="none" stroke="#8389B5" stroke-width="1.8" stroke-dasharray="5 5"/><text x="546.0" y="192" text-anchor="middle" font-size="13" fill="#3E3E3C">Finance</text><circle cx="502" cy="96" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M492 119 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="546" cy="96" r="7.5" fill="#191919"/><path d="M535 120 a11 11 0 0 1 22 0 z" fill="#191919"/><circle cx="590" cy="96" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M580 119 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><rect x="462" y="232" width="168" height="118" rx="14" fill="none" stroke="#8389B5" stroke-width="1.8" stroke-dasharray="5 5"/><text x="546.0" y="372" text-anchor="middle" font-size="13" fill="#3E3E3C">HR</text><circle cx="514" cy="276" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M504 299 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="578" cy="276" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M568 299 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/></svg></div><figcaption><b>Figure 1</b> — users are organised into user groups; Ali belongs to All Employees and Finance</figcaption></figure><figure class="fig" id="fig-2" style="margin:18px 0 0"><div class="canvas" style="max-width:660px;margin:0 auto;padding:18px"><svg viewBox="0 0 720 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A user holds credentials — PIN, keycard, face or the Sentritec Pass app — and presents one at the door" font-family="IBM Plex Sans, sans-serif" style="min-width:0"><text x="100" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">USER</text><text x="360" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">CREDENTIALS</text><text x="630" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">DOOR</text><circle cx="100" cy="130" r="11" fill="#191919"/><path d="M83 167 a17 17 0 0 1 34 0 z" fill="#191919"/><text x="100" y="196" text-anchor="middle" font-size="13" fill="#191919" font-weight="600">Ali</text><path d="M140 150 L280 80" stroke="#CFCBC2" stroke-width="2" fill="none"/><path d="M140 150 L280 138" stroke="#CFCBC2" stroke-width="2" fill="none"/><path d="M140 150 L280 196" stroke="#CFCBC2" stroke-width="2" fill="none"/><path d="M140 150 L280 254" stroke="#CFCBC2" stroke-width="2" fill="none"/><text x="205" y="122" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="1.5" fill="#6E6B66">HOLDS</text><rect x="280" y="58" width="160" height="44" rx="10" fill="none" stroke="#8389B5" stroke-width="1.8"/><text x="360" y="85" text-anchor="middle" font-size="12.5" fill="#3E3E3C">PIN</text><path d="M440 80 L505 150" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="280" y="116" width="160" height="44" rx="10" fill="none" stroke="#8389B5" stroke-width="1.8"/><text x="360" y="143" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Keycard</text><path d="M440 138 L505 150" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="280" y="174" width="160" height="44" rx="10" fill="none" stroke="#8389B5" stroke-width="1.8"/><text x="360" y="201" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Face</text><path d="M440 196 L505 150" stroke="#CFCBC2" stroke-width="2" fill="none"/><rect x="280" y="232" width="160" height="44" rx="10" fill="none" stroke="#8389B5" stroke-width="1.8"/><text x="360" y="252" text-anchor="middle" font-size="12.5" fill="#3E3E3C">Sentritec Pass app</text><text x="360" y="267" text-anchor="middle" font-size="10.5" fill="#6E6B66">Remote or Bluetooth unlock</text><path d="M440 254 L505 150" stroke="#CFCBC2" stroke-width="2" fill="none"/><path d="M512 150 h34" stroke="#CFCBC2" stroke-width="8" stroke-linecap="round"/><path d="M542 134 L570 150 L542 166 Z" fill="#CFCBC2"/><text x="528" y="122" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="1.5" fill="#6E6B66">PRESENTS</text><rect x="598" y="95" width="64" height="115" rx="6" fill="none" stroke="#191919" stroke-width="2"/><circle cx="612" cy="155" r="3.5" fill="#191919"/></svg></div><figcaption><b>Figure 2</b> — a user holds credentials and presents one at the door; their groups determine which doors open</figcaption></figure></div>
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

    # A view-only FR may carry no flow diagram (svg=None) — skip the figure
    # and its number so the remaining figures stay in sequence.
    fig_html = ''
    if fg['svg']:
        FIG[0] += 1
        fig_html = (f'<figure class="fig" id="fig-{FIG[0]}" style="animation-delay:{0.04 * i:.2f}s">'
                    f'<div class="flow-card"><div class="canvas">{fg["svg"]}</div>'
                    f'<div class="legend" style="margin:14px 0 4px">{legend}</div></div>'
                    f'<figcaption><b>Figure {FIG[0]}</b> — {esc(fr["name"])} — flow</figcaption></figure>')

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

    # Two or more screenshots captioned "Step N ..." render as one
    # carousel — a single frame with left/right arrows and dots —
    # instead of stacked figures. Other screenshots keep the grid.
    import re as _sre
    ui_list = UI.get(fg['id'], [])
    # Consecutive screenshots captioned "Step N ..." or "Result pop-up ..."
    # group into a carousel (one frame, arrows + dots); everything else
    # keeps the grid.
    def _grp(u):
        cls = (u[2] if len(u) > 2 else '')
        if 'group' in cls.split():
            return 'group'
        if _sre.match(r'Step \d', u[1]):
            return 'step'
        if u[1].startswith('Result pop-up'):
            return 'result'
        return None
    def _shot(u):
        # strip the grouping marker before it reaches the figure class
        cls = (u[2] if len(u) > 2 else '')
        return shot(u[0], u[1], ' '.join(c for c in cls.split() if c != 'group'),
                    u[3] if len(u) > 3 else '')
    segs = []
    for u in ui_list:
        k = _grp(u)
        if segs and segs[-1][0] == k:
            segs[-1][1].append(u)
        else:
            segs.append([k, [u]])
    CHEV_L = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
    CHEV_R = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'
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
<p class="claim">{esc(fr['claim'])}</p>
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
