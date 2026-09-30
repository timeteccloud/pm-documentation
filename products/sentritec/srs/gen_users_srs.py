#!/usr/bin/env python3
"""Sentritec SRS — Users & User Groups. One page per functional
requirement, each with its diagram, screens, data model and business rules.

Run:
    python3 gen_users_srs.py users-srs.html            # screenshots read from ui/
    python3 gen_users_srs.py users-srs.html --inline   # one self-contained file
Built from docs/srs/_template/gen_srs_template.py. Edit this file, never the HTML.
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


# ================================================================ DOCUMENT CONTENT
# ----------------------------------------------------------------------------
# Generated from gen_srs_template.py. Edit this block, not the page below.
# Conventions: one FR per behaviour; plain product language; 1.1 starts
# "This document specifies ...", 3.1 starts "To ..."; anything unsettled is
# wrapped in KIV(...). Diagrams: keep the first line of a node short, and use
# via='down' only when both nodes sit in the same column.
# ----------------------------------------------------------------------------

MODULE = 'Users & User Groups'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST220926-2 - SentriTec One - (Users &amp; User Groups) SRS'
DOC_TITLE_PLAIN = 'ST220926-2 - SentriTec One - (Users & User Groups) SRS'
BYLINE = 'Prepared (by Siti Aisyah) 22/09/2026; Last Updated 22/09/2026, 9:10 AM'

B = '→'
KIV = lambda t: f'<span class="kiv-inline">{t}<span class="kiv-tag">KIV</span></span>'

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Users module of Sentritec One: the user list and the group list, '
           'what an admin can do on each, and where every action leads.')
SCOPE = [
    '<b>Users:</b> the user list, adding users manually, importing users from a spreadsheet, and each user&rsquo;s detail page.',
    '<b>User groups:</b> creating and editing groups, binding access levels, and importing groups from the company directory.',
    '<b>Credentials:</b> PIN, keycard, face and app credentials &mdash; assigning, replacing and importing them.',
    '<b>Invitations:</b> sending and resending the app invitation, singly or in bulk.',
]
GLOSSARY = [
    ('Access level', 'A named set of doors and the times they may be opened. A group reaches doors only through an access level.'),
    ('Access user', 'A user who opens doors but does not operate the portal.'),
    ('App access', 'Whether a user has been invited to the Sentritec Pass app, is using it, or has had it withdrawn.'),
    ('Bulk-actions bar', 'The toolbar that appears above the table when rows are ticked. An action on it applies to every ticked row at once.'),
    ('Company directory', "The organisation's identity provider (IdP), such as Microsoft Entra ID or Google Workspace. Sentritec One syncs users and groups from it over SCIM."),
    ('Credential', 'What a user presents at a door: a PIN, a keycard, their face, or the Sentritec Pass app on their phone.'),
    ('Credential gap', 'The user can reach a door through a group but does not hold the credential that door asks for.'),
    ('CSV', 'A spreadsheet saved as plain text, one user per row. The format used for import.'),
    ('Enum', 'A field that holds exactly one value from a fixed list. The valid values are named in the Rules column.'),
    ('External ID', 'A stable identifier a user carries in from the HRIS or IdP, such as an employee number. On import it is the first key used to recognise an existing user.'),
    ('Filter', 'A choice made above a column that hides every row that does not match it.'),
    ('Geofence', 'The area drawn around a building. Remote unlock works only inside it.'),
    ('Group membership', 'The link that places one user in a user group, giving them that group’s door access.'),
    ('Invitation', 'The email that lets a user sign in to the Sentritec Pass app on their phone.'),
    ('SCIM', 'The standard Sentritec One uses to keep users and groups in step with the company directory. Records that arrived that way are marked SCIM.'),
    ('Source', 'Where a record came from: Manual, typed in Sentritec One, or SCIM, synced from the company directory.'),
    ('User group', 'A named set of users. Access levels are bound to the group, so joining it grants those doors.'),
    ('Validity period', 'The dates between which a user may open doors.'),
    ('KIV', 'Keep in view — a point still to be confirmed.'),
]

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. The Users module is '
               'where an admin manages users, their group memberships and their door credentials.')
OVERVIEW_SHOT = None
ROLES = [
    ('User Admin', '<ul style="margin:0;padding-left:18px"><li>Adds, edits and removes users and groups</li><li>Enrols credentials</li><li>Sends invitations</li><li>Binds access levels to groups</li></ul>'),
    ('Access user', 'Appears on the list. Receives the invitation, signs in to the app, and presents a credential at a door.'),
    ('Company directory', 'The identity provider (IdP). Supplies the users and groups marked SCIM; their names and membership sync from it and cannot be changed here.'),
]
CONSTRAINTS = [
    'Web only. The module is not available in the Sentritec Pass app.',
    'This module cannot make a user an admin. Admins are created in Settings &rarr; Admins &amp; Roles.',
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
)
MODULE_PURPOSE = ('To give the admin a single place to add users, organise them into groups, '
                  'and issue their door credentials.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('User Admin', 'View', 'Both tabs, a user&rsquo;s page and a group&rsquo;s page.'),
    ('User Admin', 'Create / edit', 'Users, groups, credentials, who belongs to which group, and which doors each group can open.'),
    ('User Admin', 'Send invitation', _ul(['When: a user is ready to start using the Sentritec Pass app',
                                           'Where: (1) the send icon on the row, (2) the bulk-actions bar for several users at once, or (3) the Mobile App section on the user&rsquo;s page'])),
    ('Access user', 'Receive invitation', 'By the <a href="../mailers/user-invitation.html" target="_blank" rel="noopener">Pass User Invitation</a> email. It shows how to get the Sentritec Pass app.'),
]
FRS_HINT = ('Nine requirements: FR-01 to FR-06 cover users, FR-07 to FR-09 cover user groups. '
            'Each has its own diagram, screens, records and rules.')

# ---------------------------------------------------------------- diagrams, one per FR
figures = []

# FR-01 is view-only — no flow diagram; the sheet renders without a figure.
figures.append(dict(id='fr1', svg=None))

f = Flow(['Admin', 'System'], 6)
f.n('start', 0, 0, ['Users → Add User'], 'start')
f.n('form', 1, 0, ['Name and email', 'groups and dates optional'])
f.n('check', 2, 0, ['Fields complete?'], 'decision')
f.n('reject', 2, 1, ['Field outlined red', 'nothing created'], 'alt')
f.n('create', 3, 0, ['User created', 'Active · not invited'], 'system')
f.n('top', 4, 0, ['Top of the list'], 'ok')
f.e('start', 'form'); f.e('form', 'check'); f.e('check', 'create', 'complete')
f.e('check', 'reject', 'missing', via='down', kind='alt'); f.e('create', 'top')
figures.append(dict(id='fr2', svg=f.render('An admin fills the Add User form; complete fields create the user, incomplete fields are refused.')))

f = Flow(['Admin', 'System'], 7)
f.n('open', 0, 0, ['Import → Users (CSV)'], 'start')
f.n('file', 1, 0, ['File dropped'])
f.n('config', 2, 0, ['Add or update', 'who gets invited'])
f.n('check', 3, 1, ['Every row checked'], 'system')
f.n('review', 4, 0, ['Review shown', 'failed rows marked'])
f.n('write', 5, 1, ['Accepted rows created', 'failed rows skipped'], 'system')
f.n('done', 6, 0, ['Imported and skipped', 'counts reported'], 'ok')
f.e('open', 'file'); f.e('file', 'config'); f.e('config', 'check')
f.e('check', 'review'); f.e('review', 'write', 'confirm'); f.e('write', 'done')
figures.append(dict(id='fr3', svg=f.render('A spreadsheet is uploaded, every row is checked, the admin reviews the result and only the rows that passed are created.')))

f = Flow(['Admin', 'System', 'Door'], 6)
f.n('open', 0, 0, ['Name clicked'], 'start')
f.n('page', 1, 0, ['Credentials tab', 'PIN · keycard · face · app'])
f.n('set', 2, 0, ['Credential set', 'or withdrawn'])
f.n('store', 2, 1, ['Record updated', 'list column follows'], 'system')
f.n('door', 4, 2, ['Door opens', 'if a group grants it'], 'ok')
f.n('gap', 4, 1, ['Credential gap', 'flagged on the list'], 'alt')
f.e('open', 'page'); f.e('page', 'set'); f.e('set', 'store', via='down')
f.e('store', 'door', 'credential matches'); f.e('store', 'gap', 'none matches', kind='alt')
figures.append(dict(id='fr4', svg=f.render('An admin opens a user and sets their credentials; a door opens only when the user holds the credential it asks for.')))

f = Flow(['Admin', 'System', 'User'], 6)
f.n('click', 0, 0, ['Send icon clicked'], 'start')
f.n('mail', 1, 1, ['Invitation emailed', 'send time stamped'], 'email')
f.n('invited', 2, 1, ['App access: Invited'], 'system')
f.n('setup', 3, 2, ['Link opened', 'signed in · phone paired'])
f.n('inuse', 4, 1, ['App access: In use'], 'ok')
f.e('click', 'mail'); f.e('mail', 'invited', via='down'); f.e('invited', 'setup')
f.e('setup', 'inuse')
figures.append(dict(id='fr5', svg=f.render('The admin sends the invitation, the user signs in to the app and their app access moves from Invited to In use.')))

f = Flow(['Admin', 'System'], 6)
f.n('tick', 0, 0, ['Rows ticked'], 'start')
f.n('bar', 1, 1, ['Bulk-actions bar appears', 'count shown'], 'system')
f.n('pick', 2, 0, ['Action chosen'])
f.n('ask', 3, 0, ['Deleting?'], 'decision')
f.n('confirm', 3, 1, ['Confirmation asked', 'names who is removed'], 'alt')
f.n('apply', 4, 1, ['Applied in one pass', 'rows already set are skipped'], 'system')
f.n('done', 5, 0, ['Count reported', 'selection cleared'], 'ok')
f.e('tick', 'bar'); f.e('bar', 'pick'); f.e('pick', 'ask')
f.e('ask', 'apply', 'no'); f.e('ask', 'confirm', 'yes', via='down', kind='alt')
f.e('confirm', 'apply'); f.e('apply', 'done')
figures.append(dict(id='fr6', svg=f.render('Ticked rows raise a bulk-actions bar; the chosen action is applied to every row at once, with a confirmation only for delete.')))

f = Flow(['Admin', 'System', 'Members'], 6)
f.n('start', 0, 0, ['Group → New Group'], 'start')
f.n('name', 1, 0, ['Name and users'])
f.n('levels', 2, 0, ['Access levels ticked', 'doors shown per level'])
f.n('create', 3, 1, ['Group created', 'last modified stamped'], 'system')
f.n('gain', 4, 2, ['Members gain the doors', 'at once'], 'ok')
f.e('start', 'name'); f.e('name', 'levels'); f.e('levels', 'create')
f.e('create', 'gain')
figures.append(dict(id='fr7', svg=f.render('An admin names a group, picks its users and its access levels; on create the members gain those doors at once.')))

f = Flow(['Admin', 'System', 'Members'], 6)
f.n('edit', 0, 0, ['Edit icon clicked'], 'start')
f.n('source', 1, 0, ['From the directory?'], 'decision')
f.n('locked', 1, 1, ['Members locked', 'access still editable'], 'alt')
f.n('change', 2, 0, ['Name · members', 'access levels'])
f.n('save', 3, 1, ['Saved', 'what changed reported'], 'system')
f.n('effect', 4, 2, ['Doors gained or lost', 'at once'], 'ok')
f.e('edit', 'source'); f.e('source', 'change', 'no'); f.e('source', 'locked', 'yes', via='down', kind='alt')
f.e('locked', 'change'); f.e('change', 'save'); f.e('save', 'effect')
figures.append(dict(id='fr8', svg=f.render('An admin edits a group; a directory group keeps its members locked, and saving moves every member door access at once.')))

f = Flow(['Admin', 'System', 'Directory'], 6)
f.n('open', 0, 0, ['Add SCIM Group'], 'start')
f.n('ask', 1, 2, ['Groups not yet taken in', 'with member counts'], 'system')
f.n('pick', 2, 0, ['Groups ticked'])
f.n('policy', 3, 0, ['Access levels ticked', 'applied to all of them'])
f.n('made', 4, 1, ['Groups created', 'marked SCIM'], 'system')
f.n('sync', 5, 1, ['Membership kept in step'], 'ok')
f.e('open', 'ask'); f.e('ask', 'pick'); f.e('pick', 'policy')
f.e('policy', 'made'); f.e('made', 'sync')
figures.append(dict(id='fr9', svg=f.render('The admin picks groups the company directory knows about, gives them a shared access policy, and their membership is then kept in step.')))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View user list',
    claim='The admin can see every user in one table, whether or not they have door access yet — their role, source, validity period, credentials, door access and app access. Each row also has actions to send the app invitation or delete the user.',
    actor='User Admin',
    surface='Web',
    trigger='The admin opens Users from the sidebar, or returns to the page.',
    pre=['The admin is signed in and has permission to view the Users module.',
         'At least one user exists; otherwise the page shows its empty state.'],
    steps=['Admin opens Users. The page opens on the tab used last; on the first visit it opens the User tab.',
           'Admin narrows the list with the search box, a column filter, or by sorting a column.',
           'Admin clicks a name to open that user&rsquo;s details page, or uses a row action: send the app invitation (FR-05) or delete the user.'],
    post='&mdash;',
    alt=[f'No users yet {B} the page shows its empty state, with <b>Add a user</b> and <b>Import from CSV</b> in place of the table.',
         f'The list is exported {B} the spreadsheet columns are First Name, Last Name, Email, Role, Source, Validity, Pin, Keycard, Face Unlock, Bluetooth Unlock, Remote Unlock, Door Access and App Access (refer to <a href="#fig-3">Figure 3</a>).']),

 'fr2': dict(fid='FR-02', name='Add user',
    claim='Adding a user creates the record only. No invitation goes out, no credential is enrolled, and no door opens until the user is in a group that carries an access level.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Add User</b> on the User tab.',
    pre=['The admin is on the Users page, User tab.'],
    steps=['Admin clicks <b>Add User</b>.',
           'Admin types a first name, a last name and an email address. All three are required.',
           'Admin may tick one or more groups the user joins straight away.',
           'Admin may switch on a validity period and give the dates their access runs between.',
           'Admin clicks <b>Create</b>. The user appears at the top of the list.'],
    post='The user exists with door access Enabled. A door still opens only once they hold a credential and belong to a group that grants one.',
    alt=[f'A required field is empty, or the email is not a valid address {B} the field is outlined in red and nothing is created.',
         f'A validity period is switched on with no end date {B} the end date is required before Create will save.',
         f'An end date earlier than the start date {B} refused, with the message on the end date.',
         f'No group is ticked {B} the user is created with no doors; groups can be added later from the list or their own page.',
         f'The user needs portal rights {B} not done here. They are promoted in Settings &rarr; Admins &amp; Roles.']),

 'fr3': dict(fid='FR-03', name='Import users',
    claim='An import only ever adds. A row can put a user into a group, but no import can take a user out of one, because losing access by accident is the worse mistake.',
    actor='User Admin',
    surface='Web',
    trigger='The admin picks <b>Import</b> &rarr; <b>Import users (CSV)</b> on the User tab.',
    pre=['A spreadsheet saved as CSV, carrying the columns listed on the first step.'],
    steps=['Admin opens <b>Import</b> and picks <b>Import users (CSV)</b>. The first step lists every column, which of them are required, and which can be used to recognise someone who already exists.',
           'Admin downloads the template, fills it in, and drops the file on the page.',
           'Admin chooses whether the file only adds users or also updates users who already exist, and who receives an invitation: everyone in the file, only the new users, or nobody.',
           'Every row is checked. The review step lists them and marks the ones that cannot be imported, with the reason.',
           'Admin confirms. Only the rows that passed are created, and the page reports how many were imported and how many were skipped.'],
    post='The users in the accepted rows exist, are Active, carry whichever groups the file named, and have been invited if the admin chose that.',
    alt=[f'A row is missing a first name, last name, email or role {B} the row is marked and skipped; the rest still import.',
         f'The email is already in use, or appears twice in the file {B} the row is skipped.',
         f'A date is not written DD-MM-YYYY, or the end date falls before the start date {B} the row is skipped.',
         f'A group name in the file does not exist {B} the row is skipped and the unknown name is named in the reason.',
         f'Nobody is invited {B} the users exist and the invitations are sent later (FR-05).']),

 'fr4': dict(fid='FR-04', name='Manage credentials',
    claim='A group decides which doors a user may open; the credential decides whether the door actually opens. A user can hold every credential and still open nothing.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks a name on the User tab.',
    pre=['The user exists.'],
    steps=['Admin clicks a name. The user&rsquo;s page opens on <b>Credentials</b>.',
           'The page lists the four credentials &mdash; PIN, keycard, face and the Sentritec Pass app &mdash; and what the user holds today.',
           'Admin sets or replaces a PIN, adds or deactivates a keycard, uploads a reference photo for face unlock, or switches remote unlock and Bluetooth unlock on or off.',
           'Admin switches to <b>Door Access</b> to see every door the user can open and which group grants it, or to <b>Events</b> for their own door history.'],
    post='The user holds the credentials the admin set, and the Credentials column on the list follows.',
    alt=[f'The record came from the company directory {B} the header says so, and profile changes made here are overwritten on the next sync.',
         f'A keycard is deactivated rather than removed {B} it stops working at once but stays on the record with its last use, so the history still reads.',
         f'Remote unlock and Bluetooth unlock are switched separately {B} the app counts as a held credential while either one is on.',
         f'The user holds a door but not the credential it asks for {B} the row is reported as a credential gap and can be filtered for.']),

 'fr5': dict(fid='FR-05', name='Send invitation',
    claim='The invitation is about the app, not about doors. A user who never opens it can still badge in, and holding it back does not hold back their access.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks the send icon on a row, on the bulk-actions bar, or on the Mobile App section of the user&rsquo;s page.',
    pre=['The user has an email address.'],
    steps=['Admin clicks the send icon on the user&rsquo;s row.',
           'The invitation is emailed and the send time is stamped on the record.',
           'App access moves from <b>Not invited</b> to <b>Invited</b>.',
           'The user opens the link, signs in to the app and pairs a phone. App access then reads <b>In use</b>.'],
    post='The user has been invited and the record carries when.',
    alt=[f'The user was invited before {B} the icon reads Resend, and sending again replaces the recorded send time.',
         f'Several rows are ticked {B} the bulk-actions bar sends to all of them in one pass and reports the count.',
         f'App access was withdrawn {B} the row reads <b>Revoked</b> and stays there until an admin restores it. Door credentials are untouched.']),

 'fr6': dict(fid='FR-06', name='Edit users in bulk',
    claim='The bulk-actions bar changes only what it names. Enrolling a credential for twenty users does not touch their groups, and disabling door access does not delete anyone.',
    actor='User Admin',
    surface='Web',
    trigger='The admin ticks one or more rows on the User tab.',
    pre=['At least one row is ticked.'],
    steps=['Admin ticks the rows to change. A bar appears above the table with the count and the actions.',
           'Admin picks an action: enrol or withdraw a credential, set PINs, upload face photos, switch an app permission, add the users to groups, send invitations, enable or disable door access, or delete.',
           'For a credential or an app permission the admin chooses enrol or withdraw, then confirms.',
           'The change is applied to every ticked row in one pass, and the page reports how many rows actually changed.'],
    post='Every ticked user carries the change and the selection is cleared.',
    alt=[f'Every ticked user is already in the state the action would set {B} nothing changes and the page says so.',
         f'Delete is chosen {B} a confirmation names who will be removed and warns that their group memberships and credential records go with them.',
         f'A ticked user is a portal admin {B} the delete confirmation also warns that their portal access goes.',
         f'Users are added to a group they are already in {B} the existing membership is left as it is.']),

 'fr7': dict(fid='FR-07', name='Create user group',
    claim='A group is the access policy, not just a list of names. Doors reach a user only through the access levels bound to a group they belong to.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>New Group</b> on the Group tab.',
    pre=['At least one user exists; otherwise the tab offers Add Users first.'],
    steps=['Admin opens the Group tab and clicks <b>New Group</b>.',
           'Admin names the group and ticks the users who join it.',
           'Admin ticks the access levels the group grants. Each one can be opened to see the doors it covers.',
           'Admin clicks <b>Create</b>. The group appears at the top of the list with its member count, its access levels and when it was last changed.'],
    post='The group exists and its members carry its access levels.',
    alt=[f'No name {B} the field is outlined in red and nothing is created.',
         f'No access level is ticked {B} the group is created and reads <b>No access levels</b>; it groups users without granting doors.',
         f'There are no users at all {B} the tab offers <b>Go to Add Users</b> in place of the table.',
         f'There are users but no groups {B} the tab offers <b>Add a group</b>.']),

 'fr8': dict(fid='FR-08', name='Edit user group',
    claim='A group that came from the company directory can still be given doors here. Its name and its members belong to the directory; its access levels do not.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks the edit icon on a group row.',
    pre=['The group exists.'],
    steps=['Admin clicks the edit icon. The group opens with its users on the left and its access levels on the right.',
           'Admin renames the group, moves users in and out, or both.',
           'Admin ticks or unticks the access levels the group grants.',
           'Admin clicks <b>Save</b>. The page reports what changed &mdash; renamed, added, removed, access updated &mdash; and the row&rsquo;s Last Modified moves.'],
    post='The group carries the new name, members and access levels, and every member gains or loses those doors at once.',
    alt=[f'The group came from the company directory {B} the name and the member list are locked with a note saying so; the access levels stay editable.',
         f'Nothing was actually changed {B} nothing is written and Last Modified stays where it was.',
         f'A user is taken out of their only group {B} they keep their credentials but lose every door; their door access stays Enabled.',
         f'A group is no longer wanted {B} it is deleted from the bulk-actions bar after ticking its row.']),

 'fr9': dict(fid='FR-09', name='Import SCIM groups',
    claim='Taking a directory group in brings its name and its users, not its doors. What the group grants is decided here, and the same policy can be given to every group taken in at once.',
    actor='User Admin',
    surface='Web',
    trigger='The admin opens the menu beside <b>New Group</b> and picks <b>Add SCIM Group</b>.',
    pre=['The company directory is connected in Settings &rarr; SCIM Provisioning.'],
    steps=['Admin opens the menu beside <b>New Group</b> and picks <b>Add SCIM Group</b>.',
           'The page lists the groups the directory knows about that Sentritec One has not taken in yet, with how many users each holds.',
           'Admin ticks the groups to bring in.',
           'Admin ticks the access levels every group taken in will start with.',
           'Admin clicks <b>Create</b>. The groups appear on the list marked SCIM, and the page reports how many arrived.'],
    post='Each group exists, carries the chosen access levels, and its membership is kept in step with the directory.',
    alt=[f'A group is already in Sentritec One {B} it is not offered again.',
         f'No access level is ticked {B} the groups arrive with no doors and read <b>No access levels</b> until an admin sets them.',
         f'The access levels of one group are changed afterwards {B} only that group changes; the others keep what they were given.']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/users'
UI = {
 'fr1': [('01-user-list.webp', 'The Users page, User tab. Each column carries its own filter above the rows.', 'wide'),
         ('01-export-spreadsheet.webp', 'The exported list opened in Excel.', 'wide')],
 'fr2': [('02-add-user.webp', 'Add User. Name and email are required; groups and the validity period are not.', '')],
 'fr3': [('03-import-users.webp', 'Import users, step 1. Every column is listed with its example, whether it is required, and whether it can overwrite an existing value.', 'wide')],
 'fr4': [('04-credentials.webp', 'A user’s page, Credentials tab — PIN, three keycards, face unlock and the Sentritec Pass app.', 'wide'),
         ('04-credentials-empty.webp', 'The same card for someone with nothing enrolled yet.', 'wide')],
 'fr5': [],
 'fr6': [('06-bulk-actions.webp', 'Three rows ticked. The bulk-actions bar sits above the table, with delete kept apart from the rest.', 'wide')],
 'fr7': [('07-group-list.webp', 'The Group tab. One row per group, with its member count, source, access levels and when it last changed.', 'wide'),
         ('07-new-group.webp', 'New Group — users on the left, access levels on the right.', 'wide')],
 'fr8': [('08-edit-group.webp', 'Editing a group created here: users move between Available and Members.', 'wide'),
         ('08-edit-group-scim.webp', 'Editing a group from the company directory: the members are locked, the access levels are not.', 'wide')],
 'fr9': [('09-add-scim-group.webp', 'Add SCIM group. The groups on the left are the ones the directory knows about and Sentritec One has not taken in.', 'wide')],
}

# ---------------------------------------------------------------- data model per FR
SCIM_LOCK = '<span style="color:#ED5145;font-weight:700">*</span>'

DATA_MODEL = {
 'fr1': [
    ('User', 'One record per user. A user can be added manually, imported from a spreadsheet, or synced from the company directory.', [
        ('First name ' + SCIM_LOCK, 'Text', 'Ali', 'Shown with the last name wherever the user appears.'),
        ('Last name ' + SCIM_LOCK, 'Text', 'Rahman', '&mdash;'),
        ('Email ' + SCIM_LOCK, 'Text', 'ali.rahman@example.com', 'Unique across the organisation. The invitation goes here.'),
        ('External ID ' + SCIM_LOCK, 'Text', 'EMP-1001', 'A stable identifier from the HRIS or IdP. On import it is checked before email to recognise an existing user.'),
        ('Groups ' + SCIM_LOCK, 'List', 'All Employees; Finance', 'Link to User group. A user may belong to any number of groups.'),
        ('Role', 'Enum<div class="enum-vals">(Access user &middot; Admin)</div>', 'Access user', 'Every user starts as an Access user. Admins are assigned in Settings &rarr; Admins &amp; Roles, and their row shows the admin role they hold.'),
        ('Source', 'Enum<div class="enum-vals">(Manual &middot; SCIM)</div>', 'Manual', '<ul><li><b>Manual</b> &mdash; created in this portal.</li><li><b>SCIM</b> &mdash; syncs automatically from the company directory; cannot be edited or deleted inside portal.</li></ul>'),
        ('Valid from', 'Date', '01-06-2026', 'Blank means the user is effective as soon as the record exists.'),
        ('Valid until', 'Date', '31-12-2026', 'Blank means no end date. Access stops the day after this date.'),
        ('Credentials', 'List', 'Keycard; Sentritec Pass app', 'Link to Credential. PIN &middot; Keycard &middot; Face &middot; Sentritec Pass app.'),
        ('Door access', 'Enum<div class="enum-vals">(Enabled &middot; Disabled)</div>', 'Enabled', 'Set by the toggle on the user details page. Disabled blocks the user at every door. See <a href="#br-01">BR-01</a> for the status change rule.<img src="ui/users/01-door-access-toggle.webp" alt="The Door Access toggle on the user details page" style="display:block;margin-top:8px;max-width:280px;width:100%;border:1px solid var(--rule);border-radius:8px;padding:6px 10px;background:#fff">'),
        ('App access', 'Enum<div class="enum-vals">(In use &middot; Invited &middot; Not invited &middot; Revoked)</div>', 'In use', 'See <a href="#br-02">BR-02</a> for the status change rule.'),
        ('Invitation sent', 'Date and time', '12-09-2026 09:41', 'When the invitation was last sent. Resending overwrites it.'),
        ('Last seen', 'Date and time', '29-09-2026 08:12', 'Derived. The last time the user was seen at a door or in the app.'),
    ], ['Field', 'Type', 'Example', 'Rules'],
     SCIM_LOCK + ' Cannot be edited on a SCIM user &mdash; the value syncs from the company directory.'),
 ],
 'fr2': [
    ('Add User form', 'The fields of the dialog. A missing required field is outlined in red; there is no helper text.', [
        ('First name', 'Text', 'Yes', '&mdash;', 'Outlined red when left empty.'),
        ('Last name', 'Text', 'Yes', '&mdash;', 'Outlined red when left empty.'),
        ('Email', 'Text', 'Yes', '&mdash;', 'Must be a valid email address; stored lowercased.'),
        ('User groups', 'Multi-select', 'No', 'Empty', 'Any number of groups. Can also be assigned later, singly or in bulk.'),
        ('Set validity period', 'Checkbox', 'No', 'Off', 'Ticking reveals the two dates; unticking clears them.'),
        ('Start date', 'Date', 'No', 'Today', 'Filled in when the period is switched on; can be cleared for an open start.'),
        ('End date', 'Date', 'When the period is on', '&mdash;', 'Must be on or after the start date.'),
    ]),
 ],
 'fr3': [
    ('Spreadsheet row', 'One row of the import file. One user per row; the column names are fixed.', [
        ('first_name', 'Text', 'Yes', '&mdash;', 'Given name.'),
        ('last_name', 'Text', 'Yes', '&mdash;', 'Family name.'),
        ('role', 'Enum<div class="enum-vals">(Admin &middot; Access User)</div>', 'Yes', '&mdash;', 'Any other value fails the row.'),
        ('email', 'Text', 'Yes', '&mdash;', 'Must not already be in use and must not repeat within the file. Also the key that recognises an existing user.'),
        ('external_id', 'Text', 'No', '&mdash;', "The organisation's own identifier. Also a key, and never overwritten once set."),
        ('groups', 'Text', 'No', '&mdash;', 'Group names separated by a semicolon. Every name must already exist.'),
        ('start_date', 'Date', 'No', '&mdash;', 'Written DD-MM-YYYY. Stored as the user&rsquo;s Valid from.'),
        ('end_date', 'Date', 'No', '&mdash;', 'Written DD-MM-YYYY, on or after start_date. Stored as Valid until.'),
    ]),
 ],
 'fr4': [
    ('Credential', 'One thing a user can present at a door. A user may hold several of each kind of keycard and one of everything else.', [
        ('Kind', 'Enum<div class="enum-vals">(PIN &middot; Keycard &middot; Face &middot; Sentritec Pass app)</div>', 'Yes', '&mdash;', '&mdash;'),
        ('PIN', 'Number', 'No', '&mdash;', 'Digits. One per user; replacing it takes effect at once.'),
        ('Card number', 'Text', 'No', '&mdash;', 'Keycard only. Unique across the organisation.'),
        ('Card type', 'Enum<div class="enum-vals">(MIFARE Classic &middot; MIFARE DESFire &amp; FeliCa)</div>', 'No', '&mdash;', 'Keycard only.'),
        ('Card label', 'Text', 'No', '&mdash;', 'Keycard only. How the admin recognises the card, e.g. Office Card.'),
        ('Card state', 'Enum<div class="enum-vals">(Active &middot; Deactivated)</div>', 'No', 'Active', 'Keycard only. A deactivated card is kept for the record.'),
        ('Face enrolled on', 'Date and time', 'No', '&mdash;', 'Face only. Set when the user enrols from the app or an admin uploads a photo.'),
        ('Remote unlock', 'Yes / No', 'No', 'No', 'App only. The user may open a door from the app, and only inside the building geofence.'),
        ('Bluetooth unlock', 'Yes / No', 'No', 'No', 'App only. Nearby doors open without opening the app.'),
        ('Paired phone', 'List', 'No', 'Empty', 'App only. The phones the user has set the app up on, with when each was last used.'),
        ('Last used', 'Date and time', 'No', '&mdash;', 'Derived. The last time this credential opened a door.'),
    ]),
 ],
 'fr5': [],
 'fr6': [],
 'fr7': [
    ('User group', 'A named set of users that carries the access levels its members get.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown on the list and on every member&rsquo;s page.'),
        ('Source', 'Enum<div class="enum-vals">(Manual &middot; SCIM)</div>', 'Yes', 'Manual', '&mdash;'),
        ('Members', 'List', 'No', 'Empty', 'Link to User. For a SCIM group this comes from the company directory.'),
        ('Access levels', 'List', 'No', 'Empty', 'Link to Access level. Empty means the group grants no doors.'),
        ('Last modified', 'Date and time', 'Yes', 'On create', 'Moves whenever the name, the members or the access levels change. For a SCIM group, also on each successful sync.'),
    ]),
 ],
 'fr8': [],
 'fr9': [],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('Door access',
     '<ul><li><b>Disabled</b> &mdash; switched off by an admin; every credential the user holds is denied at every reader.</li><li><b>Expired</b> &mdash; the end date has passed; credentials are denied the same way, but access stopped on its own rather than by an admin.</li><li><b>Enabled</b> &mdash; everything else; the user&rsquo;s credentials are accepted at the doors their groups grant.</li></ul>'),
    ('App access',
     '<ul>'
     '<li><b>Revoked</b> &mdash; an admin has removed the user&rsquo;s app access; the app no longer works for them, but their other existing credentials &mdash; keycard, PIN, face &mdash; still open doors at the device.</li>'
     '<li><b>In use</b> &mdash; the user has signed in to the app for the first time.</li>'
     '<li><b>Invited</b> &mdash; the invitation has been sent, but the user has not signed in to the app yet.</li>'
     '<li><b>Not invited</b> &mdash; no invitation has been sent.</li>'
     '</ul>'),
    ('Who appears on the list',
     'Every user in the organisation, admins included. An admin row differs only in the Role column.'), ],
 'fr2': [
    ('What a new user starts with',
     'Door access Enabled, no credentials, no invitation sent, and whichever groups were ticked. The memberships carry no dates of their own.'),
    ('A validity period needs an end date',
     'With the toggle on, the end date is what makes the period temporary and is required. The start date may be left blank, which means the user starts straight away.'),
 ],
 'fr3': [
    ('Groups are only ever added',
     'A file can put a user into a group. It can never take one out.'),
    ('Everything imported lands Enabled',
     'The file carries no door-access column; a user is switched off afterwards from their details page if needed.'),
    ('The whole file is checked before anything is written',
     'Rows that failed stay on screen with their reason, so the admin can correct the file and upload it again.'),
    ('Updating users who already exist',
     KIV('Only adding is checked today. Recognising an existing user by email or external ID and updating them from the file is still to be confirmed.')),
 ],
 'fr4': [
    ('A credential on its own opens nothing',
     'Enrolling a credential never grants access. The doors come from the groups the user belongs to.'),
    ('The app counts as held while either switch is on',
     'Switching both remote unlock and Bluetooth unlock off leaves the user with no app credential.'),
    ('PINs readable in the portal',
     KIV('The PIN is shown in the portal today so an admin can pass it on. Whether an admin should be able to set one but never read it back is still to be confirmed.')),
 ],
 'fr5': [
    ('App access is worked out, not typed',
     'A paired phone reads In use. Otherwise the invitation decides Invited or Not invited. Revoked is the only value an admin sets.'),
    ('Only the most recent send is kept',
     'Resending replaces the recorded time, and the row reports how long ago it went.'),
 ],
 'fr6': [
    ('Every bulk action can be repeated safely',
     'Applying the same action twice leaves the same result; rows already in the target state are skipped.'),
    ('The count reports what changed',
     'The message names the rows that actually changed, not the rows that were ticked.'),
    ('Delete cannot be undone',
     'A deleted user loses access at once, and their group memberships and credential records go with them.'),
 ],
 'fr7': [
    ('Doors are granted only through an access level',
     'A group cannot be given a door directly, so every door a group opens is visible on the Access Levels page.'),
    ('A user may belong to several groups',
     'The doors they can open are everything their groups grant, taken together.'),
    ('Being in a group is not enough',
     'A member still needs a credential and a live validity period before a door actually opens for them.'),
 ],
 'fr8': [
    ('Membership changes take effect at once',
     'There is no publish step. The next badge read uses the new access.'),
    ('The directory owns what it owns',
     'For a group taken in from the company directory, the name and the member list come from the directory; only the access levels are set here.'),
 ],
 'fr9': [
    ('The directory owns users, Sentritec One owns doors',
     'Membership is kept in step from the directory. The access levels bound to the group are never sent back to it.'),
    ('The shared policy is a starting point',
     'It is applied once, when the groups arrive. Each group is edited on its own afterwards.'),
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
table.sub td:first-child{width:30%;font-weight:600;color:var(--ink)}table.sub tr.cont td:first-child{width:auto;font-weight:400;color:var(--ink-soft)}table.sub td a,table.spec td a{color:var(--chrome);font-weight:500;text-decoration:underline;text-underline-offset:2px}table.sub td a:hover,table.spec td a:hover{color:var(--chrome-soft)}figure[id^="fig-"],span[id^="br-"]{scroll-margin-top:64px}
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
table.dm td:nth-child(2),table.dm td:nth-child(3):not(:last-child){white-space:nowrap}table.dm .enum-vals{white-space:normal;max-width:200px;font-size:12.3px;line-height:1.5;color:var(--muted);margin-top:3px}
table.dm th:last-child,table.dm td:last-child{width:38%;min-width:220px}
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
</style>
<div class="gloss-fab">
  <button type="button" class="gloss-btn" id="glossBtn" aria-expanded="false" aria-controls="glossPanel">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H19v3H6.5A2.5 2.5 0 0 1 4 20.5z"/><path d="M8 7.5h7M8 11h5"/></svg>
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
</body></html>'''

# ================================================================ PAGE (no edits needed below)
def li(t):
    if t.startswith('[KIV] '):
        return f'<li class="kiv-li">{t[6:]} <span class="kiv-tag">KIV</span></li>'
    return f'<li>{t}</li>'

def table(headers, rows, cls='sub', merge_first=False):
    # merge_first: consecutive rows sharing the first cell share it via rowspan.
    body, i, rows = [], 0, list(rows)
    while i < len(rows):
        r = rows[i]
        kiv = any('kiv-tag' in c for c in r)
        cls_ = ' class="kiv"' if kiv else ''
        span = 1
        if merge_first:
            while i + span < len(rows) and rows[i + span][0] == r[0]:
                span += 1
        first = f'<td rowspan="{span}">{r[0]}</td>' if span > 1 else f'<td>{r[0]}</td>'
        body.append(f'<tr{cls_}>' + first + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>')
        for j in range(1, span):
            rj = rows[i + j]
            kivj = ' kiv' if any('kiv-tag' in c for c in rj) else ''
            body.append(f'<tr class="cont{kivj}">' + ''.join(f'<td>{c}</td>' for c in rj[1:]) + '</tr>')
        i += span
    return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join(body) + '</tbody></table>')

def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

FIG = [1]  # Figure 1 is the module Users/Groups diagram in section 3
def shot(file, caption, cls=''):
    FIG[0] += 1
    return (f'<figure class="shot {cls}" id="fig-{FIG[0]}"><a href="{UI_DIR}/{file}" target="_blank" rel="noopener">'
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
<div class="module"><h3>Who gets access?</h3>{MODULE_ONE_LINE}<figure class="fig" id="fig-1" style="margin:18px 0 0"><div class="canvas" style="max-width:660px;margin:0 auto;padding:18px"><svg viewBox="0 0 720 430" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Users on the left are organised into user groups on the right; Ali appears in All Employees and Finance" font-family="IBM Plex Sans, sans-serif" style="min-width:0"><text x="96" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">USERS</text><text x="520" y="34" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66">GROUPS</text><circle cx="72" cy="68" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 91 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="68" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 91 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="126" r="7.5" fill="#191919"/><path d="M61 150 a11 11 0 0 1 22 0 z" fill="#191919"/><circle cx="120" cy="126" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 149 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="242" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 265 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="242" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 265 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="300" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 323 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="300" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 323 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="72" cy="358" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M62 381 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="120" cy="358" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M110 381 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><text x="72" y="168" text-anchor="middle" font-size="12" fill="#191919" font-weight="600">Ali</text><path d="M172 220 h64" stroke="#CFCBC2" stroke-width="8" stroke-linecap="round"/><path d="M232 204 L260 220 L232 236 Z" fill="#CFCBC2"/><rect x="296" y="52" width="128" height="340" rx="14" fill="none" stroke="#8389B5" stroke-width="1.8" stroke-dasharray="5 5"/><text x="360.0" y="414" text-anchor="middle" font-size="13" fill="#3E3E3C">All Employees</text><circle cx="338" cy="78" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 101 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="78" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 101 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="131" r="7.5" fill="#191919"/><path d="M327 155 a11 11 0 0 1 22 0 z" fill="#191919"/><circle cx="382" cy="131" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 154 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="184" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 207 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="237" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 260 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="237" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 260 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="290" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 313 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="290" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 313 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="338" cy="343" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M328 366 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="382" cy="343" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M372 366 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><rect x="462" y="52" width="168" height="118" rx="14" fill="none" stroke="#8389B5" stroke-width="1.8" stroke-dasharray="5 5"/><text x="546.0" y="192" text-anchor="middle" font-size="13" fill="#3E3E3C">Finance</text><circle cx="502" cy="96" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M492 119 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="546" cy="96" r="7.5" fill="#191919"/><path d="M535 120 a11 11 0 0 1 22 0 z" fill="#191919"/><circle cx="590" cy="96" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M580 119 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><rect x="462" y="232" width="168" height="118" rx="14" fill="none" stroke="#8389B5" stroke-width="1.8" stroke-dasharray="5 5"/><text x="546.0" y="372" text-anchor="middle" font-size="13" fill="#3E3E3C">HR</text><circle cx="514" cy="276" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M504 299 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/><circle cx="578" cy="276" r="7" fill="none" stroke="#191919" stroke-width="2"/><path d="M568 299 a10 10 0 0 1 20 0 z" fill="none" stroke="#191919" stroke-width="2" stroke-linejoin="round"/></svg></div><figcaption><b>Figure 1</b> — users are organised into user groups; Ali belongs to All Employees and Finance</figcaption></figure></div>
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
            ('Preconditions', ul(fr['pre'])), ('Main steps', ol(fr['steps'])),
            ('Postcondition', fr['post']), ('Alternate paths', ul(fr['alt']))]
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

    shots = ''.join(shot(*u) for u in UI.get(fg['id'], []))
    shots_html = f'<p class="ui-label">SCREENS</p><div class="shots">{shots}</div>' if shots else ''

    # An entity may carry its own headers as a 4th element. Default is the
    # form-style set; list/record entities use Field/Type/Filter/Rules.
    def _ent(e):
        nm, note, rws = e[0], e[1], e[2]
        hdrs = e[3] if len(e) > 3 else ['Field', 'Type', 'Required', 'Default', 'Rules']
        foot = f'<p class="dm-foot">{e[4]}</p>' if len(e) > 4 else ''
        return (f'<div class="entity"><h4>{esc(nm)}</h4><p>{note}</p><div style="overflow-x:auto">'
                + table(hdrs, rws, 'sub dm') + '</div>' + foot + '</div>')
    ents = ''.join(_ent(e) for e in DATA_MODEL.get(fg['id'], []))
    data_html = f'<p class="ui-label">DATA MODEL</p>{ents}' if ents else ''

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
open(out, 'w', encoding='utf-8').write(html)
print('ok', out, f'({len(html)//1024} KB)')
