"""
Concept figures for the module box (section 3) of the Schedules and the
Doors & Access Levels SRSs — the counterpart of the two hand-drawn figures
that open the Users SRS.

Each function returns a list of (svg, caption) pairs for CONCEPT_FIGURES.
Every name in a figure is a record in the demo data: Ali Rahman in the
Finance group, the Finance & Legal Floor access level and door, Main Lobby
Entrance on Office Hours, and the Wesak Day door exception. Check them
against frontend/src/features/user-admin/modules/shared/data before
changing a label.
"""

INK = '#191919'
MUTED = '#6E6B66'
SOFT = '#3E3E3C'
FRAME = '#8389B5'
ARROW = '#CFCBC2'
GREEN, GREEN_FILL = '#059669', '#E8F5F0'
RED, RED_FILL = '#ED5145', '#FDEDEB'
GREY_FILL = '#F1EFEB'
FONT = 'font-family="IBM Plex Sans, sans-serif"'
MONO = 'font-family="IBM Plex Mono, monospace"'


def _svg(w, h, label, body):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{label}" {FONT} style="min-width:0">{body}</svg>')


def _head(x, y, text, anchor='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" {MONO} font-size="12" letter-spacing="2" '
            f'fill="{MUTED}">{text}</text>')


def _text(x, y, text, size=12.5, fill=SOFT, weight='400', anchor='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}">{text}</text>')


def _person(cx, cy, filled=True, scale=1.0):
    r, w = 7.5 * scale, 11 * scale
    if filled:
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>'
                f'<path d="M{cx - w} {cy + 24 * scale} a{w} {w} 0 0 1 {2 * w} 0 z" fill="{INK}"/>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx - w} {cy + 24 * scale} a{w} {w} 0 0 1 {2 * w} 0 z" fill="none" stroke="{INK}" '
            f'stroke-width="2" stroke-linejoin="round"/>')


def _arrow(x1, y, x2, label=None):
    out = (f'<path d="M{x1} {y} h{x2 - x1 - 26}" stroke="{ARROW}" stroke-width="6" stroke-linecap="round"/>'
           f'<path d="M{x2 - 28} {y - 12} L{x2 - 6} {y} L{x2 - 28} {y + 12} Z" fill="{ARROW}"/>')
    if label:
        out += (f'<text x="{(x1 + x2) / 2}" y="{y - 18}" text-anchor="middle" {MONO} font-size="10.5" '
                f'letter-spacing="1.5" fill="{MUTED}">{label}</text>')
    return out


def _door(x, y, w=46, h=80, stroke=INK, fill='none'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<circle cx="{x + w - 10}" cy="{y + h / 2 + 4}" r="3.2" fill="{stroke}"/>')


# ---------------------------------------------------------------- Schedules

def schedules_figures():
    # Figure 1 — Main Lobby Entrance, week of 17–23 May 2026: Office Hours
    # (Unlocked Mon–Fri 8 AM–5 PM, Access Controlled otherwise) and the
    # Wesak Day door exception (Locked all day, Fri 22 May).
    days = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']
    dates = ['17', '18', '19', '20', '21', '22', '23']
    x0, cw, ch = 196, 72, 64
    rows = [('DOOR SCHEDULE', 'Office Hours', 70),
            ('DOOR EXCEPTION', 'Wesak Day', 160),
            ('DOOR STATE', 'what the door does', 262)]
    b = []
    for i, (d, n) in enumerate(zip(days, dates)):
        cx = x0 + i * cw + cw / 2
        b.append(_head(cx, 34, d))
        b.append(_text(cx, 54, n, size=12, fill=MUTED))
    weekday = lambda i: 1 <= i <= 5
    for label, sub, top in rows:
        b.append(_head(20, top + 28, label, anchor='start'))
        b.append(_text(20, top + 46, sub, size=12, fill=SOFT, anchor='start'))
    for i in range(7):
        x = x0 + i * cw + 4
        w = cw - 8
        # schedule row
        top = rows[0][2]
        b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{ch}" rx="6" fill="{GREY_FILL}" stroke="{ARROW}"/>')
        if weekday(i):
            b.append(f'<rect x="{x}" y="{top + ch * 8 / 24}" width="{w}" height="{ch * 9 / 24}" rx="3" '
                     f'fill="{GREEN_FILL}" stroke="{GREEN}" stroke-width="1.4"/>')
        # exception row — Friday only
        top = rows[1][2]
        if i == 5:
            b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{ch}" rx="6" fill="{RED_FILL}" stroke="{RED}" stroke-width="1.6"/>')
        else:
            b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{ch}" rx="6" fill="none" stroke="{ARROW}" stroke-dasharray="4 4"/>')
        # result row
        top = rows[2][2]
        if i == 5:
            b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{ch}" rx="6" fill="{RED_FILL}" stroke="{RED}" stroke-width="1.6"/>')
        else:
            b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{ch}" rx="6" fill="{GREY_FILL}" stroke="{ARROW}"/>')
            if weekday(i):
                b.append(f'<rect x="{x}" y="{top + ch * 8 / 24}" width="{w}" height="{ch * 9 / 24}" rx="3" '
                         f'fill="{GREEN_FILL}" stroke="{GREEN}" stroke-width="1.4"/>')
    # the exception replaces Friday
    fx = x0 + 5 * cw + cw / 2
    b.append(f'<path d="M{fx} {rows[1][2] + ch + 6} V{rows[2][2] - 10}" stroke="{RED}" stroke-width="2" '
             f'stroke-dasharray="4 3"/><path d="M{fx - 6} {rows[2][2] - 14} L{fx} {rows[2][2] - 4} '
             f'L{fx + 6} {rows[2][2] - 14}" fill="none" stroke="{RED}" stroke-width="2"/>')
    # legend
    ly = 356
    for k, (fill, stroke, name) in enumerate([(GREY_FILL, ARROW, 'Access Controlled'),
                                              (GREEN_FILL, GREEN, 'Unlocked'),
                                              (RED_FILL, RED, 'Locked')]):
        lx = 196 + k * 170
        b.append(f'<rect x="{lx}" y="{ly - 11}" width="22" height="14" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        b.append(_text(lx + 30, ly, name, size=12, anchor='start'))
    fig1 = _svg(720, 372, 'Main Lobby Entrance follows Office Hours each weekday; the Wesak Day door exception '
                'locks it all day on Friday 22 May', ''.join(b))

    # Figure 2 — the three main door states, Ali at the Finance & Legal Floor door.
    b = []
    cols = [(120, 'UNLOCKED', GREEN, GREEN_FILL, 'Opens for anyone,', 'no credential needed', 'open'),
            (360, 'ACCESS CONTROLLED', INK, '#FFFFFF', 'Opens for Ali: his group is', 'assigned an access level', 'ali'),
            (600, 'LOCKED', RED, RED_FILL, 'Opens for no one,', 'Ali included', 'shut')]
    for cx, head, stroke, fill, l1, l2, kind in cols:
        b.append(_head(cx, 34, head))
        b.append(_door(cx + 6, 70, stroke=stroke, fill=fill))
        if kind == 'ali':
            b.append(_person(cx - 40, 98))
            b.append(_text(cx - 40, 150, 'Ali', size=12, fill=INK, weight='600'))
        else:
            b.append(_person(cx - 40, 98, filled=False))
        mark_x, mark_y = cx + 29, 175
        if kind == 'shut':
            b.append(f'<path d="M{mark_x - 9} {mark_y - 9} l18 18 M{mark_x + 9} {mark_y - 9} l-18 18" '
                     f'stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')
        else:
            b.append(f'<path d="M{mark_x - 10} {mark_y} l7 8 l14 -16" fill="none" stroke="{GREEN}" '
                     f'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        b.append(_text(cx, 214, l1))
        b.append(_text(cx, 232, l2))
    fig2 = _svg(720, 250, 'Unlocked opens for anyone, Access Controlled opens for Ali through his access level, '
                'Locked opens for no one', ''.join(b))

    return [
        (fig1, 'Main Lobby Entrance uses the Office Hours door schedule; the Wesak Day door exception locks it '
               'all day on Friday 22 May.'),
        (fig2, 'Three door states at the Finance & Legal Floor door: Unlocked opens for anyone, Access '
               'Controlled opens for Ali through his access level, and Locked opens for no one.'),
    ]


# ---------------------------------------------------------------- Doors & Access Levels

def doors_figures():
    # Figure 1 — where a door is placed, and what its reader accepts.
    b = []
    nest = [(20, 50, 680, 210, 'SITE', 'KL HQ — Menara TechHub'),
            (44, 92, 632, 156, 'BUILDING', 'Tower A'),
            (68, 134, 584, 102, 'FLOOR', 'Level 14 — Finance &amp; Legal')]
    for x, y, w, h, head, name in nest:
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{FRAME}" '
                 f'stroke-width="1.8" stroke-dasharray="5 5"/>')
        b.append(_head(x + 14, y + 22, head, anchor='start'))
        b.append(_text(x + 14 + len(head) * 9.6 + 14, y + 22, name, size=12.5, anchor='start'))
    b.append(_door(110, 160, w=40, h=64))
    b.append(_text(190, 190, 'Finance &amp; Legal Floor', size=13, fill=INK, weight='600', anchor='start'))
    b.append(_text(190, 208, 'the door', size=12, fill=MUTED, anchor='start'))
    b.append(_arrow(366, 192, 448, 'CONTROLLED BY'))
    b.append(f'<rect x="456" y="166" width="190" height="52" rx="10" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    b.append(_text(551, 189, 'Reader: Face Core', size=12.5, fill=INK, weight='600'))
    b.append(_text(551, 207, 'Mobile App · Pin · Face Unlock', size=11.5, fill=MUTED))
    fig1 = _svg(720, 276, 'The Finance and Legal Floor door is placed on Level 14 of Tower A at KL HQ, and its '
                'Face Core reader accepts Mobile App, Pin and Face Unlock', ''.join(b))

    # Figure 2 — who can open the door: user, group, access level, door.
    b = []
    b.append(_head(80, 34, 'USER'))
    b.append(_head(260, 34, 'USER GROUP'))
    b.append(_head(470, 34, 'ACCESS LEVEL'))
    b.append(_head(655, 34, 'DOOR'))
    b.append(_person(80, 104, scale=1.3))
    b.append(_text(80, 160, 'Ali Rahman', size=13, fill=INK, weight='600'))
    b.append(_arrow(116, 120, 196, 'MEMBER OF'))
    b.append(f'<rect x="200" y="96" width="120" height="48" rx="12" fill="none" stroke="{FRAME}" '
             f'stroke-width="1.8" stroke-dasharray="5 5"/>')
    b.append(_text(260, 125, 'Finance', size=13))
    b.append(_arrow(324, 120, 392, 'ASSIGNED'))
    b.append(f'<rect x="396" y="78" width="148" height="84" rx="12" fill="none" stroke="{FRAME}" stroke-width="1.8"/>')
    b.append(_text(470, 104, 'Finance &amp; Legal Floor', size=12.5, fill=INK, weight='600'))
    b.append(_text(470, 124, 'its doors', size=11.5, fill=MUTED))
    b.append(_text(470, 142, '+ Access Granted windows', size=11.5, fill=MUTED))
    b.append(_arrow(548, 120, 612, 'COVERS'))
    b.append(_door(632, 80))
    b.append(_text(655, 182, 'Finance &amp; Legal Floor', size=12, fill=SOFT))
    fig2 = _svg(720, 200, 'Ali is a member of Finance, which is assigned the Finance and Legal Floor access level, '
                'which covers the Finance and Legal Floor door', ''.join(b))

    return [
        (fig1, 'Every door is placed on a floor, inside a building and a site. The reader’s device type '
               'determines which credentials the door accepts.'),
        (fig2, 'Ali opens the Finance & Legal Floor door because the Finance group is assigned the Finance '
               '& Legal Floor access level, which covers that door.'),
    ]



# ---------------------------------------------------------------- Sites

PIN_DOOR, PIN_EXIT = '#6167A0', '#16A34A'   # floor-plan pin colours in the portal


def _pin(cx, cy, label, color):
    return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="{color}" stroke="#FFFFFF" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-size="11" font-weight="700" '
            f'fill="#FFFFFF">{label}</text>')


def sites_figures():
    # Figure 1 — the structure, down to the doors pinned on one floor plan.
    # KL HQ — Menara TechHub / Tower A / Level 8 — HR & People Ops holds
    # HR Office Door (pin 1), Interview Room Door (pin 2) and Level 8 Fire
    # Exit (pin 3, emergency exit, at the east end of the corridor).
    b = []
    nest = [(20, 20, 680, 290, 'SITE', 'KL HQ — Menara TechHub'),
            (44, 62, 632, 234, 'BUILDING', 'Tower A'),
            (68, 104, 584, 180, 'FLOOR', 'Level 8 — HR &amp; People Ops')]
    for x, y, w, h, head, name in nest:
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{FRAME}" '
                 f'stroke-width="1.8" stroke-dasharray="5 5"/>')
        b.append(_head(x + 14, y + 22, head, anchor='start'))
        b.append(_text(x + 14 + len(head) * 9.6 + 14, y + 22, name, size=12.5, anchor='start'))
    # the floor plan: two rows of offices either side of a corridor
    px, py, pw, ph = 92, 138, 300, 112
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="3" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{px}" y="{py + 46}" width="{pw}" height="20" fill="{GREY_FILL}"/>')
    for k in range(1, 4):
        x = px + k * pw / 4
        b.append(f'<path d="M{x} {py} V{py + 46} M{x} {py + 66} V{py + ph}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<path d="M{px} {py + 46} H{px + pw} M{px} {py + 66} H{px + pw}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(_pin(px + 38, py + 46, '1', PIN_DOOR))
    b.append(_pin(px + 112, py + 46, '2', PIN_DOOR))
    b.append(_pin(px + pw, py + 56, '3', PIN_EXIT))
    b.append(_text(px + pw / 2, py + ph + 18, 'floor plan', size=11.5, fill=MUTED))
    # what each pin is
    for k, (name, note, color) in enumerate([
            ('HR Office Door', 'a door', PIN_DOOR),
            ('Interview Room Door', 'a door', PIN_DOOR),
            ('Level 8 Fire Exit', 'an emergency exit, shown in green', PIN_EXIT)]):
        y = 150 + k * 46
        b.append(_pin(436, y, str(k + 1), color))
        b.append(_text(458, y - 3, name, size=13, fill=INK, weight='600', anchor='start'))
        b.append(_text(458, y + 15, note, size=12, fill=MUTED, anchor='start'))
    fig1 = _svg(720, 330, 'KL HQ — Menara TechHub contains Tower A, which contains Level 8 — HR and People Ops; '
                'its floor plan shows HR Office Door as pin 1, Interview Room Door as pin 2 and Level 8 Fire '
                'Exit, an emergency exit, as green pin 3', ''.join(b))

    # Figure 2 — what the map shows, and which part restricts the app.
    b = []
    b.append(_head(250, 34, 'SITE MAP'))
    b.append(_head(590, 34, 'WHAT IT DOES'))
    b.append(f'<path d="M70 92 L300 70 L420 140 L392 280 L180 300 L56 210 Z" fill="none" stroke="#616794" '
             f'stroke-width="2" stroke-dasharray="7 5"/>')
    for cx, cy, r, name in [(176, 168, 56, 'Tower A'), (300, 170, 56, 'Tower B'), (238, 236, 72, 'Carpark Block')]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FRAME}" fill-opacity="0.10" stroke="{FRAME}" '
                 f'stroke-width="1.6"/>')
        b.append(f'<rect x="{cx - 9}" y="{cy - 9}" width="18" height="18" rx="4" fill="{INK}"/>')
        b.append(_text(cx, cy + 26, name, size=11.5, fill=INK, weight='600'))
    b.append(f'<path d="M100 104 a9 9 0 1 1 18 0 c0 8 -9 16 -9 16 s-9 -8 -9 -16 z" fill="{INK}"/>')
    b.append(f'<circle cx="109" cy="104" r="3.2" fill="#FFFFFF"/>')
    # legend rows: one per thing drawn on the map
    rows = [
        (f'<path d="M479 70 a9 9 0 1 1 18 0 c0 8 -9 16 -9 16 s-9 -8 -9 -16 z" fill="{INK}"/>'
         f'<circle cx="488" cy="70" r="3.2" fill="#FFFFFF"/>',
         'Site pin', 'shows where the site is;', 'restricts nothing'),
        ('<path d="M470 136 h36" stroke="#616794" stroke-width="2" stroke-dasharray="7 5"/>',
         'Site boundary', 'shows the site&rsquo;s area;', 'restricts nothing'),
        (f'<rect x="479" y="185" width="18" height="18" rx="4" fill="{INK}"/>',
         'Building pin', 'shows where the building is;', 'the centre of its geofence'),
        (f'<circle cx="488" cy="252" r="16" fill="{FRAME}" fill-opacity="0.10" stroke="{FRAME}" stroke-width="1.6"/>',
         'Building geofence', 'checked for app unlocks', 'while Geofencing is on'),
    ]
    for k, (icon, name, line1, line2) in enumerate(rows):
        y = 74 + k * 58
        b.append(icon)
        b.append(_text(520, y - 6, name, size=13, fill=INK, weight='600', anchor='start'))
        b.append(_text(520, y + 12, line1, size=12, fill=MUTED, anchor='start'))
        b.append(_text(520, y + 28, line2, size=12, fill=MUTED, anchor='start'))
    fig2 = _svg(720, 320, 'The KL HQ site map: the site pin and dashed boundary only show where the site is, '
                'while each building — Tower A, Tower B and Carpark Block — has a pin at the centre of its own '
                'geofence circle, which is checked for app unlocks', ''.join(b))

    return [
        (fig1, 'A site contains buildings and a building contains floors. A floor plan shows where each door '
               'on the floor is; an emergency exit is green.'),
        (fig2, 'On the KL HQ map, the site pin and boundary only show where the site is. Each building has its '
               'own geofence, which is checked for app unlocks.'),
    ]


# ---------------------------------------------------------------- Roll Call

def roll_call_figures():
    # Figure 1 — who is on the KL HQ Fire Drill roll call (Start Time 24 hours
    # ago, Entrance Doors include Main Lobby Entrance, Exit Door Loading Bay
    # Door). Priya Sharma is a temp key holder in the demo: in at Main Lobby
    # Entrance 8:40 AM, out at its exit reader 9:30 AM on 19 May 2026.
    b = []
    x0, x1 = 210, 560
    b.append(f'<rect x="{x0}" y="56" width="{x1 - x0}" height="176" rx="8" fill="{GREY_FILL}"/>')
    b.append(_head(x0, 34, 'COUNTING STARTS'))
    b.append(_text(x0, 50, '24 hours earlier', size=11.5, fill=MUTED))
    b.append(_head(x1, 34, 'ROLL CALL STARTS'))
    b.append(_text(x1, 50, '19 May, 11:48 AM', size=11.5, fill=MUTED))
    for x in (x0, x1):
        b.append(f'<path d="M{x} 56 V232" stroke="{FRAME}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    # Ali: in at an Entrance Door inside the window, has not left
    b.append(_person(58, 92))
    b.append(_text(58, 140, 'Ali Rahman', size=12.5, fill=INK, weight='600'))
    b.append(f'<path d="M100 110 H{x1}" stroke="{ARROW}" stroke-width="3"/>')
    b.append(f'<circle cx="330" cy="110" r="7" fill="{INK}"/>')
    b.append(_text(330, 96, 'In at Main Lobby Entrance', size=11.5))
    b.append(f'<path d="M{x1 + 40} 110 l7 8 l14 -16" fill="none" stroke="{GREEN}" stroke-width="3" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(_text(x1 + 50, 140, 'On the roll call', size=12, fill=GREEN, weight='600'))
    # Priya: in, then out at the door's exit reader
    b.append(_person(58, 172, filled=False))
    b.append(_text(58, 220, 'Priya Sharma', size=12.5, fill=INK, weight='600'))
    b.append(f'<path d="M100 190 H430" stroke="{ARROW}" stroke-width="3"/>')
    b.append(f'<circle cx="290" cy="190" r="7" fill="{INK}"/>')
    b.append(_text(290, 176, 'In at Main Lobby Entrance', size=11.5))
    b.append(f'<circle cx="430" cy="190" r="7" fill="none" stroke="{INK}" stroke-width="2"/>')
    b.append(_text(430, 214, 'Out at Main Lobby Entrance (exit reader)', size=11.5))
    mx = x1 + 51
    b.append(f'<path d="M{mx - 9} 181 l18 18 M{mx + 9} 181 l-18 18" stroke="{RED}" stroke-width="3" '
             f'stroke-linecap="round"/>')
    b.append(_text(mx, 222, 'Not on it', size=12, fill=RED, weight='600'))
    fig1 = _svg(720, 250, 'Ali came in at Main Lobby Entrance after counting starts and has not left, so he is '
                'on the roll call; Priya Sharma came in and went out again, so she is not', ''.join(b))

    # Figure 2 — the KL HQ Fire Drill template's doors: Ali comes in at Main
    # Lobby Entrance (an Entrance Door) and is Unknown; he presents his
    # credential at Loading Bay Door (the Exit Door) on the way to the
    # assembly point and becomes Safe.
    AMBER = '#B45309'
    b = []
    b.append(_head(290, 34, 'KL HQ'))
    b.append(_head(655, 34, 'SAFE'))
    b.append(f'<rect x="130" y="50" width="320" height="280" rx="8" fill="{GREY_FILL}" stroke="{FRAME}" stroke-width="1.6"/>')
    b.append(f'<rect x="610" y="50" width="90" height="280" rx="10" fill="{GREEN_FILL}" stroke="{GREEN}" stroke-width="1.6"/>')
    # In at the Entrance Door.
    b.append(_text(64, 126, 'Main Lobby', size=12, fill=INK, weight='600'))
    b.append(_text(64, 141, 'Entrance', size=12, fill=INK, weight='600'))
    b.append(_arrow(16, 170, 128))
    b.append(_head(64, 200, 'ENTRANCE'))
    b.append(_head(64, 215, 'DOOR'))
    b.append(f'<rect x="120" y="136" width="20" height="68" rx="3" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    # Ali inside, Unknown, with three ways out to Safe.
    b.append(_person(205, 150))
    b.append(_text(205, 198, 'Ali Rahman', size=12.5, fill=INK, weight='600'))
    b.append(_text(205, 215, 'Unknown', size=12, fill=AMBER, weight='600'))
    ox, oy = 236, 165
    b.append(f'<path d="M{ox} {oy} L440 90" stroke="{ARROW}" stroke-width="3"/>')
    for y in (190, 290):
        b.append(f'<path d="M{ox} {oy} L450 {y}" stroke="{ARROW}" stroke-width="3" stroke-dasharray="7 5"/>')
    # 1 — through the Exit Door (solid).
    b.append(f'<rect x="440" y="56" width="20" height="68" rx="3" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    b.append(_arrow(462, 90, 608))
    # 2, 3 — not through a door (dashed).
    for y in (190, 290):
        b.append(f'<path d="M450 {y} H586" stroke="{ARROW}" stroke-width="3" stroke-dasharray="7 5"/>')
        b.append(f'<path d="M584 {y - 10} L606 {y} L584 {y + 10} Z" fill="{ARROW}"/>')
    for y, head, sub in ((90, 'Loading Bay Door', 'EXIT DOOR'),
                         (190, 'Sentritec Pass', 'taps I&#8217;m safe'),
                         (290, 'An admin', 'clicks Mark Safe')):
        b.append(_text(530, y - 26, head, size=12.5, fill=INK, weight='600'))
        if sub == 'EXIT DOOR':
            b.append(_head(530, y + 28, sub))
        else:
            b.append(_text(530, y - 11, sub, size=11.5, fill=MUTED))
    b.append(_person(655, 150))
    b.append(_text(655, 198, 'Ali Rahman', size=12.5, fill=INK, weight='600'))
    b.append(_text(655, 215, 'Safe', size=12, fill=GREEN, weight='600'))
    fig2 = _svg(720, 344, 'Ali comes in at Main Lobby Entrance, an Entrance Door, and is Unknown. He becomes Safe when '
                'he presents his credential at Loading Bay Door, the Exit Door, when he taps I am safe in Sentritec '
                'Pass, or when an admin clicks Mark Safe', ''.join(b))

    return [
        (fig1, 'KL HQ Fire Drill counts everyone who came in at an Entrance Door after counting starts and has '
               'not left. Ali is on the roll call; Priya Sharma, who went out again, is not.'),
        (fig2, 'The KL HQ Fire Drill template&rsquo;s doors. Ali comes in at Main Lobby Entrance and is Unknown. '
               'He becomes Safe in one of three ways: at Loading Bay Door, in Sentritec Pass, or by an admin.'),
    ]
