#!/usr/bin/env python3
"""Generate the onboarding user-flow page (SVG swimlane flowcharts)."""
import html

COL_W = 208
GRID_COLS = 7   # every figure is drawn on a 7-column canvas so all of them scale identically   # column pitch
ROW_H = 96    # row pitch
NODE_W = 172
LANE_LABEL_W = 90
PAD_X = 16
PAD_TOP = 14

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


specs = {'adduser': {'assumptions': ['One email = one account in this release.',
                             'The Add user form creates the user and nothing else — no invitation is sent from it. Inviting them to the app '
                             'and issuing credentials are separate steps, taken in any order.',
                             'The list carries two status columns:'
                             '<ol class="col-list">'
                             '<li><b>Status</b> \u2014 worked out by the system, never typed in:'
                             '<ul class="state-list">'
                             '<li><b>Active</b> \u2014 has a credential, has a door, inside the validity window</li>'
                             '<li><b>Pending</b> \u2014 no credential, no door assigned, or the validity window has not started</li>'
                             '<li><b>Inactive</b> \u2014 switched off by an admin: access stops at once, credentials and groups are kept</li>'
                             '<li><b>Expired</b> \u2014 validity window has ended</li>'
                             '</ul></li>'
                             '<li><b>App access</b> \u2014 the app (Sentritec Pass) as a credential, tracked on its own:'
                             '<ul class="state-list">'
                             '<li><b>Invitation</b> \u2014 Not invited \u00b7 Invited \u00b7 In use \u00b7 Revoked</li>'
                             '<li><b>Unlock settings</b> \u2014 <b>Remote Unlock</b> (unlock by hand from the app, only inside the building\u2019s '
                             'geofence) and <b>Bluetooth Unlock</b> (nearby doors open automatically), set per user; both off '
                             'removes the credential</li>'
                             '</ul></li>'
                             '</ol>',
                             'Admins live on their own page \u2014 Settings \u2192 Admins &amp; Roles \u2014 not in this list.',
                             'Portal access is never granted here (see F6).'],
             'data': [('Status column', 'Active · Pending · Inactive · Expired \u2014 derived, not editable'),
                      ('App access column', 'Not invited · Invited · In use · Revoked'),
                      ('Unlock permissions', 'Remote Unlock \u00b7 Bluetooth Unlock \u2014 two toggles on the user profile; the app counts as a credential only while at least one is on'),
                      ('Account state', 'Active · Inactive \u2014 admin-set'),
                      ('Credential', 'active · deactivated'),
                      ('Validity window', 'start · end \u2014 optional'),
                      ],
             'flow': ['Users → Add user: first name, last name, email; optional groups and validity window (start / end).',
                      'Server creates the user with App access: Not invited. Nothing is emailed.',
                      'User appears in the list. Sending the app invitation is a separate action — from the row, the bulk bar or '
                      'the profile — which emails a download invitation: a QR code, the store links, and the address to sign in with.',
                      'Issue credentials from the user profile page: card, PIN, face, app.',
                      'Assign doors through groups → access levels; grants sync to devices; status reads Active.'],
             'roles': [('admin', 'Adds anyone in the organisation.'),
                       ('Door user',
                        'Receives the app invitation only once an admin sends it; onboards on the phone in F7.')],
             'rules': [('Status precedence',
                        'Checked in this order, first match wins:'
                        '<ol class="col-list">'
                        '<li><b>Inactive</b> — switched off by an admin</li>'
                        '<li><b>Expired</b> — validity window has ended</li>'
                        '<li><b>Active</b> — a credential + a door + inside the window</li>'
                        '<li><b>Pending</b> — no credential, no door assigned, or the validity window has not started</li>'
                        '</ol>'
                        'Status never looks at the app invitation — that lives in App access, so a card holder who ignores '
                        'the invitation reads Active, not Pending.'),
                       ('Duplicate email in the organisation', 'Refused at Create with a link to the existing user.'),
                       ('Validity window set',
                        'Outside the window the user cannot open a door, and Status never reads Active — before the start it reads '
                        'Pending, after the end it reads Expired.'),
                       ('Users who never need the app', 'Left as Not invited for good. A card or PIN alone is enough to open a door.'),
                       ('User set to Inactive', 'All grants stop immediately; credentials and groups are kept so reactivation is one click.'),
                       ('User deleted',
                        'Confirmed; grants revoked on devices first, then credentials and memberships removed. Access history is kept with '
                        'the name snapshot.'),
                       ('Credential issued before any door',
                        'Allowed; Status stays Pending until a door is assigned.')]},
 'admin': {'assumptions': ['One path, one record: promoting a user changes their portal role; it never creates a second copy of them.',
                           'Portal roles are reusable. When adding an admin you pick one of the organisation\u2019s existing roles, or create a new one '
                           'with custom permissions.',
                           'Door access (groups, credentials) is untouched by any portal-role change.'],
           'data': [('Admin role', 'name + permissions \u00b7 reusable across admins \u00b7 a user holds one, or none'),
                    ('Admin status', 'Pending · Active'),
                    ('Audit entry', 'who granted or removed the role, to whom, when')],
           'flow': ['Settings → Admins &amp; Roles → Add admin.',
                    'Pick an existing user. Admins are only ever promoted from the user list \u2014 no new user is created here.',
                    'Choose the role: an existing one, or create a new one with custom permissions.',
                    'Send invitation. Server updates the same user’s record; writes an audit entry.',
                    'Portal invitation goes out. The user activates through the F3 flow before they can sign in.',
                    'Admin listed: Pending → Active.'],
           'roles': [('Existing admin', 'Grants, changes or removes portal access \u2014 needs a role that can manage admins.'),
                     ('New admin', 'An existing user in the organisation who is given portal access.')],
           'rules': [('No role', 'No portal access. They stay a normal user \u2014 doors, credentials and the app all work as before.'),
                     ('Editing a role',
                      'Permissions belong to the role, not the user \u2014 changing a role changes it for every admin holding it.'),
                     ('Last admin',
                      'Cannot be removed, demoted or set to Inactive — including by themselves. The action is disabled with the reason shown.'),
                     ('Removing portal access', 'Confirmed; the user keeps all door access; their sessions end.'),
                     ('Already a door user', 'Still gets a portal invitation and still activates \u2014 app access is not portal access.'),
                     ]},
 'dealer': {'assumptions': ['The partner names the primary admin; Sentritec Admin is the fallback.',
                            'One client = one organisation. A client is created once, by one partner or by Sentritec.',
                            '[KIV] Licence assignment is a separate step and does not gate creating the organisation or inviting the '
                            'admin.',
                            'The account exists from the moment of invitation, so a lost email is not a support ticket. Three ways to get '
                            'a new link:<ol type="a"><li>The admin goes to the sign-in page, enters their email and chooses “Send me a '
                            'link” or “Forgot password”. For an account that has not activated yet, either one re-sends the invitation. '
                            '<i>See F1 → “Forgot password on an unactivated account, or one with no password”.</i></li><li>If they still have the email '
                            'but the link is dead, the expired-link page offers “Send me a new link”. <i>See F3 → “Link expired or already '
                            'used”.</i></li><li>The issuer presses Resend on the client row. <i>This flow → “Client: Pending”.</i></li></ol>'],
            'data': [('Client status', 'Pending · Active — the Status column on the Clients list; one record, not two'),
                     ('admin account', 'Invited → Active on activation — the underlying account field, not shown in any column'),
                     ('Associated dealer', 'the partner linked to this client — set at creation'),
                     ('Invitation', 'valid 24 h · single use · bound to the admin’s email · voided on resend or address change'),
                     ('Support grant', 'Active · Expired · Revoked — the first grant is created with a 14-day default; stored and shown as an end date')],
            'flow': ['Clients → New client: organisation name, registration number, associated dealer (pre-filled when a partner creates '
                     'it; chosen by Sentritec Admin), admin name and email.',
                     'Create & send invitation → server checks the registration number is not already registered.',
                     'Unique → server creates the organisation and a pending primary admin account; issues a 24-hour invitation bound to that '
                     'email; sends the invitation.',
                     'Client row shows Status: Pending, with Resend. The admin continues in F3.',
                     'At the same time the server creates a support-access grant for the issuer: full access, valid 14 days from creation. '
                     'See F8.'],
            'roles': [('Partner', 'Creates the client and names the customer’s primary admin from the partner portal.'),
                      ('Sentritec Admin',
                       'Does the same from the CRM (Sentritec internal admin system) for direct sales and single-landlord deals — same '
                       'fields, same invitation.'),
                      ('Primary admin (customer)', 'Named on the New client form; receives the invitation.')],
            'rules': [('This organisation already exists — created by another partner',
                       'Refused: “This registration number already belongs to a client of another partner.”'),
                      ('This organisation already exists — created by this partner',
                       'Offers to open the existing client record, or to create another organisation for the same registration number (rare — a second operation that must not share a user list).'),
                      ('Admin email typed wrongly',
                       'Before activation the partner (or Sentritec Admin) edits the address: the old invitation is voided and a new one '
                       'is sent. After activation only the customer’s admins can change it.'),
                      ('Admin leaves before activating',
                       'The partner (or Sentritec Admin) reassigns the pending admin to a new name and email; no delete needed.'),
                      ('Invitation not accepted',
                       'Nothing is sent automatically. The issuer presses Resend on the client row, which issues a fresh 24-hour '
                       'invitation and voids the old one.'),
                      ('Partner access after activation',
                       'Activation does not end it. The set-up grant created with the organisation runs its full window unless '
                       'the admin ends it sooner. Every grant after that is customer-granted, '
                       'time-boxed — the admin picks 2 weeks, 1 month or a date of their own — scoped to what the '
                       'granting admin can see, revocable, and written to the customer’s audit log.'),
                      ('Sites, buildings and doors',
                       'Not part of client creation. The admin sets them up after activation (the partner can assist under support '
                       'access).'),
                      ('Support grant during onboarding',
                       'Auto-created for the issuer (partner, or Sentritec for CRM-created orgs) so they can help with setup. It is a '
                       'grant on the organisation, not a user or an admin: it does not appear in Users or Admins, does not count towards '
                       'the last-admin guard, and cannot be issued credentials. Details in F8.')]},
 'firstadmin': {'assumptions': ["The invitation comes from F2 (partner or Sentritec Admin).",
                                "The invitation proves control of the mailbox. It never opens the dashboard by itself \u2014 it opens the "
                                "set-password screen and nothing else.",
                                "One screen for the admin after the email. No separate activation or confirmation page.",
                                "Set a password, or Skip. Either one activates the account \u2014 skipping just means they sign in by magic "
                                "link from then on.",
                                "Skipping is not permanent \u2014 a password can be added later from the profile, and SSO "
                                "becomes available once an admin has configured it. SSO is not on this screen because, at that "
                                "moment, nobody has configured it yet."],
                'data': [("Invitation link", "valid 24 h \u00b7 single use \u00b7 used up only when the admin submits the screen, never "
                                             "when the link is opened"),
                         ("Account status", "Invited \u2192 Active \u2014 the underlying account field, not a column on any list")],
                'flow': ["Invitation email arrives \u2014 names the issuer and the organisation, carries \u201cActivate now\u201d, states "
                         "the 24-hour expiry.",
                         "\u201cActivate now\u201d opens the set-password screen straight away. Nothing is used up, and the account is "
                         "not activated yet.",
                         "Set a password, or press Skip.",
                         "Submitting the screen \u2014 either way \u2014 is the moment the invitation is checked and used up.",
                         "The account becomes Active and the admin is signed in.",
                         "A confirmation goes to the admin that the account is active. On the F2 path a handover notice also goes to the "
                         "partner or Sentritec Admin who created the organisation \u2014 an admin promoted in F6 generates no such notice.",
                         "Dashboard."],
                'roles': [("The invited admin",
                           "The invitee \u2014 the primary admin named at handover (F2), or an existing user promoted to admin (F6). "
                           "Opens the invitation, completes account setup, lands on the dashboard."),
                          ("Partner or Sentritec Admin (issuer)",
                           "On the F2 path only \u2014 receives the handover notice."
                           "<div class='cell-note'><b>Note</b> \u2014 activation does not revoke their access. The set-up grant created "
                           "with the organisation keeps running until it expires or the new admin ends it (F8).</div>")],
                'rules': [("One deadline, not two",
                           "The invitation\u2019s own 24 hours is the only clock. Because the link is not used up when it is opened, "
                           "there is no second short-lived session that can expire halfway through setting up a password."),
                          ("Closing the page before submitting",
                           "The invitation is untouched, so the same link still works until its 24 hours run out. The account stays "
                           "Invited \u2014 never Active with no way to sign in."),
                          ("The link opened twice",
                           "Both tabs show the set-password screen. The first submission wins; the second gets the neutral \u201calready "
                           "used\u201d page with \u201csend me a new link\u201d."),
                          ("Link expired or already used",
                           "Neutral page with \u201cSend me a new link\u201d \u2014 only to the original address. 90-second resend "
                           "throttle; no-op once activated."),
                          ("Password chosen",
                           "Minimum 15 characters, no composition rules, checked against known-breached passwords, paste allowed."),
                          ("Skip pressed",
                           "Not a dead end. <b>No email is sent now</b> \u2014 submitting signs them in, and from then on they sign in "
                           "by magic link (F1). A password can be added later from their profile."),
                          ("Why SSO is not on this screen",
                           "SSO is a way of signing in, not a set-up step. The invitation proves one specific address; attaching a "
                           "Google or Microsoft account here could bind the account to a different one. Once activated they can sign in "
                           "with Google or Microsoft from F1 using that same address \u2014 so there is nothing to pick at activation."),
                          ("Re-clicking the link while signed in", "\u201cYou\u2019re already signed in\u201d \u2014 never an error."),
                          ("Only admin",
                           "The organisation may run with a single admin. The last admin cannot be removed or demoted (see F6); "
                           "recovering an organisation whose only admin is gone goes through Sentritec support.")]},
 'import': {'assumptions': ['CSV only, UTF-8, up to 5,000 rows per file; a template is downloadable from the wizard.',
                            'The file cannot grant portal access \u2014 no role column. Admins are made only in Settings \u2192 Admins &amp; Roles (F6), '
                            'where the last-admin guard applies.',
                            'Existing users are updated only when the admin opts in; otherwise duplicates are errors.'],
            'data': [('Import job', 'mode: insert / update · invite: all / new / none · counts created / updated / skipped'),
                     ('Row outcome', 'created · updated · skipped (with error)'),
                     ('CSV columns',
                      '<ul class="state-list">'
                      '<li><code>first_name</code> \u2014 required</li>'
                      '<li><code>last_name</code> \u2014 required</li>'
                      '<li><code>email</code> \u2014 required \u00b7 match key</li>'
                      '<li><code>external_id</code> \u2014 match key</li>'
                      '<li><code>groups</code></li>'
                      '<li><code>start_date</code></li>'
                      '<li><code>end_date</code></li>'
                      '</ul>')],
            'flow': ['Users → Import → download or reuse the template.',
                     'Upload the CSV. Server validates headers, then every row.',
                     'Configure: update existing users (off by default); invitation mode all / new / none.',
                     'Review: valid rows vs rows with errors; download the error file.',
                     'Import: creates and updates; invitations are queued; summary shows created / updated / skipped.',
                     'Done. Fix the error file and re-upload it as-is if needed.'],
            'roles': [('admin', 'Runs the import.')],
            'rules': [('Required header missing', 'Whole file rejected before row validation, naming the missing column.'),
                      ('Row with an error',
                       'That row is skipped; the rest import. The errors:'
                       '<ul class="state-list">'
                       '<li>empty name</li>'
                       '<li>invalid email</li>'
                       '<li>duplicate inside the file</li>'
                       '<li>user already exists (when update is off)</li>'
                       '<li>unknown group</li>'
                       '<li>bad date format</li>'
                       '<li>end date before start date</li>'
                       '</ul>'),
                      ('Update existing on',
                       'Match by external_id first, then email. Names, external_id and validity are updated; groups are added, never '
                       'removed.'),
                      ('Error file', 'Same rows with the failing cells blanked and an _errors column, so it re-uploads directly.'),
                      ('Invitation mode',
                       '<ul class="state-list">'
                       '<li><b>all</b> \u2014 everyone in the file, including users who already existed</li>'
                       '<li><b>new</b> \u2014 only the users created by this import</li>'
                       '<li><b>none</b> \u2014 nobody</li>'
                       '</ul>'
                       'Invitations are queued and sent after the import finishes.'),
                      ('Unknown group', 'An error on that row, not a silent drop.'),
                      ('No role column',
                       'Target: the file has no <b>role</b> column at all \u2014 admins are made only in F6. '
                       '<b>Defect in today\u2019s build:</b> the downloadable template still carries a required <b>role</b> column. '
                       'It must be removed before release.')]},
 'mobile': {'assumptions': ['The invitation email carries no link \u2014 a QR code, the store badges, and the address to sign in with. '
                            'Nothing in it can be consumed or expire.',
                            'Sign-in is by magic link. The user types the invited address into the app (Sentritec Pass) and asks for a '
                            'link; the link '
                            'arrives as a second email. So there is a link \u2014 just not in the invitation.',
                            'One phone per credential. A second phone replaces the first.',
                            'Signing in binds the phone by itself \u2014 no code to enter, no biometric to confirm. A phone is only ever '
                            'questioned when a different one is already bound, and then the app asks before switching.',
                            'Neither method asks for a biometric at the door. <b>Bluetooth Unlock</b> opens nearby doors automatically; '
                            '<b>Remote Unlock</b> is pressed by hand in the app, inside the building\u2019s geofence (F4). '
                            'The phone is the key: whoever holds it unlocked can open the doors that user can.'],
            'data': [('App access', 'Not invited \u00b7 Invited \u00b7 In use \u00b7 Revoked'),
                     ('Device binding', 'one phone per credential \u00b7 bound at \u00b7 revoked at'),
                     ('Magic link', 'sent only to a registered, invited address \u00b7 single use \u00b7 same link as F1 \u00b7 opens the app'),
                     ],
            'flow': ['Invitation email arrives: QR code, store badges, and the address to sign in with.',
                     'Install Sentritec Pass \u2014 scan the QR code, or tap a store badge.',
                     'Sign in: type that address and ask for a magic link.',
                     'The link is sent only if the address is registered and invited.',
                     'Tap the link in that second email \u2014 it opens Sentritec Pass on the same \u201cSigning you in\u2026\u201d step as F1, '
                     'and the app signs in.',
                     'The phone is bound to this user automatically \u2014 nothing to type.',
                     'The list shows App access: In use.'],
            'roles': [('Door user', 'Installs Sentritec Pass, signs in with the magic link, unlocks doors.'),
                      ('Admin', 'Sees App access change to In use; revokes a lost phone; re-invites.')],
            'rules': [('Address not registered or not invited', 'No link is sent.'),
                      ('Where the link opens',
                       'Sentritec Pass, not the browser \u2014 the same \u201cSigning you in\u2026\u201d step as F1. On a phone without the '
                       'app the link falls back to the web page, which sends them to the store.'),
                      ('Invitation opened on a desktop', 'Nothing to consume. The QR code moves them to the phone.'),
                      ('Second phone',
                       'The app shows <b>\u201cNew device detected\u201d</b> \u2014 this account is already using another phone. Confirming '
                       'binds this one and revokes the old one; declining leaves the old phone as the key.'),
                      ('Lost phone',
                       'Revoke the device, then invite the replacement. Doors reject the old phone once they sync, or when its offline '
                       'window lapses.'),
                      ('User removed or set to Inactive', 'The app credential is revoked.'),
                      ('Phone offline',
                       'Unlock keeps working for the offline validity window, then the phone must reconnect. A revoked phone kept '
                       'offline keeps opening doors until that window lapses.')]},
 'signin': {'assumptions': [                            'The account already exists — it was created by an invitation (F2, F4 or F6). There is no self-registration on '
                            'the sign-in page.',
                            'Sign-in methods this release: password, magic link, SSO (Sign in with Google / Microsoft).',
                            'SSO only proves an email that already belongs to an invited account; it never creates one.'],
            'data': [('Account status', 'Invited · Active · Inactive — the underlying account field; no column shows it, it only decides the sign-in message'),
                     ('Magic link', 'valid 15 min · single use · a new link voids the old one'),
                     ('Failed-attempt counter', 'per email · 5 fails → 5 min wait, then 10, 15 … · reset on success'),
                     ('Session', 'ends after 30 min idle · pop-up at 28 min')],
            'flow': ['Open the sign-in page and enter the email address. Continue.',
                     'Choose how to sign in: password, SSO, or “Send me a link”.',
                     'Password / SSO: authenticate on the screen → server verifies → dashboard.',
                     'Magic link: email arrives → click “Sign in” in the email → loading screen “Signing you in…” → server verifies → '
                     'dashboard (or “link expired” on the same screen).',
                     'Forgot password (from the password screen): reset link → set new password → sign in again.'],
            'roles': [('admin', 'Signs in to manage the whole organisation.')],
            'rules': [('Email screen', 'No checking here. Any email goes to the method screen.'),
                      ('Password screen',
                       '<p>Checking happens here.</p><table class="mini"><thead><tr><th>Situation</th><th>What the user '
                       'sees</th></tr></thead><tbody><tr><td>Wrong password</td><td>“Incorrect credential”</td></tr><tr><td>Email has no '
                       'account</td><td>“Incorrect credential”</td></tr><tr><td>Account invited, not yet activated</td><td>“Incorrect '
                       'credential”</td></tr><tr><td>Account has no password set (magic link, or Google / Microsoft)</td><td>“Incorrect '
                       'credential”</td></tr><tr><td>3rd failed attempt</td><td>Adds “2 attempts remaining”</td></tr><tr><td>5th failed '
                       'attempt</td><td>“Too many attempts. Try again in 5 minutes.” — then 10, 15 …</td></tr><tr class="kiv"><td>Correct '
                       'password · account inactive <span class="kiv-tag">KIV</span></td><td>“Your account is inactive. Contact '
                       'your administrator.”</td></tr><tr class="kiv"><td>Correct password · licence expired <span '
                       'class="kiv-tag">KIV</span></td><td>Dashboard, with the licence notice</td></tr><tr><td>Correct '
                       'password</td><td>Dashboard</td></tr></tbody></table><p class="note">The four failure cases use identical wording '
                       'so the screen never reveals whether an account exists.</p>'),
                      ('Forgot password on an unactivated account, or one with no password',
                       '<ul><li><b>Unactivated account</b> — the invitation is re-sent to that address instead of a reset link. “Send me a '
                       'link” on the method screen does the same.</li><li><b>Account with no password</b> — activated by magic link, or '
                       'signing in with Google / Microsoft. The reset link lets them set one.</li></ul>'),
                      ('5 failed attempts on one email',
                       '<ul><li>After 5 failures: blocked for <b>5 minutes</b>, with a live countdown.</li><li>When that wait ends and the '
                       'next attempt also fails: <b>10 minutes</b>; then 15, 20 …</li><li>Attempts made during a wait are refused and add '
                       'no time.</li><li>A successful sign-in resets the counter.</li></ul>'),
                      ('Counter scope',
                       '<ul><li>Counted per email address, shared between web and app — switching surface does not bypass it.</li><li>The '
                       'account itself is never locked.</li><li>Forgot password and the magic link keep working during a wait.</li></ul>'),
                      ('Magic link requested',
                       '<ul><li>A link is sent only if the account exists.</li><li>Resend allowed after 90 seconds, per '
                       'address.</li></ul>'),
                      ('Magic link opened',
                       '<ul><li>The “Sign in” button is in the email.</li><li>It opens a “Signing you in…” page that submits the one-time '
                       'link in the background and lands on the dashboard.</li><li>On a phone with Sentritec Pass installed the same '
                       'link opens the app instead of the browser, on the same “Signing you in…” step (F7).</li><li>The original “Check your inbox” page shows “You’re '
                       'signed in — you can close this tab”.</li></ul>'),
                      ('Magic link expired or already used',
                       'Neutral page with “Send me a new link” — to the original address only. A new link always voids the previous one.'),
                      ('Idle session',
                       '<ul><li>At 28 minutes a pop-up: “You’ll be signed out in 2:00 — Stay signed in”.</li><li>No response → signed '
                       'out.</li><li>The sign-in page then says “Signed out after 30 minutes of inactivity”, with the email '
                       'pre-filled.</li><li>Any half-finished form is kept locally in the browser and restored after they sign back in '
                       'with the same email.</li></ul>')]},
 'support': {'assumptions': ['Support access is a grant on the organisation, not an account. Staff enter with their own partner-portal or '
                             'CRM login; there is no shared password and nothing to type on the customer’s sign-in page.',
                             'The first grant is created automatically with the organisation (F2), full access, 14 days.',
                             'After expiry, access is customer-approved: the customer’s admin approves each request and chooses how long it lasts.',
                             ],
             'data': [('Support grant',
                       'Active · Expired · Revoked'
                       '<ul class="state-list">'
                       '<li>issuer</li>'
                       '<li>scope — full access</li>'
                       '<li>valid from / until</li>'
                       '<li>granted by — the system, or an admin</li>'
                       '</ul>'),
                      ('Support session', 'opened by (staff name) · issuer · started / ended · '
                       '<span class="kiv-inline">reason or ticket<span class="kiv-tag">KIV</span></span>'),
                      ('Access request', 'Pending · Granted · Declined — requested by · requested at · decided by · length granted'),
                      ('Grant history', 'one entry per event: granted / extended / expired / revoked, with who, when and how long')],
             'flow': ['On the client record, press Login as support. The button is live only while a grant is active.',
                      'Server checks the grant: issuer matches, not expired, not revoked. Opens a session tagged support, under the staff '
                      'member’s own name.',
                      'Customer portal opens in a new tab with a banner: “Support session · Acme Partner (Ali) · full access · '
                      'until 24 Sep · actions are logged”.',
                      'Every action writes an audit entry tagged Support session with the staff member’s name.',
                      'Grant expires → any live support session ends; the button greys out: “Access expired — Request access”.',
                      'Request access → the customer’s admin gets an email and an in-portal notice: “Acme Partner is asking for '
                      'support access — Approve for 2 weeks / 1 month / a date you choose · Decline”.',
                      'Approve → new grant for the chosen duration; the button is live again. Decline → nothing changes; the requester is '
                      'told.'],
             'roles': [('Partner staff',
                        'Open the customer portal from the client record in the partner portal while a grant is active; request access again '
                        'when it has expired.'),
                       ('Sentritec support',
                        'Same, from the client record in the CRM. Follows the same approval rule as partners in this release.'),
                       ('admin (customer)',
                        'Sees who has access in Settings → Support access; approves or declines access requests; can revoke at any '
                        'time.')],
             'rules': [('How the expiry is shown',
                        '<p>Always as a date, never as a length — a new grant replaces the end date rather than adding to it.</p>'
                        '<table class="mini"><thead><tr><th>State</th><th>What is shown</th></tr></thead><tbody>'
                        '<tr><td>Active</td><td>“Access until 24 Sep 2026” · “3 days left” when under a week</td></tr>'
                        '<tr><td>Granted again for 30 days</td><td>“Access until 24 Oct 2026” — same field, new date</td></tr>'
                        '<tr><td>Expired</td><td>“Access expired 24 Sep 2026” · Request access</td></tr>'
                        '<tr><td>Revoked</td><td>“Access revoked 18 Sep 2026 by Mei Ling Wong”</td></tr>'
                        '<tr><td>Never granted</td><td>“No active access” · Grant access</td></tr>'
                        '</tbody></table>'
                        '<p class="note">The duration the admin picked is recorded in the grant history, not on the status line.</p>'),
                       ('Where the customer sees it',
                        '<ul class="state-list">'
                        '<li><b>Settings → Support access</b> — one row per issuer: status, expiry, last used, Revoke</li>'
                        '<li><b>Access history</b> — granted, used, expired, revoked</li>'
                        '<li><b>Audit log</b> — every action, tagged Support session</li>'
                        '<li><b>Not</b> in Users, and not in Admins &amp; Roles</li>'
                        '</ul>'),
                       ('Revoke',
                        'admin can revoke at any time; live support sessions end within a minute. Revoking does not affect the '
                        'partner’s own portal.'),
                       ('Does it count as an admin?',
                        'No. It is ignored by the last-admin guard; an org whose grant expires '
                        'still has its own admins.'),
                       ('Expiry mid-task',
                        'The session ends at the expiry time. A pop-up warns shortly before, so unsaved work is not lost by surprise.'),
                       ('Associated dealer changes',
                        'The old partner’s grant is revoked immediately; the new partner gets a fresh 14-day grant.'),
                       ('Asking while a grant is still active', 'Not offered; the button shows the remaining time instead. The customer can Extend a live grant from Settings → Support access. '
                        '<b>Extend sets a new end date counted from the day it is approved</b> — it never adds to the time still left, '
                        'and the screen shows the resulting date before confirming.'),
                       ]}}

figures = []

# ---------------------------------------------------------------- F1 Sign-in (returning user)
f = Flow(['Web screen', 'Email', 'Server'], 6)
f.n('start', 0, 0, ['Sign-in page', 'email first'], 'start')
f.n('email', 1, 0, ['Enter email', 'Continue'])
f.n('method', 2, 0, ['How would you like', 'to sign in?'], 'decision')
f.n('auth', 3, 0, ['Authenticate', 'password · SSO'])
f.n('link', 3, 1, ['Magic link', '15 min · single use'], 'email')
f.n('click', 4, 1, ['Click “Sign in” in the email', 'loading screen “Signing you in…” while the server checks'])
f.n('verify', 4, 2, ['Verify sign-in', 'valid → signed in', 'invalid → error · 5 fails → 5 min wait, then 10, 15 …'], 'system')
f.n('console', 5, 0, ['Dashboard', '30 min idle · warning pop-up'], 'ok')
f.e('start', 'email'); f.e('email', 'method')
f.e('method', 'auth'); f.e('method', 'link', 'Send me a link')
f.e('auth', 'verify'); f.e('link', 'click'); f.e('click', 'verify', via='down')
f.e('verify', 'console', 'valid')
figures.append(dict(
    id='signin', who='Returning user · any role',
    title='Sign-in',
    claim='Email first, then the method. Nothing is checked until they try to sign in, and every failure says the same thing \u2014 so the page never reveals who has an account.',
    svg=f.render('Sign-in flow: email, choose method, authenticate or open magic link, verify, dashboard'),
    spec=specs['signin'],
))

# ---------------------------------------------------------------- F2 Partner creates the org and its primary admin
f = Flow(['Issuer', 'Server', 'Email'], 5)
f.n('cl', 0, 0, ['Clients', 'Partner portal · Sentritec Admin portal'], 'start')
f.n('new', 1, 0, ['New client', 'org name · reg. no. · associated dealer · primary admin name · email'])
f.n('send', 2, 0, ['Create & send invitation'])
f.n('dup', 2, 1, ['Duplicate check', 'reg. no.'], 'system')
f.n('rej', 3, 0, ['Organisation already exists', 'refused · reason shown'], 'stop')
f.n('sys', 3, 1, ['Org + primary admin created', 'pending · 24 h · bound to email'], 'system')
f.n('mail', 3, 2, ['Invitation to the admin', 'names issuer & org · expiry stated'], 'email')
f.n('pend', 4, 0, ['Client: Pending', 'Resend'])
f.n('grant', 4, 1, ['Support grant created', 'issuer · full access · until <date>'], 'system')
f.n('next', 4, 2, ['Continues in F3'], 'ok')
f.e('cl', 'new'); f.e('new', 'send')
f.e('send', 'dup', via='down'); f.e('dup', 'rej', 'duplicate', kind='stop'); f.e('dup', 'sys', 'unique')
f.e('sys', 'mail', via='down'); f.e('mail', 'next'); f.e('sys', 'pend'); f.e('sys', 'grant')
figures.append(dict(
    id='dealer', who='Partner · Sentritec Admin → customer',
    title='Creating a customer organisation and its primary admin',
    claim='The partner creates the organisation and names its primary admin; Sentritec Admin does the same for direct sales. The account exists from that moment, so a lost email is fixed with a new link, not a support ticket.',
    svg=f.render('Partner or Sentritec Admin creates client with org name, registration number, associated dealer and admin; server checks duplicates, creates org, pending admin and a 14-day support grant; invitation email sent; client Status reads Pending; the row offers Resend'),
    spec=specs['dealer'],
))

# ---------------------------------------------------------------- F3 Primary-admin activation
f = Flow(['Web screen', 'Server', 'Email'], 3)
f.n('inv', 0, 2, ['Invitation email', '\u201cActivate now\u201d \u00b7 24 h \u00b7 single use \u00b7 bound to address'], 'email')
f.n('choose', 1, 0, ['Set a password', 'or Skip \u00b7 magic link from then on'])
f.n('save', 1, 1, ['Check the invitation', 'used up on submit \u00b7 choice saved \u00b7 account now Active \u00b7 signed in'], 'system')
f.n('notice', 1, 2, ['Activation notices', 'to the admin \u2014 account is active \u00b7 handover notice on the F2 path only'], 'email')
f.n('rejected', 2, 1, ['Invitation rejected', 'expired or already used \u2192 neutral page, \u201csend me a new link\u201d'], 'alt')
f.n('resend', 2, 2, ['New invitation sent', 'original address only \u00b7 90-second throttle'], 'email')
f.n('console', 2, 0, ['Dashboard'], 'ok')
f.e('inv', 'choose'); f.e('choose', 'save', via='down')
f.e('save', 'rejected', kind='alt'); f.e('save', 'console', 'valid'); f.e('save', 'notice', via='down')
f.e('rejected', 'resend', via='down')
figures.append(dict(
    id='firstadmin', who='Any invited admin \u00b7 email to dashboard',
    title='Admin activation',
    claim='The email, then one screen: set a password, or Skip and sign in by magic link. Either way the account turns Active. The link is used up on submit, never when it is opened.',
    svg=f.render('Admin activation: invitation email opens the set-password screen, submitting or skipping uses up the invitation and activates the account, notices to the admin and the issuer, dashboard; rejected link offers a new invitation'),
    spec=specs['firstadmin'],
))

# ---------------------------------------------------------------- F4 Admin adds one user
f = Flow(['Admin', 'Server', 'Email'], 7)
f.n('users', 0, 0, ['Users'], 'start')
f.n('add', 1, 0, ['Add user', 'name · email · groups · validity'])
f.n('created', 1, 1, ['User + membership', 'state: Not invited'], 'system')
f.n('token', 3, 1, ['App access: Invited', 'recorded on the user'], 'system')
f.n('mail', 3, 2, ['App invitation', '“You’re invited to join Sentritec Pass”'], 'email')
f.n('listed', 2, 0, ['Listed', 'App access: Not invited'])
f.n('send', 3, 0, ['Send app invitation', 'a separate action · from the row, the bulk bar or the profile'])
f.n('cred', 4, 0, ['Issue credentials', 'card · PIN · face · app'])
f.n('doors', 5, 0, ['Assign doors', 'groups → access levels'])
f.n('sync', 5, 1, ['Grants synced to devices', 'status: Active'], 'system')
f.n('f7', 4, 2, ['Continues in F7'], 'ok')
f.n('done', 6, 0, ['User can use doors'], 'ok')
f.e('users', 'add'); f.e('add', 'created', via='down'); f.e('created', 'listed')
f.e('listed', 'send'); f.e('send', 'token', via='down'); f.e('token', 'mail', via='down'); f.e('mail', 'f7')
f.e('send', 'cred'); f.e('cred', 'doors'); f.e('doors', 'sync', via='down'); f.e('sync', 'done')
figures.append(dict(
    id='adduser', who='Org admin → door user',
    title='Adding one user',
    claim='Add user only creates the person \u2014 it sends nothing. The app invitation is a second action, credentials a third, and the list shows which of them have happened.',
    svg=f.render('Add user: create user as Not invited, listed, send the app invitation as a separate action, issue credentials, assign doors, grants synced, user can use doors'),
    spec=specs['adduser'],
))

# ---------------------------------------------------------------- F5 Bulk import
f = Flow(['Admin', 'Server'], 7)
f.n('imp', 0, 0, ['Users → Import', 'download template'], 'start')
f.n('up', 1, 0, ['Upload CSV', 'first name · last name · email · …'])
f.n('val', 1, 1, ['Validate', 'headers · rows · duplicates · groups'], 'system')
f.n('cfg', 2, 0, ['Configure', 'update existing? · invite: all / new / none'])
f.n('rev', 3, 0, ['Review', 'valid vs errors · download error file'])
f.n('run', 4, 0, ['Import', 'created N · updated M · skipped E'])
f.n('queue', 4, 1, ['Invitations queued', 'per invite mode'], 'system')
f.n('done', 5, 0, ['Done', 'summary · error CSV'], 'ok')
f.n('listed', 5, 1, ['Users listed', 'Invited / Not invited'], 'system')
f.n('fix', 6, 0, ['Fix and re-upload', 'download the error CSV \u00b7 fix the rows'], 'alt')
f.e('imp', 'up'); f.e('up', 'val', via='down'); f.e('val', 'cfg', 'no blocking errors')
f.e('cfg', 'rev'); f.e('rev', 'run', 'Create'); f.e('run', 'queue', via='down'); f.e('run', 'done'); f.e('queue', 'listed')
f.e('done', 'fix', kind='alt')
figures.append(dict(
    id='import', who='Org admin → many door users',
    title='Bulk import',
    claim='A four-step wizard. Bad rows are skipped, not the whole file, and the error file re-uploads as-is once fixed.',
    svg=f.render('Bulk import: upload CSV, validate, configure, review, import, done; invitations queued; then fix the error file and re-upload it'),
    spec=specs['import'],
))

# ---------------------------------------------------------------- F6 Making someone an admin
f = Flow(['Admin', 'Server', 'The user'], 6)
f.n('user', 0, 2, ['Existing user', 'already in Users · door access only'], 'start')
f.n('set', 0, 0, ['Admins & Roles', 'in Settings'], 'start')
f.n('add', 1, 0, ['Add admin', 'pick them from the user list'])
f.n('role', 2, 0, ['Choose the role', 'an existing role, or a new one with custom permissions'])
f.n('send', 3, 0, ['Send invitation'])
f.n('rec', 3, 1, ['Same user, same record', 'role assigned'], 'system')
f.n('mail', 3, 2, ['Portal invitation', 'the F3 flow'], 'email')
f.n('guard', 4, 1, ['Guards', 'last admin cannot be removed · audit entry'], 'system')
f.n('act', 4, 2, ['Activates', 'sets up how they sign in'])
f.n('listed', 5, 0, ['Admin listed', 'Pending → Active'], 'ok')
f.e('user', 'add'); f.e('set', 'add'); f.e('add', 'role'); f.e('role', 'send')
f.e('send', 'rec', via='down'); f.e('rec', 'mail', via='down'); f.e('rec', 'guard'); f.e('mail', 'act'); f.e('guard', 'listed')
figures.append(dict(
    id='admin', who='Normal user → portal admin',
    title='Making someone an admin',
    claim='Admins are promoted, never created here: pick someone already in Users, then pick their role. They activate through F3 before they can sign in.',
    svg=f.render('Make admin: pick an existing user, choose the role, send invitation; record updated; portal invitation; the user activates; guards; admin listed'),
    spec=specs['admin'],
))

# ---------------------------------------------------------------- F7 Door user on mobile
f = Flow(['User phone', 'Server', 'Email'], 6)
f.n('inv', 0, 2, ['Invitation', 'QR code \u00b7 store badges \u00b7 the address to sign in with'], 'email')
f.n('install', 1, 0, ['Install Sentritec Pass', 'scan the QR, or tap a store badge'])
f.n('signin', 2, 0, ['Sign in', 'type the address \u00b7 ask for a magic link'])
f.n('check', 2, 1, ['Registered & invited?', 'nothing is sent otherwise'], 'system')
f.n('mail', 2, 2, ['Magic link', 'a second email'], 'email')
f.n('tap', 3, 0, ['Tap the link', 'opens the app \u00b7 \u201cSigning you in\u2026\u201d'])
f.n('key', 4, 1, ['This phone is bound', 'automatic \u00b7 nothing to type \u00b7 one phone per credential'], 'system')
f.n('newdev', 4, 0, ['New device detected', 'only if another phone is already bound \u00b7 confirm to switch'], 'alt')
f.n('inuse', 5, 1, ['App access: In use'], 'ok')
f.e('inv', 'install'); f.e('install', 'signin'); f.e('signin', 'check', via='down')
f.e('check', 'mail', via='down'); f.e('mail', 'tap'); f.e('tap', 'newdev')
f.e('tap', 'key'); f.e('newdev', 'key', via='down', kind='alt'); f.e('key', 'inuse')
figures.append(dict(
    id='mobile', who='Door user \u00b7 Sentritec Pass',
    title='Door user activation on the phone',
    claim='The invitation carries a QR code, not a link. The user installs the app and asks for a magic link \u2014 signing in binds the phone by itself, and from then on it is the key. One phone per credential.',
    svg=f.render('Door user on mobile: invitation with QR and store badges, install Sentritec Pass, ask for a magic link, link sent only to a registered invited address, tap the link, the phone binds automatically, a New device detected pop-up if another phone was already bound, App access In use'),
    spec=specs['mobile'],
))

# ---------------------------------------------------------------- F8 Support session (delegated access)
f = Flow(['Issuer', 'Server', 'Customer'], 7)
f.n('rec', 0, 0, ['Client record', 'Login as support'], 'start')
f.n('chk', 1, 1, ['Check grant', 'issuer · active · not revoked'], 'system')
f.n('exp', 2, 0, ['Access expired', 'button greyed'], 'alt')
f.n('sess', 2, 2, ['Support session', 'banner: who · until · logged'])
f.n('log', 3, 1, ['Every action logged', 'audit: Support session · name'], 'system')
f.n('req', 3, 0, ['Request access'])
f.n('appr', 4, 2, ['Admin: grant?', '2 weeks · 1 month · custom date · decline'], 'decision')
f.n('newg', 5, 1, ['New grant', 'chosen length'], 'system')
f.n('dec', 5, 2, ['Declined', 'no change · requester told'], 'stop')
f.n('live', 6, 0, ['Button live again'], 'ok')
f.e('rec', 'chk'); f.e('chk', 'sess', 'valid'); f.e('chk', 'exp', 'expired', kind='alt')
f.e('sess', 'log')
f.e('exp', 'req'); f.e('req', 'appr'); f.e('appr', 'newg', 'grant'); f.e('appr', 'dec', kind='stop'); f.e('newg', 'live')
figures.append(dict(
    id='support', who='Partner · Sentritec support → customer portal',
    title='Support access to a customer’s portal',
    claim='Support staff never use the customer\u2019s login page. They open the portal from the client record while a grant is active. When it expires, the customer\u2019s admin decides whether to grant it again.',
    svg=f.render('Support session: open customer portal from client record; server checks grant; session with banner and logging; grant expires; request access; admin grants or declines'),
    spec=specs['support'],
))

# ---------------------------------------------------------------- page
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

GLOSSARY_WIDGET = '''<div class="gloss-fab">
  <button type="button" class="gloss-btn" id="glossBtn" aria-expanded="false" aria-controls="glossPanel">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H19v3H6.5A2.5 2.5 0 0 1 4 20.5z"/><path d="M8 7.5h7M8 11h5"/></svg>
    <span>Glossary</span>
  </button>
  <div class="gloss-panel" id="glossPanel" hidden>
    <b>Words used the same way throughout</b>
    <dl>
      <dt>User</dt><dd>anyone in a customer’s Users list — the people who open doors.</dd>
      <dt>Admin</dt><dd>a user who also has portal access, through a role.</dd>
      <dt>Primary admin</dt><dd>the first admin, named by the partner when the organisation is created.</dd>
      <dt>Organisation</dt><dd>the customer’s tenant — its users, doors, settings and licence.</dd>
      <dt>Client</dt><dd>the same organisation seen from the partner portal or the CRM.</dd>
      <dt>Partner</dt><dd>the reseller or distributor who sells and sets up the organisation.</dd>
      <dt>The app</dt><dd>Sentritec Pass, the phone app a user unlocks doors with.</dd>
    </dl>
  </div>
</div>
<script>
(function(){
  var b=document.getElementById('glossBtn'),p=document.getElementById('glossPanel');
  if(!b||!p)return;
  function set(open){b.setAttribute('aria-expanded',open?'true':'false');p.hidden=!open;}
  b.addEventListener('click',function(e){e.stopPropagation();set(p.hidden);});
  document.addEventListener('click',function(e){
    if(!p.hidden&&!p.contains(e.target)&&!b.contains(e.target))set(false);
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!p.hidden){set(false);b.focus();}});
})();
</script>'''

parts = []
parts.append('<title>Sentritec Onboarding Flows</title>')
parts.append('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
parts.append('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">')
parts.append(f'<style>{CSS}</style>')
parts.append(GLOSSARY_WIDGET)
parts.append('<div class="wrap">')
parts.append('''
<header class="masthead">
  <div class="eyebrow">
    <span><i class="dot"></i>User flows · target behaviour</span>
    <span>Sentritec One · Sentritec Pass · Partner portal</span>
    <span>9 Sep 2026</span>
  </div>
  <h1>Onboarding user flows</h1>
  <p class="lede">
    Eight flows covering how an organisation, its primary admin, its other admins, its door users and its support access come
    on board. Each figure is the <b>intended production behaviour</b> — what the screens, the server and
    the emails do — with the rules that govern it listed under the drawing. These are the reference for
    build and test; the prototype’s current state is recorded separately in the Onboarding Audit.
  </p>
  <div class="legend">
    <span><i class="sw step"></i>Screen / action</span>
    <span><i class="sw decision"></i>Choice</span>
    <span><i class="sw system"></i>Server step</span>
    <span><i class="sw email"></i>Email</span>
    <span><i class="sw ok"></i>Completes</span>
    <span><i class="sw alt"></i>Alternate / error branch</span>
    <span><i class="sw stop"></i>Refused</span>
    <span><i class="sw" style="background:#FFF3B0;border-color:#FFE27A"></i>KIV — to be confirmed</span>
  </div>
  <nav class="toc" aria-label="Figures">
''')
for i, fg in enumerate(figures):
    fg['num'] = f'F{i+1}'
    parts.append(f'<a href="#{fg["id"]}"><span class="k">{fg["num"]}</span>{esc(fg["title"])}</a>')
parts.append('</nav></header>')

for i, fg in enumerate(figures):
    fg['num'] = f'F{i+1}'
    parts.append(f'<figure id="{fg["id"]}" style="animation-delay:{0.05*i:.2f}s">')
    parts.append(f'<div class="fig-head"><span class="fig-num">{fg["num"]}</span><h2>{esc(fg["title"])}</h2><span class="who">{esc(fg["who"])}</span></div>')
    parts.append(f'<p class="claim">{esc(fg["claim"])}</p>')
    parts.append(f'<div class="canvas">{fg["svg"]}</div>')
    sp = fg['spec']
    KIV = ('Account status', 'Client status')
    KIV_FIG = {('dealer', 'This organisation already exists — created by this partner'),
               ('support', 'Associated dealer changes')}
    def sub(headers, rows):
        def row(r):
            kiv = r[0] in KIV or (fg['id'], r[0]) in KIV_FIG
            cls = ' class="kiv"' if kiv else ''
            first = f'{r[0]} <span class="kiv-tag">KIV</span>' if kiv else r[0]
            return f'<tr{cls}><td>{first}</td>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>'
        return ('<table class="sub"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
                ''.join(row(r) for r in rows) + '</tbody></table>')
    cap = ['<figcaption><table class="spec">',
           '<thead><tr><th>Section</th><th>Details</th></tr></thead><tbody>']
    cap.append('<tr><th>User roles</th><td>' + sub(['Role', 'In this flow'], sp['roles']) + '</td></tr>')
    def li(t):
        if t.startswith('[KIV] '):
            return f'<li class="kiv-li">{t[6:]} <span class="kiv-tag">KIV</span></li>'
        return f'<li>{t}</li>'
    cap.append('<tr><th>Assumptions &amp; constraints</th><td><ul>' + ''.join(li(a) for a in sp['assumptions']) + '</ul></td></tr>')
    cap.append('<tr><th>Key flows</th><td><ol>' + ''.join(f'<li>{a}</li>' for a in sp['flow']) + '</ol></td></tr>')
    cap.append('<tr><th>States &amp; records</th><td>' + sub(['Record', 'States &amp; limits'], sp['data']) + '</td></tr>')
    cap.append('<tr><th>Business rules &amp; edge cases</th><td>' + sub(['Case', 'Behaviour'], sp['rules']) + '</td></tr>')
    cap.append('</tbody></table></figcaption>')
    parts.append(''.join(cap))
    parts.append('</figure>')

parts.append('''
<section class="assume">
  <h2>Decisions these flows assume</h2>
  <ul>
    <li>The <b>partner names the primary admin</b> at handover from the partner portal; Sentritec Admin does the same from the CRM (the Sentritec internal admin system).</li>
    <li><b>Support access is a grant, not an account.</b> Auto-created for 14 days at org creation; further access is granted by the customer’s admin.</li>
    <li>Account state and credential state are <b>tracked separately</b>; the door checks both.</li>
    <li><b>SSO</b> means Sign in with Google / Microsoft, bound to invited accounts. Customer-configured enterprise SSO (SAML / OIDC against the customer’s own tenant) is not drawn here.</li>
    <li>Sign-in methods: password (≥ 15 characters), magic link, SSO.</li>
  </ul>
</section>
<footer>
  Target flows for Sentritec onboarding, 9 September 2026. Invitation and link lifetimes, and password rules, follow
  NIST SP 800-63B-4 / 63A-4 and OWASP ASVS 5.0 as summarised in the login &amp; activation research.
  Where a flow relies on an open decision it is listed above, so the drawing can be corrected in one place.
</footer>
</div>''')

open('/home/claude/onboarding-flows.html', 'w').write('\n'.join(parts))
print('ok', sum(len(p) for p in parts))
