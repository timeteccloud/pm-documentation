#!/usr/bin/env python3
"""Sentritec SRS template — one page per functional requirement, each with its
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
# CONVENTIONS
#   * One FR per feature or behaviour. Each FR carries its own screens,
#     data model and business rules — a developer reads one block and has
#     everything for that requirement. A flow diagram only where the flow
#     branches or changes state; a straight line of boxes repeats the
#     steps table and is dropped (svg=None).
#   * FR IDs: FR-01, FR-02 … Rule IDs are numbered automatically: BR-01, BR-02 …
#   * Plain product language. A few technical words are fine (filter, pop-up,
#     tooltip, scope) — put them in the GLOSSARY.
#   * 1.1 Purpose starts "This document specifies ..." — what the document covers.
#     3.1 Purpose starts "To ..." — what the module is for. One sentence each.
#   * Anything not yet decided is written as ordinary prose, naming what is
#     undecided and who decides it. There is no highlight or badge for it.
#   * Write behaviour, not implementation. No file paths, no URLs, no code names.
#   * Data model: fill it whenever the module owns records — field names, types,
#     required, defaults, allowed values and derived values are not in the
#     requirement table, and they outlive the screens. Skip it for a read-only
#     module that owns nothing (set DATA_MODEL[...] = [] and the section drops out).
#   * Business rules: write one only when it is NOT already an alternate path.
#     Worth a rule: something spanning several requirements ('a scope choice is
#     never remembered'), a limit or constant (60-second held-open, six rows), a
#     derived value ('Online = total minus offline minus degraded'), or an open
#     decision, stated plainly. A rule that repeats an alternate path is two
#     things to keep in step — drop it.
#
# ACCURACY — is it true? These catch the errors that matter; a wrong fact
# survives every style check below.
#   * VERIFY FIRST. Before writing a sentence about behaviour, find the line
#     of code that makes it true. Column lists, field names, button labels,
#     defaults, guard conditions, what a derived value reads. If you cannot
#     point at it, do not write it — and if you are editing, verify before
#     changing the words, not after. This rule catches more real errors than
#     every style rule combined: a search box the page never renders, a field
#     named for what it is not, a status derived from the wrong column all
#     read perfectly and were all wrong. (Flow C has no code yet — there the
#     source is the agreed design, and the document is checked against the
#     build later.)
#   * TESTABLE. Every requirement must be checkable by someone who can only
#     use the product — they read the sentence, do it, and can say pass or
#     fail without asking the author. Name the trigger, the observable
#     result and the boundary: 'the list opens once three letters are typed',
#     never 'the list opens when enough is typed'. A requirement no one can
#     fail is not a requirement; move it to the overview or delete it.
#     'The system handles this well' and 'performance is acceptable' are the
#     shape to avoid, whatever words they use.
#   * PRECISE, NOT MERELY CORRECT. Say which, how many, and from where.
#     'six events', not 'a few'; 'the Admins tab', not 'the page'; 'replaces
#     the recorded send time', not 'updates the record'. Where a value is
#     derived, name its inputs. Where behaviour differs by case, name the
#     cases — a sentence true of every case but useful for none is worse
#     than two sentences that split them.
#   * NO AMBIGUITY. Every pronoun resolves to exactly one noun, and every
#     reference names what it points at. 'both tabs' (which two?), 'each one'
#     (roles or tabs?), 'leaves them able to sign in' (the admin or the user?)
#     all failed review. Test: cover everything before the sentence — can it
#     still be read only one way? If not, name the thing instead of pointing
#     at it. A sentence fragment that relies on a column header to supply its
#     verb ('This page at all only if ...') fails the same test.
#   * ONE NAME PER THING, ONE PHRASING PER FACT. A thing keeps the same name
#     everywhere: the UI column is Status, so the SRS never says 'account
#     state'. An action keeps one verb: never 'narrows' here and 'filters'
#     there. A relationship keeps one word: not 'carries' in one row and
#     'lives on' in the next. And a document must agree with its own
#     declarations — seven FR claims opened 'An admin can ...' while every
#     one declared actor='Full Access Admin'. Before adding a term, grep the
#     document for the thing it names.
#   * Say the whole fact, not a gesture at it. A verb that takes a recipient
#     needs one: 'grant portal access TO AN EXISTING USER', never 'grant and
#     remove portal access'. Name the actor, the object and the recipient.
#   * Attach a fact to the thing that owns it. Permissions belong to the ROLE,
#     not to the admin who holds it: 'which modules each role can access',
#     never 'which modules each admin can access'. Check the data model before
#     writing a sentence about who has what.
#   * BEFORE inventing a phrase, search the document for the fact. If an FR,
#     glossary entry, business rule or data-model row already states it, reuse
#     that wording verbatim. New wording for an old fact is how a document comes
#     to disagree with itself.
#
# CLARITY — can the reader follow it on one pass?
#   * One idea per sentence. If a sentence needs a second read, rewrite it —
#     don't polish it.
#   * Concrete subject + active verb. 'The admin picks a site', never 'a site
#     may be selected'. Name the actor (admin, user, system, directory).
#   * Name what the reader can see. 'the records in this module', not 'the
#     records kept here'; 'the user groups that decide which doors each person
#     can open', not 'the groups that carry their access'. If a phrase is a
#     metaphor (carry, hold, live, drive), replace it with the literal action.
#   * Do not assume the reader knows a term introduced later. Name a tab, column
#     or control the first time it appears ('the Admins and Roles & Permissions
#     tabs', not 'both tabs'), and never let 'each one' or 'it' point back past
#     an intervening noun.
#   * A heading must survive being read alone. 'Who gets access?' is ambiguous
#     where another SRS answers a different access question — 'Who gets door
#     access?' is not.
#   * Three or more actions in one sentence -> a bullet list, one action per
#     bullet ('Adds people; enrols credentials; sends invitations' becomes
#     three bullets).
#   * At most two sentences per purpose or perspective paragraph. Cut the
#     second sentence if the first already says it.
#   * Delete rather than explain. A sentence that restates the heading, the
#     table beside it, or another section is a maintenance burden — remove it.
#   * Read the sentence aloud. If you would not say it to a colleague at the
#     next desk, it does not go in the document.
#
# STYLE — the house register. Several of these are enforced by the style
# gate (docs/srs/_srs_style.py) and will fail the build, not just review.
#   * Formal register, plain words. 'are removed with them', not 'go with
#     them'; 'remains Enabled', not 'stays enabled'; 'determines', not 'only
#     decides'. Formal never means complicated — prefer the short common word
#     and keep the sentence sayable.
#     Formal does NOT mean Latinate. 'grants', not 'confers'; 'cannot be
#     changed', not 'immutable'. If a word would make a reader reach for a
#     dictionary, it fails this rule — reaching for a fancier synonym is the
#     most common way this rule gets broken.
#   * Delete filler rather than balancing a sentence with it. 'remove it again'
#     (the 'again' adds nothing), 'and no more', 'actually', 'straight to'.
#     Rhythm is not a reason to keep a word in a spec.
#   * No double negatives, no nominalisations ('the selection of a site' ->
#     'choosing a site'), no forward references ('as described below').
#   * UI verbs, fixed: clicks (labelled controls), selects / deselects
#     (options, rows), checks / unchecks (checkboxes), toggles (switches).
#     Banned: picks, ticks, chooses, reads, badges, stamped, withdraw
#     (use revoke), set up (use sign in).
#   * Examples use ONE persona across every SRS: Ali Rahman, a user in the Finance
#     group. Short and memorable; do not invent other example names.
#
# COMPREHENSION — the sections above work sentence by sentence. These work
# on the document as a whole: a page where every sentence passes can still
# leave the reader none the wiser.
#   * Lead with the rule, follow with the exception. 'An admin holds exactly
#     one role' comes before 'an admin with none set is treated as Full
#     Access'. A reader who stops after the first sentence must still be
#     right, not misled.
#   * Say what a thing IS before what it does. A term's first appearance
#     defines it; every later appearance may assume it. If the definition
#     has to come later, the term was introduced too early.
#   * A glossary entry defines a THING, in the shape 'A <category> that
#     <what sets it apart>.' plus at most one more sentence carrying the
#     fact that stops a misreading: 'Admin — A user who operates the portal.
#     Every admin is also a user in Users.' Not behaviour (that is an FR),
#     not a constraint (that is a business rule), not a value of a field.
#     The values of an enum go in ONE business rule as a per-value list —
#     'Full Access' and 'Partial' as separate glossary entries is the
#     mistake this rule prevents, and the giveaway is a definition that
#     reads as a condition ('Every module is enabled') rather than a noun.
#   * Every term the reader cannot infer gets a glossary entry — not just
#     the ones that felt technical while writing. The test is whether a new
#     user admin on their first day would know it, not whether the author
#     does.
#   * Where two things are easily confused, show the contrast, not just the
#     definitions. Portal access and door access needed 'revoking one leaves
#     the other untouched' in BOTH directions before the difference landed.
#     Define them apart, then state what each does NOT affect.
#   * One concrete example beats a second abstract sentence. 'Ali is a user
#     in Finance, which opens doors for him, and an admin holding Full
#     Access Admin, which lets him operate the portal' teaches more than any
#     restatement of the rule. Use the example when the rule has a part the
#     reader will get wrong.
#   * Answer 'so what' for any state or rule the reader must act on. A status
#     value needs its consequence ('Pending - invited, cannot sign in yet'),
#     not only its cause. A rule a reader cannot act on is a fact, and facts
#     belong in the data model.
#   * Numbers and limits get their unit and their boundary. 'six events',
#     'at least three letters', 'past its 60-second limit' - never 'a few',
#     'several', 'too long'.
#   * Prefer the reader's question as the shape of the answer. The reader
#     asks 'who can see this page?' - so answer with the actor first, not
#     with the permission model that happens to implement it.
#   * Read it as someone who has never seen the screen. The rules above catch
#     bad sentences; this catches a correct document that assumes what it
#     never told you. If a sentence only makes sense because you already know
#     the product, it fails.
#
# THE FR-01 STANDARD — the Users SRS's FR-01 (View user list) is the worked
# reference for tone and structure. Every FR must match it:
#   * claim: actor-led ('The admin can ...'), inventories exactly what is on
#     screen, in on-screen order, including row actions. Nothing the screen
#     does not show.
#   * steps: actions only, one verb each, as few as the flow allows (a
#     view-only FR needs ~3). What a screen or dialog CONTAINS belongs in the
#     claim or a screenshot, never in a step. Cross-reference other FRs
#     ('(FR-05)') instead of re-describing them. An optional step starts
#     'Admin may ...' — never '(optional)'. Do not narrate feedback the UI
#     gives afterwards (toast text, counts reported); state the action and
#     the resulting state only.
#   * point form wherever three or more items line up: a trigger with several
#     entry points becomes a <ul>, each entry with a small screenshot and the
#     control marked in a red box; an FR with two distinct flows becomes two
#     bold UPPERCASE headings, each with its own numbered <ol> and no outer
#     numbering.
#   * screens in ONE place per FR: when an FR has more than one screenshot,
#     group them into a single carousel (one frame with arrows and dots)
#     rather than stacked figures, so the reader scrolls one block.
#   * post: the new state in one factual sentence; a view-only FR uses '&mdash;'.
#   * alt vs rules — the one that gets confused. An ALT belongs to this FR
#     and answers 'what does the user see when this flow goes differently?'
#     A RULE is module-wide and answers 'what is always true?'. The test:
#     could the sentence appear under a second FR? If yes it is a rule.
#     They pair legitimately — the rule states the law, the alt shows the
#     symptom on screen ('an end date is required' is the rule; 'the field
#     is outlined in red' is the alt). They are duplication when the alt
#     restates the rule and adds nothing the reader can see: delete the
#     alt, keep the rule, and reference it ('See BR-NN') if the FR needs
#     to point at it.
#   * alt: only behaviours that exist in the running code, each pointing at
#     its evidence — link figures ('refer to <a href="#fig-N">Figure N</a>')
#     and drop trailing justification clauses. An alternate path is a
#     DEVIATION from the main flow; the normal first-run state (an empty
#     list the flow fills) is not one. Keep condition phrasing consistent
#     across FRs ('The user is a SCIM record →').
#   * rules: a constraint, default, precedence or derivation that holds
#     across the module, named for what it governs. A status/enum gets ONE
#     rule named by the field ('Door access'),
#     written as a per-value bullet list: '<b>Value</b> — cause; effect at the
#     door.' No meta-lines ('checked top to bottom') once the list is clear.
#     Link rule references ('See <a href="#br-NN">BR-NN</a>').
#   * vocabulary: every term matches the UI letter for letter (column
#     headers, button labels, section names). A term the reader may not know
#     gets a glossary entry; the document never invents a synonym.
#   * verification: every claim is checked against the running code before it
#     is written — column lists, field names, guard conditions, links.
# ----------------------------------------------------------------------------

MODULE = 'Doors & Access Levels'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST051026-4 - Sentritec One - (Doors &amp; Access Levels) SRS'
DOC_TITLE_PLAIN = 'ST051026-4 - Sentritec One - (Doors & Access Levels) SRS'
from _last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = 'Prepared (by Siti Aisyah) 05/10/2026; Last Updated ' + LAST_UPDATED

B = '→'
KIV = lambda t: t

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Doors / Access Levels module of Sentritec One, where the admin manages and unlocks doors and '
           'sets which users may open them. The admin also prepares lockdowns, which list the doors to lock during an incident.')
SCOPE = [
    '<b>Doors:</b> the Doors tab and a door’s own page; adding, editing and deleting a door; unlocking doors from the portal.',
    '<b>Access levels:</b> the Access Levels tab and creating an access level.',
    '<b>Lockdowns:</b> the Lockdowns tab; creating, editing, duplicating and deleting a lockdown scenario; activating and releasing a lockdown.',
    '<b>Not covered:</b> door schedules, door exceptions and access exceptions, specified in the Schedules SRS; readers, registered in Devices.',
]
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. On the Doors / '
               'Access Levels page, the admin manages the doors, the access levels that determine which users may open them, and the '
               'lockdown scenarios prepared for an incident.')
OVERVIEW_SHOT = None
from _concept_figures import doors_figures
CONCEPT_FIGURES = doors_figures()
ROLES = [
    ('Admin with Doors access', 'Views the doors, adds, edits and deletes a door, and sets its schedule, override and access methods.'),
    ('Admin with Remote Unlock', 'Unlocks one door, or every online door, from the portal. The permission is marked amber in the role editor.'),
    ('Admin with Access Levels access', 'Views the access levels and creates one.'),
    ('Admin with Lockdowns access', 'Creates, edits, duplicates and deletes lockdown scenarios.'),
    ('Admin with Activate / Release Lockdown', 'Activates and releases a lockdown. The permission is marked amber in the role editor.'),
]
CONSTRAINTS = [
    'The module runs on the web portal. It is not available in the Sentritec Pass app.',
    'The role editor grants the five features above separately, under the Doors / Access Levels module. In this '
    'release the page does not check them: every admin who can open the page can use every action on it.',
    'A door belongs to at most one floor, which belongs to one building, which belongs to one site. A door with no '
    'floor is unassigned, and the Doors tab does not list it.',
    'Phase 1 ships three device types: Access Core, Access Core Pro and Face Core. The device type determines which '
    'credentials the door accepts.',
    'A door has no open or closed sensor in this release. The portal reports whether a door is locked, not whether '
    'it is standing open; Door Status on a door’s page always shows Closed.',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_QUESTION = 'Who can open which door, and what happens in an incident?'
MODULE_INTRO = (
    '<p class="body">The page has three tabs, each managing one thing:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li>a <b>door</b> is one entry point and the reader that controls it;</li>'
    '<li>an <b>access level</b> is a set of doors and the times its user groups may open them;</li>'
    '<li>a <b>lockdown scenario</b> is a list of doors prepared in advance, so that locking them in an incident is one action.</li>'
    '</ul>'
    '<p class="body" style="margin-top:10px">Ali Rahman, a user in the Finance group, opens the Finance &amp; Legal '
    'Floor door because the Finance group is assigned the Finance &amp; Legal Floor access level. Whether the door accepts '
    'his card at 7 PM also depends on the door’s schedule, specified in the Schedules SRS.</p>'
)
MODULE_PURPOSE = ('To give the admin one place to manage every door, set which users may open it, and prepare '  # srs-style: ok — "decide" is not "decides"
                  'the lockdowns that lock it.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('Admin with Doors access', 'View', 'The door list, a door’s own page, its schedule, recent events and access levels.'),
    ('Admin with Doors access', 'Create / edit / delete', 'Doors, a door’s schedule and exceptions, its override and its access methods.'),
    ('Admin with Remote Unlock', 'Unlock', 'One door for five seconds, or every online door for a selected period.'),
    ('Admin with Access Levels access', 'View / create', 'Access levels.'),
    ('Admin with Lockdowns access', 'Create / edit / duplicate / delete', 'Lockdown scenarios.'),
    ('Admin with Activate / Release Lockdown', 'Activate / release', 'A lockdown.'),
]

# ---------------------------------------------------------------- diagrams, one per FR
figures = [dict(id=f'fr{i}', svg=None) for i in range(1, 17)]

# FR-07 / FR-08: the two unlock routes and what ends each one.
f = Flow(['One door', 'Every door'], 4)
f.n('o_click', 0, 0, ['Lock icon clicked'], 'start')
f.n('o_cfr', 1, 0, ['Remote Unlock', 'confirmed'], 'alt')
f.n('o_open', 2, 0, ['Door unlocks', 'for 5 seconds'], 'system')
f.n('o_end', 3, 0, ['Returns to its', 'door schedule'], 'ok')
f.n('a_click', 0, 1, ['Unlock all doors', 'clicked'], 'start')
f.n('a_cfr', 1, 1, ['Period selected', 'and confirmed'], 'alt')
f.n('a_open', 2, 1, ['Every online door', 'unlocks'], 'system')
f.n('a_end', 3, 1, ['Period ends, or', 'Revert clicked'], 'ok')
f.e('o_click', 'o_cfr'); f.e('o_cfr', 'o_open'); f.e('o_open', 'o_end')
f.e('a_click', 'a_cfr'); f.e('a_cfr', 'a_open'); f.e('a_open', 'a_end')
figures[6] = dict(id='fr7', svg=f.render('Unlocking one door lasts five seconds; unlocking every online door lasts the selected period, or until Revert is clicked.'))

# FR-15: a lockdown scenario's two states.
f = Flow(['Lockdowns tab', 'Header bar'], 4)
f.n('idle', 0, 0, ['Scenario saved', 'not active'], 'start')
f.n('act', 1, 0, ['Activate', 'confirmed'], 'alt')
f.n('on', 2, 1, ['LOCKDOWN shown', 'header turns red'], 'system')
f.n('rel', 3, 0, ['Release', 'confirmed'], 'alt')
f.e('idle', 'act'); f.e('act', 'on'); f.e('on', 'rel')
f.e('rel', 'idle', 'back to not active', kind='ghost')
figures[14] = dict(id='fr15', svg=f.render('A lockdown scenario is either active or not. Activating it turns the header bar red until it is released.'))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View doors',
    claim='The admin can see every placed door in one list, each with its name, Online or Offline, its lock state and the credentials its reader accepts. The selected door’s location, reader, device type, schedule and access levels are shown in a panel beside the list.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin clicks <b>Doors / Access Levels</b> in the sidebar. The page, headed <b>Access Control</b>, opens on the <b>Doors</b> tab.',
    pre=['The admin is signed in and their role allows Doors / Access Levels.'],
    steps=['Admin opens Doors / Access Levels.',
           'Admin clicks a door in the list. Its details are shown in the panel beside the list.',
           'Admin clicks the selected door again, or its name, to open the door’s own page (FR-03).'],
    post='&mdash;',
    alt=[f'A door has no floor {B} the list does not show it.',
         f'The reader is offline {B} the row shows <b>Offline | &mdash;</b>, and the door cannot be unlocked (FR-07).',
         f'The door has a door schedule {B} the row shows a calendar icon with the tooltip <b>Has door schedule</b>.']),

 'fr2': dict(fid='FR-02', name='Search and filter doors',
    claim='The admin can narrow the door list by typing in the search box, or by filtering on Site, Building / Floor and Door Type.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin types in <b>Search doors&hellip;</b>, or clicks the filter icon beside it.',
    pre=['The admin is on the Doors tab.'],
    steps=['Admin types in <b>Search doors&hellip;</b>. The list is filtered as each letter is typed.',
           'Admin may click the filter icon and select one or more <b>Site</b> and <b>Building / Floor</b> values, and a <b>Door Type</b>.',
           'Admin may click <b>Clear all</b> to remove every filter.'],
    post='&mdash;',
    alt=[f'Nothing matches the search {B} the list shows <b>No doors match your search.</b>',
         f'The filters alone exclude every door {B} the list shows <b>No doors registered yet.</b>',
         f'The Site filter changes {B} any floor outside the selected sites is removed from the Building / Floor filter.']),

 'fr3': dict(fid='FR-03', name='View door details',
    claim='The admin can open one door to see its reader tiles, the Door Details card (location, auto-lock delay and access levels), its current schedule, its door status and its recent events.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin clicks a door’s name on the Doors tab, or clicks a door that is already selected.',
    pre=['The door exists.'],
    steps=['Admin opens the door. The <b>Overview</b> tab opens first.',
           'Admin may select a period, a user or an event type above <b>Recent Events</b>.',
           'Admin clicks the back arrow to return to the Doors tab.'],
    post='&mdash;',
    alt=[f'The door is an In / Out door {B} two reader tiles are shown, <b>Entry Reader</b> marked IN and <b>Exit Reader</b> marked OUT.',
         f'The door has no door schedule {B} Current Schedule shows <b>Access Controlled indefinitely</b>.',
         f'No access level includes the door {B} the Access Levels section shows <b>Not referenced by any access level.</b>',
         f'The door has more than 12 events in the period {B} a <b>View all N events</b> link is shown under the cards.'],
    err=[f'The door does not exist {B} the page shows <b>Door not found.</b> and a <b>Back to Doors</b> button.']),

 'fr4': dict(fid='FR-04', name='Set a door’s schedule and exceptions',
    claim='The admin can see a door’s week on its Schedule tab, with its door schedule, its door exceptions and a week calendar, and change which schedule and which exceptions apply to it.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin selects the <b>Schedule</b> tab on a door’s page.',
    pre=['The admin is on the door’s page.'],
    steps=['Admin selects the <b>Schedule</b> tab.',
           'Admin may click the edit icon on <b>Door Schedule</b>, select a <b>Schedule</b> or <b>None</b>, and click <b>Save</b>.',
           'Admin may click the edit icon on <b>Door Exception Calendars</b>, check the exceptions that apply, and click <b>Save</b>.',
           'Admin may move the calendar a week back or forward, or click <b>Today</b>.'],
    post='The door uses the selected door schedule and door exceptions.',
    alt=[f'The door has no schedule {B} the Door Schedule card shows <b>No schedule bound to this door.</b>',
         f'The door has no exception {B} the Door Exception Calendars card shows <b>No exception calendars assigned</b>.',
         f'Admin clicks <b>New schedule</b> or <b>New exception</b> in either dialog {B} the dialog for creating one opens; it is specified in the Schedules SRS.']),

 'fr5': dict(fid='FR-05', name='Add a door',
    claim='The admin can add a door by selecting its type, naming it, selecting the reader that controls it and the floor it is on, and optionally adding a photo, an auto-lock delay and access levels.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin clicks <b>New Door</b> on the Doors tab.',
    pre=['At least one reader is registered and not assigned to a door.'],
    steps=['Admin clicks <b>New Door</b>.',
           'Admin selects <b>Standard Door</b> or <b>In / Out Door</b>.',
           'Admin types the <b>Name</b>, and may click the door thumbnail to upload a photo.',
           'Admin selects the <b>Device/Reader</b>, or for an In / Out door the <b>Entry Reader (In)</b> and <b>Exit Reader (Out)</b>.',
           'Admin may change the <b>Auto-lock delay</b>.',
           'Admin selects the <b>Site</b>, then the <b>Building / Floor</b>.',
           'Admin may check access levels under <b>Assign Access Level</b>.',
           'Admin clicks <b>Create</b>.'],
    post='The door is listed on the Doors tab, on the floor selected for it.',
    alt=[f'No site is selected yet {B} <b>Building / Floor</b> is disabled.',
         f'Admin clicks <b>Cancel</b> {B} nothing is created.'],
    err=[f'A required field is empty {B} it is outlined in red and the door is not created.',
         f'No reader is free {B} the reader list shows <b>No unassigned readers. Claim one in the Device module first.</b>']),

 'fr6': dict(fid='FR-06', name='Edit / delete a door',
    claim='The admin can rename a door, change its photo, reader, auto-lock delay, location and access levels, mark it as an emergency exit, or delete it.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin clicks the edit or the delete icon on the <b>Door Details</b> card of a door’s page.',
    pre=['The door exists.'],
    steps='<b>EDIT DOOR</b><ol>'
          '<li>Admin clicks the edit icon on <b>Door Details</b>. <b>Edit door</b> opens with the door’s details.</li>'
          '<li>Admin changes any field except the door type (FR-05).</li>'
          '<li>Admin may check <b>Emergency exit</b>. The door is then shown as a green pin on its floor plan in Sites.</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE DOOR</b><ol>'
          '<li>Admin clicks the delete icon on <b>Door Details</b>.</li>'
          '<li>Admin clicks <b>Delete</b> in the <b>Delete door?</b> confirmation. The Doors tab opens.</li>'
          '</ol>',
    post='<ul><li><b>Edit</b> &mdash; the door has the new details.</li>'
         '<li><b>Delete</b> &mdash; the door no longer exists, and no credential opens it.</li></ul>',
    alt=[f'Admin clicks <b>Cancel</b> in either dialog {B} nothing changes.'],
    err=[f'A required field is empty {B} it is outlined in red and nothing is saved.']),

 'fr7': dict(fid='FR-07', name='Unlock one door',
    claim='The admin can unlock one door from the portal for five seconds, after which it returns to its door schedule.',
    actor='Admin with Remote Unlock',
    surface='Web',
    trigger='The admin clicks the lock icon in the panel beside the door list, or the red lock button under <b>Door Status</b> on the door’s page.',
    pre=['The door’s reader is online.'],
    steps=['Admin clicks the lock icon in the panel beside the door list.',
           'Admin clicks <b>Unlock for 5s</b> in the <b>Remote Unlock</b> confirmation.'],
    post='The door is unlocked for five seconds and then returns to its door schedule.',
    alt=[f'Admin clicks the red lock button on the door’s page {B} the door unlocks at once, with no confirmation.',
         f'The door is unlocking {B} in the panel, a countdown replaces the lock icon, with the tooltip <b>Reverts in Ns</b>. On the door’s page, a green ring circles the red lock button, with the tooltip <b>Unlocked &mdash; auto-relocking</b>.',
         f'Admin clicks <b>Cancel</b> {B} the door is not unlocked.'],
    err=[f'The reader is offline {B} the lock icon in the panel is disabled, with the tooltip <b>Offline &mdash; cannot unlock</b>, and the red lock button on the door’s page is disabled.']),

 'fr8': dict(fid='FR-08', name='Unlock every door',
    claim='The admin can unlock every online door at once for a selected period, or until Revert is clicked. The confirmation points to a door exception, specified in the Schedules SRS, for a longer or planned unlock.',
    actor='Admin with Remote Unlock',
    surface='Web',
    trigger='The admin clicks the <b>Unlock all doors</b> icon beside the search box on the Doors tab.',
    pre=['At least one placed door’s reader is online.'],
    steps=['Admin clicks <b>Unlock all doors</b>.',
           'Admin selects the period under <b>Unlocked for</b>. It starts at <b>5 minutes</b>.',
           'Admin clicks <b>Unlock</b> in the <b>Unlock all doors?</b> confirmation.'],
    post='Every online door is unlocked, and the header bar turns green with <b>ALL DOORS UNLOCKED</b>, the time left as <b>reverts in &hellip;</b>, and a <b>Revert</b> link.',
    alt=[f'<b>Indefinitely</b> is selected {B} the header shows <b>until reverted</b>, and the doors remain unlocked until <b>Revert</b> is clicked.',
         f'Admin clicks <b>Revert</b> in the header {B} the doors lock at once, with no confirmation.'],
    err=[f'No placed door is online {B} <b>Unlock all doors</b> is disabled.']),

 'fr9': dict(fid='FR-09', name='Override a door’s schedule',
    claim='The admin can set one door to Unlocked, Locked or Access Controlled for a selected time, in place of its door schedule, and cancel the override early.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin clicks <b>Override</b> under <b>Current Schedule</b> on the door’s page.',
    pre=['The admin is on the door’s page.'],
    steps=['Admin clicks <b>Override</b>.',
           'Admin selects the state and the time, e.g. <b>Unlocked</b> for <b>30 minutes</b>.',
           'Admin clicks <b>Override</b> in the <b>Override Door Schedule</b> dialog.'],
    post='The card shows <b>Active Override</b>, the state, and the time left as <b>Ends in &hellip;</b>; when the time ends the door returns to its door schedule.',
    alt=[f'Admin clicks <b>Cancel override</b> {B} the override ends at once, with no confirmation.',
         f'Admin clicks <b>Cancel</b> in the dialog {B} no override is set.']),

 'fr10': dict(fid='FR-10', name='Set a door’s access methods',
    claim='The admin can toggle Bluetooth Unlock and Remote Unlock for one door, and set how a phone triggers a Bluetooth unlock.',
    actor='Admin with Doors access',
    surface='Web',
    trigger='The admin clicks the <b>Access methods</b> icon at the top of the door’s page.',
    pre=['The admin is on the door’s page.'],
    steps=['Admin clicks <b>Access methods</b>. A panel opens on the right.',
           'Admin toggles <b>Bluetooth Unlock</b> or <b>Remote Unlock</b>.',
           'Admin may select the <b>Trigger</b>, and for <b>Approach</b> the <b>Proximity</b>.',
           'Admin clicks <b>Save changes</b>.'],
    post='The door uses the new access methods.',
    alt=[f'A method is turned off in Global settings or for the door’s site {B} its switch is disabled and amber text names where to turn it on.',
         f'Nothing has changed {B} <b>Discard</b> and <b>Save changes</b> are disabled.']),

 'fr11': dict(fid='FR-11', name='View access levels',
    claim='The admin can see every access level in one table, with its Access Level name, Schedule, Doors, User Groups, Sites, Last Updated and Updated By, and a <b>Search access levels&hellip;</b> box that matches the Access Level name.',
    actor='Admin with Access Levels access',
    surface='Web',
    trigger='The admin selects the <b>Access Levels</b> tab on Doors / Access Levels.',
    pre=['The admin is signed in and their role allows Doors / Access Levels.'],
    steps=['Admin selects the <b>Access Levels</b> tab.',
           'Admin may point at a <b>Doors</b> count, or a <b>+N</b> chip, to see the names it stands for.',
           'Admin may click any column header except Schedule to sort by it.',
           'Admin may check rows and click the export icon to download them as a spreadsheet.'],
    post='&mdash;',
    alt=[f'No user group is assigned the level {B} <b>User Groups</b> shows <b>Unused</b>.',
         f'A level has more than two user groups or sites {B} the first two are shown and a <b>+N</b> chip stands for the rest.']),

 'fr12': dict(fid='FR-12', name='Create an access level',
    claim='The admin can create an access level by naming it, adding Access Granted windows to a seven-day grid, and checking the doors it covers and the user groups assigned it.',
    actor='Admin with Access Levels access',
    surface='Web',
    trigger='The admin clicks <b>New Level</b> on the Access Levels tab.',
    pre=['At least one door is placed on a floor.'],
    steps=['Admin clicks <b>New Level</b>.',
           'Admin types the <b>Name</b>.',
           'Admin drags across a day row to add an Access Granted window. Dragging up or down adds the same hours to every row the pointer crosses.',
           'Admin may click a window, change its <b>From</b> and <b>To</b> times or the days under <b>Repeat on these days</b>, and click <b>Apply</b>.',
           'Admin may expand <b>Assign User Groups</b> and check user groups.',
           'Admin expands <b>Assign Doors</b>, expands a site or types in <b>Search by site, building, floor, or door</b>, and checks the doors.',
           'Admin clicks <b>Create</b>.'],
    post='The access level is listed on the Access Levels tab, and every member of its user groups may open its doors in its Access Granted windows.',
    alt=[f'Admin clicks once on a No Access stretch {B} the whole stretch becomes Access Granted.',
         f'No user group is checked {B} the level is created and shows <b>Unused</b>.',
         f'Admin clicks <b>Cancel</b> {B} nothing is created.'],
    err=[f'<b>Name</b> is empty {B} the field is outlined in red and nothing is created.',
         f'No door is checked {B} the Assign Doors card is outlined in red and nothing is created.']),

 'fr13': dict(fid='FR-13', name='View lockdown scenarios',
    claim='The admin can see every lockdown scenario in one table, ten rows per page, with its Name and the number of its Sites, Buildings and Doors, and a <b>Search lockdowns&hellip;</b> box that matches the scenario name or a site name. The selected scenario’s doors, with where each is and whether its reader is online, are shown in a panel beside the table.',
    actor='Admin with Lockdowns access',
    surface='Web',
    trigger='The admin selects the <b>Lockdowns</b> tab on Doors / Access Levels.',
    pre=['The admin is signed in and their role allows Doors / Access Levels.'],
    steps=['Admin selects the <b>Lockdowns</b> tab. The first scenario is selected.',
           'Admin clicks a row to show that scenario in the panel.',
           'Admin may expand a door in the panel to see its Site, Building and Floor, or click its name to open the door’s page.'],
    post='&mdash;',
    alt=[f'The scenario is active {B} its row and the panel show <b>Lockdown Active</b>, and the panel shows who activated it and when.',
         f'No scenario exists {B} the tab shows <b>No lockdown scenarios yet</b> and a <b>New lockdown</b> button.',
         f'No scenario exists and no door is placed {B} the tab shows the hint <b>Create doors first</b>, the title <b>No lockdown scenarios yet</b> and a <b>Go to Doors</b> button.']),

 'fr14': dict(fid='FR-14', name='Create / edit a lockdown scenario',
    claim='The admin can create a lockdown scenario by naming it, writing an emergency message, checking its doors, and selecting the user groups that may activate it, release it and unlock its doors.',
    actor='Admin with Lockdowns access',
    surface='Web',
    trigger='The admin clicks <b>New Lockdown</b> on the Lockdowns tab, or <b>Edit</b> under the More actions icon in the panel.',
    pre=['The admin is on the Lockdowns tab.'],
    steps=['Admin clicks <b>New Lockdown</b>.',
           'Admin types the <b>Lockdown Name</b>, and may type an <b>Emergency Message</b>.',
           'Admin checks the doors under <b>Assign Doors</b>, searching or filtering by Site and Building / Floor.',
           'Admin expands <b>Permissions</b> and selects the user groups for <b>Can activate lockdown</b>, <b>Can deactivate lockdown</b> and, optionally, <b>Can unlock doors</b>.',
           'Admin clicks <b>Create</b>, or <b>Save</b> when editing.'],
    post='The scenario is listed on the Lockdowns tab and selected; it is not active.',
    alt=[f'Admin clicks the copy icon beside <b>Can deactivate lockdown</b> or <b>Can unlock doors</b> {B} that field’s groups are replaced with the groups under Can activate lockdown. The icon is disabled while Can activate lockdown has no group.',
         f'Admin clicks <b>Cancel</b> {B} nothing is saved.'],
    err=[f'<b>Lockdown Name</b> is empty {B} the field is outlined in red and nothing is saved.',
         f'No door is checked {B} the Assign Doors card is outlined in red and nothing is saved.',
         f'<b>Can activate lockdown</b> or <b>Can deactivate lockdown</b> has no group {B} the Permissions card is outlined in red and nothing is saved.',
         f'The scenario is active {B} <b>Edit</b> is disabled.']),

 'fr15': dict(fid='FR-15', name='Activate / release a lockdown',
    claim='The admin can activate a lockdown scenario, which marks it active and turns the header bar red on every page of the portal, and release it to end the lockdown.',
    actor='Admin with Activate / Release Lockdown',
    surface='Web',
    trigger='The admin clicks <b>Activate</b> in the panel on the Lockdowns tab, or the <b>Activate lockdown</b> icon in the header bar.',
    pre=['The scenario exists.'],
    steps='<b>ACTIVATE</b><ol>'
          '<li>Admin clicks <b>Activate</b> in the panel.</li>'
          '<li>Admin clicks <b>Activate</b> in the <b>Activate Lockdown</b> confirmation, which lists each site and its door count.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">RELEASE</b><ol>'
          '<li>Admin clicks <b>Release</b> in the panel, or in the header bar.</li>'
          '<li>Admin clicks <b>Release</b> in the <b>Release Lockdown</b> confirmation.</li>'
          '</ol>',
    post='<ul><li><b>Activate</b> &mdash; the scenario is active, and the header bar is red and shows <b>LOCKDOWN</b>, the scenario name, its sites and <b>Release</b>.</li>'
         '<li><b>Release</b> &mdash; the scenario is not active, and the header bar returns to normal.</li></ul>',
    alt=[f'Admin clicks <b>Activate lockdown</b> in the header {B} <b>Select Lockdown to Activate</b> lists every scenario by name, with a <b>Search</b> box that matches the scenario name or a site name; clicking a scenario opens the confirmation.',
         f'A lockdown is active {B} the header shows no <b>Activate lockdown</b> icon. Another scenario can be activated only from the panel. See <a href="#br-18">BR-18</a>.',
         f'Admin clicks <b>Cancel</b> in a confirmation {B} nothing changes. From the header, the scenario list is shown again.']),

 'fr16': dict(fid='FR-16', name='Duplicate / delete a lockdown scenario',
    claim='The admin can copy a lockdown scenario, or delete it after a confirmation.',
    actor='Admin with Lockdowns access',
    surface='Web',
    trigger='The admin clicks <b>Duplicate</b> or <b>Delete</b> under the More actions icon in the panel.',
    pre=['The scenario exists.'],
    steps='<b>DUPLICATE</b><ol>'
          '<li>Admin clicks <b>Duplicate</b>. A copy named &ldquo;&lt;name&gt; (copy)&rdquo; is listed first and selected.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE</b><ol>'
          '<li>Admin clicks <b>Delete</b>.</li>'
          '<li>Admin clicks <b>Delete</b> in the <b>Delete Lockdown</b> confirmation.</li>'
          '</ol>',
    post='<ul><li><b>Duplicate</b> &mdash; the copy exists and is not active.</li>'
         '<li><b>Delete</b> &mdash; the scenario no longer exists.</li></ul>',
    alt=[f'The scenario is active {B} Duplicate and Delete remain available. Deleting it ends the lockdown in the header bar.',
         f'Admin clicks <b>Cancel</b> in the confirmation {B} the scenario is not deleted.']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/doors-access-levels'
UI = {
 'fr1': [('01-doors.webp', 'The Doors tab. The selected door is shown in the panel on the right.', 'wide')],
 'fr2': [('02-filters.webp', 'The filters, opened from the filter icon beside the search box.', '')],
 'fr3': [('03-door-overview.webp', 'A door’s Overview tab: an In / Out door with two reader tiles.', 'wide')],
 'fr4': [('04-door-schedule-tab.webp', 'A door’s Schedule tab: its door schedule, its exceptions and the week calendar.', 'wide')],
 'fr5': [('05-new-door.webp', 'New Door. Standard Door is selected first.', 'wide')],
 'fr6': [('06-edit-door.webp', 'Edit door. The door type cannot be changed.', 'wide'),
         ('06-delete-door.webp', 'The delete confirmation.', '')],
 'fr7': [('07-remote-unlock.webp', 'The Remote Unlock confirmation from the Doors tab.', '')],
 'fr8': [('08-unlock-all.webp', 'The Unlock all doors confirmation, with the period list.', '')],
 'fr9': [('09-override.webp', 'Override Door Schedule.', '')],
 'fr10': [('10-access-methods.webp', 'The Access methods panel.', '')],
 'fr11': [('11-access-levels.webp', 'The Access Levels tab.', 'wide')],
 'fr12': [('12-new-level.webp', 'New Access Level. Every hour starts as No Access.', 'wide')],
 'fr13': [('13-lockdowns.webp', 'The Lockdowns tab, with the selected scenario in the panel.', 'wide')],
 'fr14': [('14-new-lockdown.webp', 'Create Lockdown Scenario.', '')],
 'fr15': [('15-activate.webp', 'The Activate Lockdown confirmation, listing each site.', '')],
 'fr16': [('16-more-actions.webp', 'The More actions menu: Edit, Duplicate and Delete.', '')],
}

# ---------------------------------------------------------------- data model per FR
DATA_MODEL = {
 'fr1': [
    ('Door', 'One entry point and the reader that controls it.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'How the door is named on every list and report, e.g. Main Lobby Entrance.'),
        ('Door type', 'Enum<div class="enum-vals">(Standard &middot; In / Out)</div>', 'Yes', 'Standard', 'Standard has one reader; In / Out has an entry reader and an exit reader. Set when the door is added.'),
        ('Reader', 'Link to Device', 'Yes', '&mdash;', 'A registered reader not assigned to another door. Two for an In / Out door.'),
        ('Device type', 'Enum<div class="enum-vals">(Access Core &middot; Access Core Pro &middot; Face Core)</div>', 'Yes', 'From the reader', 'See <a href="#br-02">BR-02</a>.'),
        ('Floor', 'Link to Floor', 'Yes', '&mdash;', 'The building and site are those of the floor.'),
        ('Thumbnail', 'Image', 'No', 'Door-type icon', 'Shown in the door list and on the door’s page.'),
        ('Auto-lock delay', 'Number (seconds)', 'No', '5', 'From 1 to 30. A value outside the range is changed to the nearest end.'),
        ('Door schedule', 'Link to Door schedule', 'No', 'None', 'See FR-04. With none, the door is Access Controlled at all times.'),
        ('Access methods', 'Bluetooth Unlock, Remote Unlock', 'Yes', 'Both on', 'See FR-10.'),
    ]),
 ],
 'fr11': [
    ('Access level', 'A set of doors and the times its user groups may open them.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown on the Access Levels tab and wherever a user group lists its levels.'),
        ('Doors', 'List of Door', 'Yes', '&mdash;', 'At least one.'),
        ('Hours', 'Access Granted windows per weekday', 'No', 'No Access at all times', 'Added on the seven-day grid. The Schedule column shows them as a week pattern with <b>24/7</b>, <b>No access</b> or the hours per week, e.g. <b>45 h/week</b>. See <a href="#br-15">BR-15</a>.'),
        ('User groups', 'List of User group', 'No', 'None', 'Set on the level or on the user group. With none, the level shows Unused.'),
        ('Sites', 'Derived', '&mdash;', '&mdash;', 'Each site and building of its doors, shown as &ldquo;Site &rsaquo; Building&rdquo;.'),
        ('Last Updated, Updated By', 'Date and time, Text', 'Yes', 'On create', 'When the level was last saved, and by whom.'),
    ]),
 ],
 'fr14': [
    ('Lockdown scenario', 'A list of doors prepared in advance, and the user groups that may act on it.', [
        ('Lockdown Name', 'Text', 'Yes', '&mdash;', ''),
        ('Emergency Message', 'Text', 'No', '&mdash;', 'Up to 250 characters. Not shown anywhere in the portal in this release.'),
        ('Doors', 'List of Door', 'Yes', '&mdash;', 'At least one.'),
        ('Sites', 'Derived', '&mdash;', '&mdash;', 'Every site with at least one of its doors.'),
        ('Can activate lockdown', 'List of User group', 'Yes', '&mdash;', 'At least one. See <a href="#br-17">BR-17</a>.'),
        ('Can deactivate lockdown', 'List of User group', 'Yes', '&mdash;', 'At least one.'),
        ('Can unlock doors', 'List of User group', 'No', 'None', ''),
        ('State', 'Enum<div class="enum-vals">(Not active &middot; Lockdown Active)</div>', 'Yes', 'Not active', 'See <a href="#br-16">BR-16</a>.'),
        ('Activated by / at', 'Text, Date and time', 'When active', '&mdash;', 'Cleared when released.'),
        ('Last modified', 'Text, Date', 'Yes', 'On create', 'Shown at the foot of the panel as Last modified by &lt;name&gt; &middot; &lt;date&gt;. Updated when the scenario is saved, activated or released.'),
    ]),
 ],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('Online and lock state are different things',
     '<ul><li><b>Online</b> / <b>Offline</b> &mdash; whether the reader is reporting to Sentritec One. An offline door cannot be unlocked from the portal.</li>'
     '<li><b>Closed</b> &mdash; the reader is online and no remote unlock is running.</li>'
     '<li><b>Unlocked</b> &mdash; a remote unlock or an Unlock all period is running.</li>'
     '<li><b>&mdash;</b> &mdash; the reader is offline, so the lock state is unknown.</li></ul>'),
    ('The device type determines which credentials a door accepts',
     '<ul><li><b>Access Core</b> &mdash; Keycard and Mobile App.</li>'
     '<li><b>Access Core Pro</b> &mdash; Mobile App and Pin.</li>'
     '<li><b>Face Core</b> &mdash; Mobile App, Pin and Face Unlock.</li></ul>'
     'The row shows one icon per credential, each with its name as a tooltip.'),
    ('The door list has a fixed order',
     'Doors are ordered by site, then building, then floor, then door name. The admin cannot change the order.'),
 ],
 'fr2': [
    ('Search matches more than the door name',
     'A door matches when the typed text appears in its name, its site, its building, its floor or its serial number.'),
    ('Filters apply as they are set',
     'There is no apply button. The number on the filter icon counts how many of Site, Building / Floor and Door Type '
     'are in use, not how many values are selected.'),
 ],
 'fr5': [
    ('A door needs a name, a reader and a floor',
     'Name, the reader (both readers for an In / Out door), Site and Building / Floor are required. Each is checked '
     'when Create is clicked; an empty one is outlined in red.'),
    ('A reader controls one door',
     'The reader lists offer only readers not assigned to a door. On an In / Out door, each list leaves out the reader '
     'selected in the other.'),
 ],
 'fr7': [
    ('A remote unlock lasts five seconds',
     'The door unlocks, then returns to its door schedule. The five seconds are fixed and are not the door’s '
     'Auto-lock delay.'),
 ],
 'fr8': [
    ('Unlock all covers every online door',
     'It unlocks every placed door whose reader is online when Unlock is clicked. The search and filters on the Doors '
     'tab do not narrow it.'),
    ('Unlocked for',
     '<ul><li><b>5 seconds</b>, <b>5 minutes</b>, <b>15 minutes</b>, <b>30 minutes</b> &mdash; the doors return to their door schedule when the period ends.</li>'
     '<li><b>Indefinitely</b> &mdash; the doors remain unlocked until Revert is clicked.</li></ul>'),
 ],
 'fr9': [
    ('Override',
     '<ul><li>State: <b>Unlocked</b> (first), <b>Locked</b> or <b>Access Controlled</b>.</li>'
     '<li>Time: 15 minutes, 30 minutes (first), 1 hour, 2 hours, 4 hours, 8 hours or 24 hours.</li></ul>'
     'An override is shown only on the door’s own page.'),
 ],
 'fr10': [
    ('Global and site settings limit a door’s access methods',
     'A method turned off in Global settings or for the door’s site cannot be turned on for the door. '
     '<b>Proximity</b> (1, 2 or 3 meters) applies only when the Trigger is <b>Approach</b>.'),
 ],
 'fr11': [
    ('User Groups',
     '<ul><li><b>Unused</b> &mdash; no user group is assigned the level, so it opens no door for anyone.</li>'
     '<li>Group names &mdash; every member of those groups may open the level’s doors in its Access Granted windows.</li></ul>'),
    ('An access level cannot be edited or deleted on the Access Levels tab',
     'The Access Levels tab has no edit or delete action. A level’s doors change only when a door is checked '
     'or unchecked under Assign Access Level in New Door or Edit door.'),
 ],
 'fr12': [
    ('A new access level grants no hours until a window is added',
     '<ul><li>Every hour of every day starts as No Access.</li>'
     '<li>Dragging moves a window’s edges in half-hour steps; holding Alt moves them in 15-minute steps.</li>'
     '<li>A new drag on a day replaces that day’s Access Granted window.</li>'
     '<li>A level can be created with no window added; it then opens no door at any hour.</li></ul>'),
 ],
 'fr13': [
    ('Lockdown state',
     '<ul><li><b>Not active</b> &mdash; no label; the scenario is ready to activate.</li>'
     '<li><b>Lockdown Active</b> &mdash; shown in red on the row and in the panel; the header bar is red on every page of the portal.</li></ul>'
     'A lockdown has no time limit. It remains active until it is released, its scenario is deleted, or another '
     'scenario is activated.'),
 ],
 'fr14': [
    ('Permissions are saved, not yet checked',
     'The scenario saves the groups under Can activate lockdown, Can deactivate lockdown and Can unlock doors. In this '
     'release the portal does not check them: any admin who can open the Lockdowns tab can activate and release any '
     'scenario.'),
 ],
 'fr15': [
    ('One lockdown at a time',
     'Activating a scenario from the panel while another is active releases the other, with no separate confirmation.'),
    ('What an active lockdown does at its doors',
     'Every door in an active lockdown is to be locked to everyone except the members of its Can unlock doors groups. '
     'In this release activating a lockdown changes no door state on the Doors tab or a door’s page; when this '
     'is enforced is not yet settled, and Aisyah settles it.'),
    ('A lockdown takes the place of Unlock all in the header',
     'While a lockdown is active, the header bar shows the lockdown and hides the ALL DOORS UNLOCKED bar and the '
     'alarm bar. An Unlock all period keeps running; if it has not ended when the lockdown is released, the ALL DOORS '
     'UNLOCKED bar is shown again.'),
 ],
}
LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Refused')]

FOOTER = f'Software Requirement Specification — {MODULE}, Sentritec One. [ version ], [ date ].'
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
parts = [SHELL_HEAD.replace('{GLOSS_DL}', gloss_dl)]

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
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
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
