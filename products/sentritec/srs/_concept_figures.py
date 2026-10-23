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

