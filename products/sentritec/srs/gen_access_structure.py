# -*- coding: utf-8 -*-
"""Access Control Structure — a concept primer, not an SRS.

Explains the overall structure of the system in the Module Specification
style: question headings, plain-language prose, one Ali example per
section, and hand-drawn concept figures.

    python gen_access_structure.py access-control-structure.html
"""
import sys, os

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

# ---------------------------------------------------------------- content
DOC_TITLE = 'ST011026-4 - SentriTec One - (Access Control Structure) Primer'
from _last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = 'Prepared (by Siti Aisyah) 01/10/2026; Last Updated ' + LAST_UPDATED


# Every SRS shares one glossary — see docs/srs/_glossary.py.
GLOSSARY = glossary()


INK, SOFT, MUTED, INDIGO, GREY = '#191919', '#3E3E3C', '#6E6B66', '#8389B5', '#CFCBC2'
MONO = 'font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="1.5" fill="#6E6B66"'
HEAD = 'font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66"'


def person(cx, cy, filled=False):
    if filled:
        return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="{INK}"/>'
                f'<path d="M{cx-17} {cy+37} a17 17 0 0 1 34 0 z" fill="{INK}"/>')
    return (f'<circle cx="{cx}" cy="{cy}" r="7" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx-10} {cy+23} a10 10 0 0 1 20 0 z" fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')


def tile(x, y, w, h, label, sub=None, stroke=INDIGO):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="{stroke}" stroke-width="1.8"/>'
    cy = y + h / 2 + (0 if sub else 4)
    out += f'<text x="{x + w / 2}" y="{cy - (6 if sub else 0)}" text-anchor="middle" font-size="12.5" fill="{SOFT}">{label}</text>'
    if sub:
        out += f'<text x="{x + w / 2}" y="{cy + 11}" text-anchor="middle" font-size="10.5" fill="{MUTED}">{sub}</text>'
    return out


def arrow(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{GREY}" stroke-width="2" fill="none"/>'


def thick_arrow(x, y, length=34):
    return (f'<path d="M{x} {y} h{length}" stroke="{GREY}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x + length - 4} {y - 16} L{x + length + 24} {y} L{x + length - 4} {y + 16} Z" fill="{GREY}"/>')


def door(x, y, w=64, h=115):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{x + 14}" cy="{y + h / 2}" r="3.5" fill="{INK}"/>')


# ---- Figure 1: the chain -------------------------------------------------
f1 = ['<svg viewBox="0 0 760 460" xmlns="http://www.w3.org/2000/svg" role="img" '
      'aria-label="Ali is a member of two groups; each group is assigned an access level; each access level includes doors; credentials open them and door schedules set the door state" '
      'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
f1.append(f'<text x="80" y="34" text-anchor="middle" {HEAD}>USERS</text>')
f1.append(f'<text x="255" y="34" text-anchor="middle" {HEAD}>USER GROUPS</text>')
f1.append(f'<text x="467" y="34" text-anchor="middle" {HEAD}>ACCESS LEVELS</text>')
f1.append(f'<text x="660" y="34" text-anchor="middle" {HEAD}>DOORS</text>')
f1.append(person(36, 170))
f1.append(person(88, 170, True))
f1.append(f'<text x="88" y="236" text-anchor="middle" font-size="13" fill="{INK}" font-weight="600">Ali</text>')
# Ali joins both groups
f1.append(arrow(126, 180, 185, 122))
f1.append(arrow(126, 192, 185, 250))
f1.append(f'<text x="136" y="145" text-anchor="middle" {MONO}>MEMBER OF</text>')
# groups
f1.append(tile(185, 95, 140, 52, 'Finance', 'a set of users'))
f1.append(tile(185, 224, 140, 52, 'All Employees', 'a set of users'))
# holds
f1.append(arrow(325, 121, 395, 121))
f1.append(arrow(325, 250, 395, 250))
f1.append(f'<text x="360" y="98" text-anchor="middle" {MONO}>IS</text>')
f1.append(f'<text x="360" y="112" text-anchor="middle" {MONO}>ASSIGNED</text>')
# access levels
f1.append(f'<rect x="395" y="88" width="145" height="66" rx="10" fill="none" stroke="{INDIGO}" stroke-width="1.8"/>')
f1.append(f'<text x="467" y="112" text-anchor="middle" font-size="12.5" fill="{SOFT}">Finance &amp; Legal</text>')
f1.append(f'<text x="467" y="127" text-anchor="middle" font-size="12.5" fill="{SOFT}">Floor</text>')
f1.append(f'<text x="467" y="144" text-anchor="middle" font-size="10.5" fill="{MUTED}">doors + schedule</text>')
f1.append(tile(395, 222, 145, 56, 'Main Entrance', 'doors + schedule'))
# covers
f1.append(arrow(540, 105, 618, 82))
f1.append(arrow(540, 135, 618, 166))
f1.append(arrow(540, 250, 618, 250))
f1.append(f'<text x="580" y="78" text-anchor="middle" {MONO}>INCLUDES</text>')
# doors — Main Lobby sits level with its whole chain
f1.append(door(625, 52, 52, 60))
f1.append(f'<text x="651" y="126" text-anchor="middle" font-size="10.5" fill="{MUTED}">Finance Office</text>')
f1.append(door(625, 136, 52, 60))
f1.append(f'<text x="651" y="210" text-anchor="middle" font-size="10.5" fill="{MUTED}">Legal Archive</text>')
f1.append(door(625, 220, 52, 60))
f1.append(f'<text x="651" y="294" text-anchor="middle" font-size="10.5" fill="{MUTED}">Main Lobby</text>')
# hanging node: credentials, under the users column
f1.append(arrow(88, 244, 88, 372))
f1.append(f'<text x="122" y="312" text-anchor="middle" {MONO}>HOLDS</text>')
f1.append(tile(20, 372, 190, 56, 'Credentials', 'PIN &middot; keycard &middot; face &middot; app'))
# hanging node: schedules, under the doors column
f1.append(arrow(651, 302, 651, 372))
f1.append(tile(545, 372, 200, 56, 'Door schedules', 'and exceptions \u2014 set the door state'))
f1 = ''.join(f1) + '</svg>'

# ---- Figure 2: credentials ----------------------------------------------
f2 = ['<svg viewBox="0 0 720 300" xmlns="http://www.w3.org/2000/svg" role="img" '
      'aria-label="A user holds credentials and presents one at the door" '
      'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
f2.append(f'<text x="100" y="34" text-anchor="middle" {HEAD}>USER</text>')
f2.append(f'<text x="360" y="34" text-anchor="middle" {HEAD}>CREDENTIALS</text>')
f2.append(f'<text x="630" y="34" text-anchor="middle" {HEAD}>DOOR</text>')
f2.append(person(100, 130, True))
f2.append(f'<text x="100" y="196" text-anchor="middle" font-size="13" fill="{INK}" font-weight="600">Ali</text>')
creds = [('PIN', 58), ('Keycard', 116), ('Face', 174), ('Sentritec Pass app', 232)]
for label, y in creds:
    f2.append(arrow(140, 150, 280, y + 22))
    f2.append(f'<rect x="280" y="{y}" width="160" height="44" rx="10" fill="none" stroke="{INDIGO}" stroke-width="1.8"/>')
    f2.append(f'<text x="360" y="{y + 27}" text-anchor="middle" font-size="12.5" fill="{SOFT}">{label}</text>')
    f2.append(arrow(440, y + 22, 505, 150))
f2.append(f'<text x="205" y="122" text-anchor="middle" {MONO}>HOLDS</text>')
f2.append(thick_arrow(512, 150))
f2.append(f'<text x="528" y="122" text-anchor="middle" {MONO}>PRESENTS</text>')
f2.append(door(598, 95))
f2 = ''.join(f2) + '</svg>'

# ---- Where / When / Who: one access level as a bundle --------------------
fwww = ['<svg viewBox="0 0 760 310" xmlns="http://www.w3.org/2000/svg" role="img" '
        'aria-label="One access level bundles the doors it includes, the times it grants, and the groups it is assigned to" '
        'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
fwww.append(f'<text x="380" y="30" text-anchor="middle" font-size="13.5" fill="#454B6B" font-weight="600">\u201cFinance &amp; Legal Floor\u201d access level</text>')
fwww.append(f'<text x="150" y="66" text-anchor="middle" {HEAD}>WHERE</text>')
fwww.append(f'<text x="415" y="66" text-anchor="middle" {HEAD}>WHEN</text>')
fwww.append(f'<text x="640" y="66" text-anchor="middle" {HEAD}>WHO</text>')
dash = 'fill="none" stroke="#8389B5" stroke-width="1.6" stroke-dasharray="5 5"'
fwww.append(f'<rect x="45" y="80" width="210" height="200" rx="14" {dash}/>')
fwww.append(door(80, 105, 50, 68))
fwww.append(f'<text x="105" y="190" text-anchor="middle" font-size="10.5" fill="{MUTED}">Finance Office</text>')
fwww.append(door(172, 105, 50, 68))
fwww.append(f'<text x="197" y="190" text-anchor="middle" font-size="10.5" fill="{MUTED}">Legal Archive</text>')
fwww.append(f'<text x="150" y="252" text-anchor="middle" font-size="11.5" fill="{SOFT}">the doors it includes</text>')
fwww.append(f'<rect x="290" y="80" width="250" height="200" rx="14" {dash}/>')
days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
for k, d in enumerate(days):
    y = 97 + k * 23
    fwww.append(f'<text x="330" y="{y + 11}" text-anchor="end" font-size="10.5" fill="{MUTED}">{d}</text>')
    fwww.append(f'<rect x="340" y="{y}" width="180" height="14" rx="7" fill="#F3F4F6"/>')
    if 1 <= k <= 5:
        fwww.append(f'<rect x="368" y="{y + 2}" width="112" height="10" rx="5" fill="#A7E3C9"/>')
fwww.append(f'<text x="415" y="276" text-anchor="middle" font-size="11.5" fill="{SOFT}">the times it grants</text>')
fwww.append(f'<rect x="575" y="80" width="140" height="200" rx="14" {dash}/>')
fwww.append(person(615, 130))
fwww.append(person(660, 130, True))
fwww.append(person(637, 190))
fwww.append(f'<text x="645" y="252" text-anchor="middle" font-size="11.5" fill="{SOFT}">the groups it is assigned to</text>')
fwww = ''.join(fwww) + '</svg>'

# ---- Figure 3: the three checks ------------------------------------------
f3 = ['<svg viewBox="0 0 760 240" xmlns="http://www.w3.org/2000/svg" role="img" '
      'aria-label="A door opens only when the credential, the validity period and the schedules all allow it" '
      'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
f3.append(f'<text x="80" y="34" text-anchor="middle" {HEAD}>USER</text>')
f3.append(f'<text x="390" y="34" text-anchor="middle" {HEAD}>CHECKS</text>')
f3.append(f'<text x="680" y="34" text-anchor="middle" {HEAD}>DOOR</text>')
f3.append(person(80, 110, True))
f3.append(f'<text x="80" y="176" text-anchor="middle" font-size="13" fill="{INK}" font-weight="600">Ali</text>')
checks = [('Credential the door requires', 58), ('Validity period covers today', 120), ('Schedules allow this time', 182)]
for label, y in checks:
    f3.append(arrow(120, 130, 240, y + 19))
    f3.append(f'<rect x="240" y="{y}" width="300" height="38" rx="10" fill="none" stroke="{INDIGO}" stroke-width="1.8"/>')
    f3.append(f'<text x="390" y="{y + 24}" text-anchor="middle" font-size="12" fill="{SOFT}">{label}</text>')
    f3.append(arrow(540, y + 19, 610, 120))
f3.append(thick_arrow(612, 120, 20))
f3.append(door(662, 70, 56, 100))
f3 = ''.join(f3) + '</svg>'

# ---- Two doors, two devices: which credential opens which ---------------
fcred = ['<svg viewBox="0 0 760 300" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-label="Ali holds a keycard and a PIN; the keycard opens the Finance Office (Access Core) and the PIN opens the Legal Archive (Face Core)" '
         'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
fcred.append(f'<text x="160" y="34" text-anchor="middle" {HEAD}>ALI HOLDS</text>')
fcred.append(f'<text x="580" y="34" text-anchor="middle" {HEAD}>DOORS</text>')
fcred.append(person(60, 140, True))
fcred.append(f'<text x="60" y="206" text-anchor="middle" font-size="13" fill="{INK}" font-weight="600">Ali</text>')
fcred.append(arrow(96, 155, 140, 112))
fcred.append(arrow(96, 165, 140, 212))
fcred.append(tile(140, 90, 120, 44, 'Keycard'))
fcred.append(tile(140, 190, 120, 44, 'PIN'))
fcred.append(arrow(260, 112, 500, 100))
fcred.append(arrow(260, 212, 500, 222))
def _check(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="#D1FAE5" stroke="#10B981" stroke-width="1.6"/>'
            f'<path d="M{cx-5} {cy} l4 4 l7 -8" stroke="#10B981" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
fcred.append(_check(380, 106))
fcred.append(_check(380, 217))
fcred.append(door(505, 70, 52, 60))
fcred.append(f'<text x="585" y="92" text-anchor="start" font-size="12.5" fill="{SOFT}" font-weight="600">Finance Office</text>')
fcred.append(f'<text x="585" y="109" text-anchor="start" font-size="10.5" fill="{MUTED}">Access Core — needs a keycard</text>')
fcred.append(door(505, 192, 52, 60))
fcred.append(f'<text x="585" y="214" text-anchor="start" font-size="12.5" fill="{SOFT}" font-weight="600">Legal Archive</text>')
fcred.append(f'<text x="585" y="229" text-anchor="start" font-size="10.5" fill="{MUTED}">Face Core — accepts keycard,</text>')
fcred.append(f'<text x="585" y="243" text-anchor="start" font-size="10.5" fill="{MUTED}">PIN, face or app</text>')
fcred = ''.join(fcred) + '</svg>'

# ---- The credential gap: granted door, missing credential ---------------
fgap = ['<svg viewBox="0 0 760 300" xmlns="http://www.w3.org/2000/svg" role="img" '
        'aria-label="Ali holds only a PIN; the Legal Archive opens, but the Finance Office is a credential gap" '
        'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
fgap.append(f'<text x="160" y="34" text-anchor="middle" {HEAD}>ALI HOLDS</text>')
fgap.append(f'<text x="580" y="34" text-anchor="middle" {HEAD}>DOORS</text>')
fgap.append(person(60, 140, True))
fgap.append(f'<text x="60" y="206" text-anchor="middle" font-size="13" fill="{INK}" font-weight="600">Ali</text>')
fgap.append(arrow(96, 155, 140, 112))
fgap.append(tile(140, 90, 120, 44, 'PIN'))
fgap.append(f'<rect x="140" y="190" width="120" height="44" rx="10" fill="none" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="5 5"/>')
fgap.append(f'<text x="200" y="209" text-anchor="middle" font-size="12" fill="{MUTED}">Keycard</text>')
fgap.append(f'<text x="200" y="224" text-anchor="middle" font-size="10" fill="{MUTED}">not enrolled</text>')
fgap.append(f'<path d="M260 100 L500 95" stroke="{GREY}" stroke-width="2" fill="none" stroke-dasharray="5 5"/>')
fgap.append('<circle cx="380" cy="98" r="11" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.6"/>')
fgap.append('<path d="M375 93 l10 10 M385 93 l-10 10" stroke="#DC2626" stroke-width="2.2" stroke-linecap="round"/>')
fgap.append('<text x="380" y="76" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="1.5" fill="#DC2626">CREDENTIAL GAP</text>')
fgap.append(arrow(260, 118, 500, 215))
fgap.append(_check(380, 167))
fgap.append(door(505, 70, 52, 60))
fgap.append(f'<text x="585" y="92" text-anchor="start" font-size="12.5" fill="{SOFT}" font-weight="600">Finance Office</text>')
fgap.append(f'<text x="585" y="109" text-anchor="start" font-size="10.5" fill="{MUTED}">Access Core — needs a keycard</text>')
fgap.append(door(505, 192, 52, 60))
fgap.append(f'<text x="585" y="214" text-anchor="start" font-size="12.5" fill="{SOFT}" font-weight="600">Legal Archive</text>')
fgap.append(f'<text x="585" y="229" text-anchor="start" font-size="10.5" fill="{MUTED}">Face Core — accepts keycard,</text>')
fgap.append(f'<text x="585" y="243" text-anchor="start" font-size="10.5" fill="{MUTED}">PIN, face or app</text>')
fgap = ''.join(fgap) + '</svg>'

# ---- Figure 4: a door's day ----------------------------------------------
BANDS = [  # (start, end, label, fg, bg)
    (0, 8, 'Locked', '#EF4444', '#FEE2E2'),
    (8, 9, 'Access Controlled', '#9CA3AF', '#F3F4F6'),
    (9, 18, 'Unlocked', '#10B981', '#D1FAE5'),
    (18, 22, 'Access Controlled', '#9CA3AF', '#F3F4F6'),
    (22, 24, 'Locked', '#EF4444', '#FEE2E2'),
]
f4 = ['<svg viewBox="0 0 760 170" xmlns="http://www.w3.org/2000/svg" role="img" '
      'aria-label="One weekday of a door schedule: Locked overnight, Access Controlled at the edges of the day, Unlocked during office hours" '
      'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
f4.append(f'<text x="380" y="28" text-anchor="middle" {HEAD}>MAIN LOBBY — ONE WEEKDAY</text>')
X0, X1, Y, H = 40, 720, 56, 52
for s0, e0, label, fg, bg in BANDS:
    x = X0 + (X1 - X0) * s0 / 24
    w = (X1 - X0) * (e0 - s0) / 24
    f4.append(f'<rect x="{x:.1f}" y="{Y}" width="{w:.1f}" height="{H}" fill="{bg}" stroke="{fg}" stroke-width="1.4"/>')
    if e0 - s0 >= 3:
        f4.append(f'<text x="{x + w / 2:.1f}" y="{Y + H / 2 + 4}" text-anchor="middle" font-size="11.5" fill="{fg}" font-weight="600">{label}</text>')
for hr in (0, 9, 18, 22, 24):
    x = X0 + (X1 - X0) * hr / 24
    f4.append(f'<text x="{x:.1f}" y="{Y + H + 22}" text-anchor="middle" font-size="10.5" fill="{MUTED}">{hr:02d}:00</text>')
f4.append(f'<text x="380" y="{Y + H + 52}" text-anchor="middle" font-size="11.5" fill="{SOFT}">'
          'Access Controlled at 08:00–09:00 and 18:00–22:00 — a valid credential is needed; '
          'Unlocked 09:00–18:00 — anyone can walk through.</text>')
f4 = ''.join(f4) + '</svg>'

# ---- Figure 5: two schedules side by side --------------------------------
f5 = ['<svg viewBox="0 0 760 250" xmlns="http://www.w3.org/2000/svg" role="img" '
      'aria-label="The door schedule sets the door state; the access level schedule sets when the permission works; a credential opens the door only where both allow it" '
      'font-family="IBM Plex Sans, sans-serif" style="min-width:0">']
ROWS = [
    ('DOOR SCHEDULE', 46, [
        (0, 8, '#EF4444', '#FEE2E2', 'Locked'),
        (8, 20, '#9CA3AF', '#F3F4F6', 'Access Controlled'),
        (20, 24, '#EF4444', '#FEE2E2', 'Locked'),
    ]),
    ('ACCESS LEVEL SCHEDULE', 124, [
        (0, 9, '#9CA3AF', '#F3F4F6', 'No Access'),
        (9, 18, '#10B981', '#D1FAE5', 'Access Granted'),
        (18, 24, '#9CA3AF', '#F3F4F6', 'No Access'),
    ]),
]
X0, X1, H = 40, 720, 40
for title, y, bands in ROWS:
    f5.append(f'<text x="40" y="{y - 10}" {MONO}>{title}</text>')
    for s0, e0, fg, bg, label in bands:
        x = X0 + (X1 - X0) * s0 / 24
        w = (X1 - X0) * (e0 - s0) / 24
        f5.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{H}" fill="{bg}" stroke="{fg}" stroke-width="1.4"/>')
        if e0 - s0 >= 4:
            f5.append(f'<text x="{x + w / 2:.1f}" y="{y + H / 2 + 4}" text-anchor="middle" font-size="11.5" fill="{fg}" font-weight="600">{label}</text>')
# the overlap where a credential works: 9..18
xo = X0 + (X1 - X0) * 9 / 24
wo = (X1 - X0) * 9 / 24
f5.append(f'<rect x="{xo:.1f}" y="38" width="{wo:.1f}" height="134" fill="none" stroke="#DC2626" stroke-width="2.5" rx="6"/>')
f5.append(f'<text x="{xo + wo / 2:.1f}" y="196" text-anchor="middle" font-size="11.5" fill="#DC2626" font-weight="600">'
          'Ali’s credential works here — 09:00–18:00, where both schedules allow it</text>')
for hr in (0, 8, 18, 20, 24):
    x = X0 + (X1 - X0) * hr / 24
    f5.append(f'<text x="{x:.1f}" y="226" text-anchor="middle" font-size="10.5" fill="{MUTED}">{hr:02d}:00</text>')
f5 = ''.join(f5) + '</svg>'


def fig(n, svg, caption):
    return (f'<figure class="fig" id="fig-{n}"><div class="canvas">{svg}</div>'
            f'<figcaption><b>Figure {n}</b> — {caption}</figcaption></figure>')


SECTIONS = [
    ('s1', '1', 'Access Control Structure', 'How is access organised?', f'''
<p class="body">Access is never granted one person to one door. It is always granted through four
building blocks, linked in order:</p>
<ul class="body" style="margin-top:4px">
<li><b>Users</b> — everyone who needs to get through a door. Each user holds credentials
(<a href="#s2">section 2</a>) and may have a validity period.</li>
<li><b>User groups</b> — named sets of users. A user can join more than one.</li>
<li><b>Access levels</b> — named bundles of doors plus a schedule. A group is assigned one
or more access levels; this is the only way doors are granted.</li>
<li><b>Doors</b> — the physical openings, each with its own device: <b>Access Core</b> (card reader),
<b>Access Core Pro</b> (QR + PIN reader), or <b>Face Core</b> (QR + PIN + face reader).</li>
</ul>
<div class="example"><div class="ex-title">Example</div>
<p class="body">Ali is a member of <b>Finance</b>. Finance is assigned the
<b>Finance &amp; Legal Floor</b> access level, which includes the Finance Office and the Legal
Archive. Ali can now open both doors, because he is in a group whose access level includes
them — no door was granted to him directly.</p>
</div>
<div class="cast"><div class="cast-title">The example used throughout this document</div>
<ul>
<li><b>User</b> — Ali</li>
<li><b>Credentials</b> — Ali holds (1) a keycard and (2) a PIN</li>
<li><b>User groups</b><ol>
<li>Finance</li>
<li>All Employees</li>
</ol></li>
<li><b>Access levels</b><ol>
<li>Finance &amp; Legal Floor — assigned to Finance</li>
<li>Main Entrance — assigned to All Employees</li>
</ol></li>
<li><b>Doors</b><ol>
<li>Finance Office — in Finance &amp; Legal Floor</li>
<li>Legal Archive — in Finance &amp; Legal Floor</li>
<li>Main Lobby — in Main Entrance</li>
</ol></li>
</ul></div>
{fig(1, f1, 'a user is a member of groups; a group is assigned access levels; an access level includes doors')}
'''),

    ('s2', '2', 'How Users Get Access', 'How does a person get in?', f'''
<p class="body">The structure in <a href="#s1">section 1</a> decides <i>which</i> doors a user may
open. To actually open one, the user presents a <b>credential</b> they hold: a PIN, a keycard,
their face, or the Sentritec Pass app (remote or Bluetooth unlock). A user without a credential
opens nothing, whatever groups they are in.</p>
<p class="body" style="margin-top:10px">Getting Ali through his first door takes four steps:</p>
<ol class="body" style="margin-top:4px">
<li>An admin creates Ali as a user (or he syncs in from the company directory).</li>
<li>The admin adds Ali to the <b>Finance</b> group.</li>
<li>The admin assigns the <b>Finance &amp; Legal Floor</b> access level to the <b>Finance</b> group. The doors it includes are the doors Ali may open.</li>
<li>The admin enrols a credential for Ali — a PIN, a keycard, his face — or sends him the app
invitation. Ali can now open the Finance Office and the Legal Archive.</li>
</ol>
{fig(2, f2, 'a user holds credentials and presents one at the door; their groups decide which doors open')}
<p class="body" style="margin-top:14px">Which credential a door needs depends on its device.</p>
<div class="example"><div class="ex-title">Example</div>
<ul class="body">
<li><b>Finance Office</b> — uses <b>Access Core</b>, so it needs a keycard.</li>
<li><b>Legal Archive</b> — uses <b>Face Core</b>, so it accepts a keycard, a PIN, a face, or the app.</li>
</ul>
<p class="body" style="margin-top:10px">Ali holds a keycard and a PIN, so he can open both doors:</p>
<ul class="body" style="margin-top:4px">
<li>His keycard opens the Finance Office.</li>
<li>His PIN or keycard opens the Legal Archive.</li>
</ul>
</div>
{fig(3, fcred, 'two doors, two devices — Ali opens each with a credential its device accepts')}
<div class="example"><div class="ex-title">Example — credential gap</div>
<p class="body">If Ali held only a PIN, he would have a <b>credential gap</b> — a door his group
grants, but that he cannot open:</p>
<ul class="body" style="margin-top:4px">
<li>His PIN opens the Legal Archive.</li>
<li>The Finance Office refuses him → Access Core reads keycards only.</li>
</ul>
</div>
{fig(4, fgap, 'Ali holds only a PIN — the Finance Office is granted to him, but he cannot open it')}
'''),

    ('s3', '3', 'When &amp; Where Users Can Unlock Doors', 'When and where does a credential work?', f'''
<p class="body"><b>Where</b>: a user may open only the doors that their
groups’ access levels include. An access level keeps the three answers in one place — which
doors, which times, and which groups.</p>
{fig(5, fwww, 'one access level answers where, when and who in a single named bundle')}
<p class="body" style="margin-top:14px">A user who belongs to several groups receives the combined access of all of them.</p>
<div class="example"><div class="ex-title">Example</div>
<p class="body">Ali is in two groups:</p>
<ol class="body" style="margin-top:4px">
<li><b>Finance</b> gives him access to the Finance Office and the Legal Archive.</li>
<li><b>All Employees</b> gives him access to the Main Lobby.</li>
</ol>
<p class="body" style="margin-top:10px">Ali can open all three doors: the Finance Office, the Legal Archive and the Main Lobby.</p>
</div>
<p class="body" style="margin-top:10px"><b>When</b> is decided by three independent checks. The
door opens only when all three pass:</p>
<ul class="body" style="margin-top:4px">
<li>The user holds a credential the door&rsquo;s device requires.</li>
<li>Today falls within the user&rsquo;s validity period, if one is set.</li>
<li>The schedules allow this moment — the door&rsquo;s own schedule and the access
level&rsquo;s schedule (<a href="#s5">section 5</a>).</li>
</ul>
<div class="example"><div class="ex-title">Example</div>
<p class="body">On Tuesday at 10:00 Ali taps his keycard at the Finance Office and the door
opens. On Sunday the access level&rsquo;s schedule is in a <b>No Access</b> window, so the same card
on the same door is refused.</p>
</div>
{fig(6, f3, 'a door opens only when the credential, the validity period and the schedules all allow it')}
'''),

    ('s4', '4', 'Door States', 'What state is a door in?', f'''
<p class="body">A door is always in exactly one state, set by its door schedule
(<a href="#s5">section 5</a>) through the week:</p>
<ul class="body" style="margin-top:4px">
<li><b>Access Controlled</b> — the door is locked; a valid credential unlocks it. This is the default state.</li>
<li><b>Unlocked</b> — the door is open; anyone can walk through, no credential needed. This is also called free passage.</li>
<li><b>Card + PIN</b> — higher security; the user must present two credentials, one after
the other.</li>
<li><b>Locked</b> — the door is locked for everyone, even valid users.</li>
</ul>
<div class="example"><div class="ex-title">Example</div>
<p class="body">The <b>Main Lobby</b> from Ali’s example is Unlocked during office hours,
Access Controlled in the early morning and evening, and Locked overnight. For Ali this means:</p>
<ul class="body" style="margin-top:4px">
<li>During office hours he walks through — no credential needed.</li>
<li>In the early morning and evening he must present a credential to enter.</li>
<li>Overnight the door refuses everyone, including Ali.</li>
</ul>
</div>
{fig(7, f4, 'one weekday of a door schedule — each interval is a door state')}
'''),

    ('s5', '5', 'Schedules', 'Which schedule does what?', f'''
<p class="body">Two kinds of schedule are written in the same week grid, but they answer
different questions:</p>
<ul class="body" style="margin-top:4px">
<li>A <b>door schedule</b> controls how the physical door behaves — the state it is in
throughout the day (<a href="#s4">section 4</a>).</li>
<li>An <b>access level schedule</b> controls when users and groups may use their credentials
to unlock access-controlled doors. Its intervals are <b>Access Granted</b> and <b>No Access</b>.</li>
</ul>
<p class="body" style="margin-top:10px">A credential opens a door only where the two agree: the
door must be in a state that accepts credentials — an <b>Access Controlled</b> interval — and the access level must be in an
<b>Access Granted</b> interval.</p>
<p class="body" style="margin-top:10px">A door schedule is written once and reused — the same
schedule can apply to any number of doors. An access level’s schedule is different: it is drawn
on the access level itself when the access level is created.</p>
<div class="example"><div class="ex-title">Example</div>
<p class="body">The Finance Office door is Access Controlled 08:00–20:00, and the
<b>Finance &amp; Legal Floor</b> access level grants 09:00–18:00. Ali’s keycard works only
from 09:00 to 18:00, the hours where both schedules allow it.</p>
</div>
{fig(8, f5, 'the door schedule and the access level schedule — a credential works only where both allow it')}
'''),
]

# ---------------------------------------------------------------- shell
PAGE_HEAD = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>''' + DOC_TITLE + '''</title></head><body>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>
:root{--surface:#FFFFFF;--ink:#191919;--ink-soft:#3E3E3C;--muted:#6E6B66;--rule:#E3E0D9;--rule-strong:#CFCBC2;--chrome:#454B6B;--chrome-soft:#8389B5;--shadow:0 1px 2px rgba(25,25,25,.05),0 8px 24px -16px rgba(25,25,25,.28)}
*{box-sizing:border-box}
*{scrollbar-width:thin;scrollbar-color:rgba(0,0,0,.25) transparent}
*::-webkit-scrollbar{width:6px;height:6px}
*::-webkit-scrollbar-track{background:transparent}
*::-webkit-scrollbar-thumb{background:rgba(0,0,0,.18);border-radius:3px}
*::-webkit-scrollbar-thumb:hover{background:rgba(0,0,0,.35)}
body{margin:0;background:#F9F9F9;color:var(--ink);font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:794px;margin:28px auto 56px;padding:0;display:flex;flex-direction:column;gap:24px;counter-reset:sheet}
h1,h2,h3{font-family:Archivo,"IBM Plex Sans",sans-serif;text-wrap:balance;margin:0}
h1{font-size:22.5px;font-weight:700;letter-spacing:-.022em;line-height:1.2;white-space:nowrap;text-align:center}
h2{font-size:21px;font-weight:650;letter-spacing:-.012em}
p{margin:0}
.eyebrow{font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.masthead{padding:76px 56px 56px}
.masthead,section.sec{background:var(--surface);border:1px solid var(--rule);border-radius:6px;box-shadow:var(--shadow);min-height:1123px;position:relative;counter-increment:sheet}
.masthead::after,section.sec::after{content:"Page " counter(sheet);position:absolute;top:26px;right:32px;font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--muted)}
.masthead::before,section.sec::before{content:"Confidential";position:absolute;top:26px;left:32px;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.08em;color:var(--muted)}
section.sec{padding:76px 56px 64px;animation:rise .5s cubic-bezier(.2,.7,.3,1) both}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
section.sec>h2{font-size:26px;padding-bottom:10px;border-bottom:2px solid var(--chrome)}
.meta-line{margin:14px 0 0;font-size:13px;color:var(--muted);text-align:center;font-style:italic}
.draft-row{text-align:center}
.draft-chip{display:inline-block;margin-top:18px;padding:4px 12px;border-radius:999px;background:#FEF3C7;color:#96540F;font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase}
.lede{margin-top:26px;max-width:66ch;font-size:16px;line-height:1.6;color:var(--ink-soft)}
nav.toc{margin-top:34px}
nav.toc .toc-title{font-family:Archivo,"IBM Plex Sans",sans-serif;font-size:17px;font-weight:700;margin-bottom:12px}
nav.toc a{display:flex;align-items:baseline;gap:10px;padding:5px 0;text-decoration:none;color:var(--ink);font-size:14.5px;line-height:1.5;transition:color .15s}
nav.toc a::after{content:"";flex:1;margin-left:10px;border-bottom:1.5px dotted var(--rule-strong);transform:translateY(-3px)}
nav.toc a:hover{color:var(--chrome)}
nav.toc a:hover::after{border-bottom-color:var(--chrome-soft)}
nav.toc .k{font-family:"IBM Plex Mono",monospace;font-size:11.5px;color:var(--chrome-soft);min-width:18px}
.num{font-family:"IBM Plex Mono",monospace;color:var(--chrome-soft);font-weight:500;margin-right:8px}
h3.q{font-size:18px;font-weight:650;margin:30px 0 10px}
.body{max-width:76ch;color:var(--ink-soft)}
ul.body,ol.body{margin:0;padding-left:20px}
ul.body li,ol.body li{margin-top:6px}
.body b{color:var(--ink);font-weight:600}
.body a{color:var(--chrome);font-weight:500;text-decoration:underline;text-underline-offset:2px}
.body a:hover{color:var(--chrome-soft)}
.example{margin-top:16px;padding:16px 20px;background:#F1EFEB;border-radius:12px;max-width:76ch}
.example .ex-title{font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.example p.body{max-width:none}
.cast{margin-top:18px;padding:16px 20px;background:#EDEEF4;border-radius:12px;max-width:76ch}
.cast .cast-title{font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.cast ul{margin:0;padding-left:20px;color:var(--ink-soft)}
.cast li{margin-top:4px}
.cast ol{margin:2px 0 0;padding-left:22px}
figure.fig{margin:22px 0 0;text-align:center}
figure.fig .canvas{background:#fff;border:1px solid var(--rule);border-radius:12px;max-width:680px;margin:0 auto;padding:18px}
figure.fig svg{width:100%;height:auto;display:block}
figcaption{margin-top:10px;font-size:12.5px;color:var(--muted)}
figcaption b{color:var(--ink-soft)}
h2[id],h3[id],section[id]{scroll-margin-top:24px}
@media (max-width:860px){.masthead{padding:56px 24px}section.sec{padding:40px 24px}h1{white-space:normal}}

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
.gloss-search input{width:100%;padding:8px 10px 8px 32px;border:1px solid var(--rule-strong);border-radius:18px;font:inherit;font-size:13.5px;color:var(--ink);background:#fff;transition:border-color .15s,box-shadow .15s}
.gloss-search input:focus{outline:none;border-color:var(--chrome-soft);box-shadow:0 0 0 3px #EDEEF4}
.gloss-search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none;height:14px;width:14px;cursor:pointer;background-color:var(--muted);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 6l12 12M18 6L6 18'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 6l12 12M18 6L6 18'/%3E%3C/svg%3E") center/contain no-repeat}
.gloss-search input::-webkit-search-cancel-button:hover{background-color:var(--ink)}
.gloss-panel dt[hidden],.gloss-panel dd[hidden]{display:none}
.gloss-empty{margin:12px 0 2px;font-size:13px;color:var(--muted)}
.gloss-panel dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:16px 18px;font-size:13.2px;line-height:1.55}
.gloss-panel dt{font-weight:600;color:var(--ink);white-space:nowrap}
.gloss-panel dd{margin:0;color:var(--muted)}
.zoom-ctl{position:fixed;right:18px;bottom:18px;z-index:60;display:flex;align-items:stretch;background:#fff;border:1px solid var(--rule);border-radius:999px;box-shadow:0 2px 12px rgba(25,25,25,.10);overflow:hidden}
.zoom-ctl button{border:0;background:none;cursor:pointer;font-family:"IBM Plex Mono",monospace;font-size:14px;color:var(--ink-soft);padding:8px 13px;line-height:1}
.zoom-ctl button:hover{background:#F1EFEB;color:var(--ink)}
#zoom-val{font-size:11.5px;min-width:54px;text-align:center;border-left:1px solid var(--rule);border-right:1px solid var(--rule)}
@media (max-width:620px){.gloss-fab{top:12px;right:12px}.gloss-btn span{display:none}.gloss-btn{padding:10px;gap:0}.gloss-panel dl{grid-template-columns:1fr;gap:3px}.gloss-panel dd{margin-bottom:13px}}
@media print{.gloss-fab,.zoom-ctl{display:none}.wrap{zoom:1!important}}
.toc-bar{position:fixed;top:0;left:0;right:0;z-index:50;background:rgba(255,255,255,.97);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);border:1px solid var(--rule);border-top:0;border-radius:0 0 12px 12px;box-shadow:0 6px 20px rgba(25,25,25,.08);transform:translateY(calc(-100% - 4px));visibility:hidden;transition:transform .18s ease,visibility .18s}
.toc-bar .in{max-width:794px;margin:0 auto;display:flex;gap:20px;align-items:center;height:40px;padding:0 20px;white-space:nowrap;overflow-x:auto;scrollbar-width:none}
.toc-bar .in::-webkit-scrollbar{display:none}
.toc-bar a{text-decoration:none;color:var(--ink-soft);font-size:12.5px;display:inline-flex;gap:6px;align-items:baseline;flex:none}
.toc-bar a:hover{color:var(--chrome);text-shadow:0 0 .6px currentColor,0 0 .6px currentColor}
.toc-bar .k{font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--chrome)}
.toc-bar .lbl{font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);flex:none}
.toc-bar .tb-close{order:99;margin-left:auto;border:0;background:none;cursor:pointer;font-size:16px;line-height:1;color:var(--muted);padding:4px 8px;border-radius:6px}
.toc-bar .tb-close:hover{color:var(--ink);background:#F1EFEB}
body.tocbar-on .toc-bar{transform:translateY(0);visibility:visible}
body.tocbar-on .gloss-fab{top:50px}
.gloss-fab{transition:top .18s ease}
.page-badge{position:fixed;right:28px;top:50%;transform:translateY(-50%);background:rgba(25,25,25,.85);color:#fff;font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.04em;padding:6px 13px;border-radius:999px;opacity:0;transition:opacity .18s;pointer-events:none;z-index:70}
.page-badge.on{opacity:1}
.lightbox{position:fixed;inset:0;z-index:80;background:rgba(20,19,17,.85);display:flex;align-items:center;justify-content:center;padding:28px;cursor:zoom-out}
.lightbox[hidden]{display:none}
.lightbox svg{max-width:min(96vw,1200px);max-height:92vh;background:#fff;border-radius:12px;padding:24px;width:100%;height:auto}
figure.fig .canvas{cursor:zoom-in}
@media print{.toc-bar,.page-badge{display:none}}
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

import html as _html
gloss_dl = ''.join(f'<dt>{_html.escape(k)}</dt><dd>{_html.escape(v)}</dd>' for k, v in GLOSSARY)
parts = [PAGE_HEAD.replace('{GLOSS_DL}', gloss_dl)]

toc = ''.join(f'<a href="#{sid}"><span class="k">{num}</span>{title}</a>'
              for sid, num, title, _, _ in SECTIONS)
parts.append(f'''<header class="masthead">
<h1>{DOC_TITLE}</h1>
<p class="meta-line">{BYLINE}</p>
<p class="lede">How access control works in Sentritec One — who gets access, how doors open, and the schedules behind them. Each module&rsquo;s SRS carries the full detail.</p>
<nav class="toc" aria-label="Table of Contents"><div class="toc-title">Table of Contents</div>{toc}</nav>
</header>''')

for sid, num, title, question, body in SECTIONS:
    parts.append(f'''<section class="sec" id="{sid}">
<h2><span class="num">{num}</span>{title}</h2>
<h3 class="q">{question}</h3>
{body}
</section>''')

parts.append('</div>')
bar = ['<div class="toc-bar" id="toc-bar"><div class="in">'
       '<button type="button" class="tb-close" id="tb-close" title="Hide contents bar" aria-label="Hide contents bar">\u00d7</button>'
       '<span class="lbl">Contents</span>']
for sid, num, title, _q, _b in SECTIONS:
    bar.append(f'<a href="#{sid}"><span class="k">{num}</span>{title}</a>')
bar.append('</div></div>')
parts.append(''.join(bar))
parts.append('''<div class="page-badge" id="page-badge" aria-hidden="true">Page 1</div>
<div class="lightbox" id="lightbox" hidden></div>
<script>
(function(){var t=document.querySelector('nav.toc');if(!t)return;function sync(on){document.body.classList.toggle('tocbar-on',on);try{parent.postMessage({sentritecTocbar:on},'*')}catch(err){}}new IntersectionObserver(function(e){var r=e[0];sync(!r.isIntersecting&&r.boundingClientRect.top<0&&!window.__tocbarHidden)},{threshold:0}).observe(t);var c=document.getElementById('tb-close');if(c)c.addEventListener('click',function(){window.__tocbarHidden=true;sync(false)});})();
(function(){var sheets=Array.prototype.slice.call(document.querySelectorAll('.masthead,section.sec'));
if(!sheets.length)return;var badge=document.getElementById('page-badge'),t;
addEventListener('scroll',function(){var mid=innerHeight/2,idx=-1;
for(var i=0;i<sheets.length;i++){var r=sheets[i].getBoundingClientRect();if(r.top<=mid&&r.bottom>=mid){idx=i;break}}
if(idx<0){idx=(sheets[0].getBoundingClientRect().top>mid)?0:sheets.length-1}
var id=sheets[idx]&&sheets[idx].id?sheets[idx].id:null;if(id!==window.__lastSec){window.__lastSec=id;try{parent.postMessage({sentritecActiveFr:id},'*')}catch(e){}}badge.textContent='Page '+(idx+1);badge.classList.add('on');
clearTimeout(t);t=setTimeout(function(){badge.classList.remove('on')},900)},{passive:true});
})();
(function(){var lb=document.getElementById('lightbox');
function show(){lb.hidden=false;document.body.style.overflow='hidden';try{parent.postMessage({sentritecLightbox:true},'*')}catch(err){}}
function close(){lb.hidden=true;var cl=lb.querySelector('svg');if(cl)cl.remove();document.body.style.overflow='';try{parent.postMessage({sentritecLightbox:false},'*')}catch(err){}}
document.addEventListener('click',function(e){var cv=e.target.closest('figure.fig .canvas');
if(cv){var svg=cv.querySelector('svg');if(!svg)return;lb.appendChild(svg.cloneNode(true));show();return}});
lb.addEventListener('click',close);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)close()});
})();
(function(){var k='srs.scroll:'+location.pathname;
if(!location.hash)try{var y=parseFloat(localStorage.getItem(k));if(!isNaN(y)&&y>0)requestAnimationFrame(function(){window.scrollTo(0,y)})}catch(e){}
var t;addEventListener('scroll',function(){clearTimeout(t);t=setTimeout(function(){try{localStorage.setItem(k,window.scrollY)}catch(e){}},150)},{passive:true})
})();
(function(){var h=document.querySelector('.masthead h1');if(!h)return;
function fit(){h.style.fontSize='';var s=parseFloat(getComputedStyle(h).fontSize);
while(h.scrollWidth>h.clientWidth&&s>13){s-=0.5;h.style.fontSize=s+'px'}}
fit();addEventListener('resize',fit);})();
</script>''')
parts.append('''
<div class="zoom-ctl" id="zoom-ctl" aria-label="Zoom">
  <button type="button" id="zoom-out" title="Zoom out">\u2212</button>
  <button type="button" id="zoom-val" title="Reset zoom">100%</button>
  <button type="button" id="zoom-in" title="Zoom in">+</button>
</div>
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
''' + ASSISTANT + '''</body></html>''')

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'access-control-structure.html')
html = '\n'.join(parts)
import _last_updated
import _changelog
html = _changelog.apply(html, out, _last_updated.TOKEN)   # confirmed SRSs only; see _changelog.py
html = _last_updated.stamp(html, out)
import page_layout as _page_layout   # toolkit/srs/: the docs' page layout, around the finished document
html = _page_layout.wrap(html, out)
open(out, 'w', encoding='utf-8').write(html)
print('ok', out, f'({len(html) // 1024} KB)')
