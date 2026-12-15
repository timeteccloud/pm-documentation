#!/usr/bin/env python3
"""Module name SRS generator.

Run from products/<product>/srs:
    python gen_<module>_srs.py <page>.html --inline
Screenshots: python capture_srs_ui.py <module> (after building the prototype:
screenshots: prototype: in product.yml).
This file holds the document only. The diagram engine and the page shell are
shared by every draft SRS, in toolkit/srs/ (srs_engine.py, srs_page.py).
No dependencies; Python 3.8+.
"""
import html
import os as _os, sys as _sys
_here = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:0] = [_here, _os.path.join(_here, '..')]   # beside this file, or srs/
_root = _here
while not _os.path.isdir(_os.path.join(_root, 'toolkit')) and _os.path.dirname(_root) != _root:
    _root = _os.path.dirname(_root)
_sys.path.insert(0, _os.path.join(_root, 'toolkit', 'srs'))
from srs_engine import *                     # Flow, KIND_STYLE, esc, wrap, dtable
import srs_engine


# ================================================================ DOCUMENT CONTENT
# ----------------------------------------------------------------------------
# HOW TO USE THIS TEMPLATE
#   1. Copy this file and rename it, e.g. gen_users_srs.py.
#   2. Fill in the blocks below, top to bottom. Everything a reader sees is in
#      this section; nothing below "PAGE" needs editing.
#   3. Run:  python gen_<module>_srs.py out.html
#      No libraries needed. Python 3.8+.
#   4. The output is a page fragment (no <html> wrapper) ready for the Artifact
#      platform. To open it as a local file, wrap it:
#         frag = open('out.html', encoding='utf-8').read()
#         open('standalone.html','w',encoding='utf-8').write(
#             '<!doctype html><html lang="en"><head><meta charset="utf-8">'
#             '<title>My SRS</title></head><body>' + frag + '</body></html>')
#
# THE WRITING RULES ARE IN .claude/skills/write-srs/references/writing-rules.md AND
# references/house-style.md (in the product's SRS template folder; in the skill
# zip, both are under references/).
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
#     refuses to write the page while a banned word from the house style is
#     in it.
# ----------------------------------------------------------------------------

PRODUCT = '[ Product name ]'                 # as `name:` in product.yml, e.g. 'Sentritec One'
DOC_CODE = '[ Document code ]'               # from the house style's Document code, e.g. 'ST220926-3'
MODULE = 'Module name'                        # e.g. 'Users & User Groups'
FR_PREFIX = 'FR'                              # FR ids: FR-01, FR-02 …
DOC_TITLE = f'{DOC_CODE} - {PRODUCT} - ({MODULE}) SRS'         # heading
DOC_TITLE_PLAIN = f'{DOC_CODE} - {PRODUCT} - ({MODULE}) SRS'   # browser tab title: the same, without HTML entities
_here = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:0] = [_here, _os.path.join(_here, '..')]   # beside this file, or srs/
from last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = 'Prepared (by [ name ]) DD/MM/YYYY; Last Updated ' + LAST_UPDATED

B = '→'                                   # arrow used in alternate and error paths
# No KIV marking: an unsettled point is written as ordinary prose, naming what
# is undecided. The helper is a no-op, kept only so an older copy still runs.
KIV = lambda t: t

# ---------------------------------------------------------------- 1 Introduction
MODULE_PURPOSE = ('[ To ... \u2014 start with "To", say why the module exists and for whom. One sentence. ]')
SCOPE = [
    '[ What this document specifies: the screens, the parts of each screen, and the result of each action. ]',
    '[ Anything outside the module that this document still defines, e.g. an indicator in the top bar. ]',
    '[ Add a line for anything deliberately left out, if that needs saying. ]',
]
# 1.3 Related documents: the SRSs and concept pages this one builds on, each
# linked, with what it takes from them. Leave the list empty when there are none.
RELATED = [
    '<a href="[ page ].html">[ Other SRS ]</a>: [ what this document takes from it ]',
]
# One glossary for every SRS of the product: srs/_glossary.py (a new product
# starts it from .claude/skills/write-srs/assets/_glossary.example.py). Add a term there, not here.
from _glossary import glossary
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
# 2.1 Location: the path from the portal to the module's page, each name as
# the side menu spells it, e.g. ['User Admin Portal', 'Configuration', 'Sites'].
LOCATION = ['[ Portal ]', '[ Side menu section ]', '[ Page ]']
OVERVIEW_SHOT = None          # e.g. ('overview.webp', 'The module at a glance', 'wide') — or None
ROLES = [
    ('[ Role ]', '[ What this role does in this module, and anything it may not do. ]'),
]
CONSTRAINTS = [
    '[ Where it runs: web, app, or both. ]',
    '[ Hard limits: levels, sizes, supported browsers or hardware. ]',
    '[ What is fixed for this release. ]',
    '[ An assumption still to be confirmed — name what is undecided. ]',
]

# ---------------------------------------------------------------- 3 Module Specification
# The module box opens section 3 the way the Users SRS does: a question
# heading ("Who gets door access?"), two or three plain-language paragraphs that
# answer it \u2014 with a bullet example using the Ali Rahman persona \u2014 and one
# or two hand-drawn concept figures (Figure 1, Figure 2 \u2026) that show the
# module's core relationship before any requirement is read.
MODULE_QUESTION = '[ The one question this module answers, e.g. "Who gets door access?" ]'
MODULE_INTRO = (
    '<p class="body">[ Two or three sentences that answer the question in plain language. ]</p>'
    '<p class="body" style="margin-top:10px">[ One concrete example. For example, Ali is in: ]</p>'
    '<ul class="body" style="margin-top:4px"><li>[ <b>Thing one</b>, and what it gives him ]</li>'
    '<li>[ <b>Thing two</b>, and what it gives him ]</li></ul>'
)
# Hand-drawn concept figures for the module box, rendered before the FR
# sheets and numbered Figure 1, Figure 2 \u2026 Each entry: (svg_markup, caption).
# REQUIRED: every SRS has one or two. A figure shows the module's core
# relationship with real demo-data names (the house style's example person,
# a real group or place), never a screen mock-up. Draw it in
# products/<product>/srs/_concept_figures.py with the
# shared helpers so every SRS matches: ink #191919 icons, the product's colour (C["chrome_soft"]) for
# containers, grey #CFCBC2 arrows, IBM Plex Mono column labels
# (letter-spacing 2). Captions are plain text (they are escaped): write &,
# not &amp;. The build warns when the list is empty.
CONCEPT_FIGURES = [
    # A placeholder: replace it with the module's own figure, drawn with the
    # helpers in products/<product>/srs/_concept_figures.py.
    ('<svg viewBox="0 0 720 260" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-label="[ One sentence saying what the figure shows ]" font-family="IBM Plex Sans, sans-serif" '
     'style="min-width:0">'
     '<g font-family="IBM Plex Mono, monospace" font-size="12" letter-spacing="2" fill="#6E6B66" text-anchor="middle">'
     '<text x="90" y="30">[ WHO ]</text><text x="360" y="30">[ WHAT ]</text><text x="610" y="30">[ WHAT IT REACHES ]</text></g>'
     '<circle cx="90" cy="112" r="11" fill="#191919"/><path d="M73 148 a17 17 0 0 1 34 0 z" fill="#191919"/>'
     '<text x="90" y="172" text-anchor="middle" font-size="13" font-weight="600" fill="#191919">[ Person ]</text>'
     '<path d="M130 130 H272" stroke="#CFCBC2" stroke-width="2"/>'
     '<text x="200" y="120" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" '
     'letter-spacing="1.5" fill="#6E6B66">[ HAS ]</text>'
     f'<rect x="272" y="104" width="176" height="52" rx="8" fill="#fff" stroke="{C["chrome_soft"]}" stroke-width="2"/>'
     '<text x="360" y="127" text-anchor="middle" font-size="13" fill="#191919">[ The thing ]</text>'
     '<text x="360" y="145" text-anchor="middle" font-size="11" fill="#6E6B66">[ what it is, in a few words ]</text>'
     '<g stroke="#CFCBC2" stroke-width="2" fill="none"><path d="M448 130 L540 72"/><path d="M448 130 L540 130"/>'
     '<path d="M448 130 L540 188"/></g>'
     '<text x="476" y="74" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" '
     'letter-spacing="1.5" fill="#6E6B66">[ GIVES ]</text>'
     '<g fill="#fff" stroke="#191919" stroke-width="2"><rect x="540" y="52" width="140" height="40" rx="6"/>'
     '<rect x="540" y="110" width="140" height="40" rx="6"/><rect x="540" y="168" width="140" height="40" rx="6"/></g>'
     '<g font-size="12.5" fill="#191919" text-anchor="middle"><text x="610" y="77">[ One ]</text>'
     '<text x="610" y="135">[ Two ]</text><text x="610" y="193">[ Three ]</text></g>'
     '<text x="610" y="232" text-anchor="middle" font-size="14" fill="#6E6B66">…</text></svg>',
     '[ What the figure shows ]'),
]
_ul =lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('[ Role ]', 'View', '[ What they can see. ]'),
    ('[ Role ]', 'Create / edit', '[ What they can change. ]'),
    ('[ Role ]', 'Receive alert', _ul(['When: [ what happens ]',
                                       'Where: [ which indicator or banner, and its colour ]'])),
]

# ---------------------------------------------------------------- diagrams, one per FR
# Flow(lanes, columns): lanes are the rows of the swimlane, in order.
#   f.n(id, column, lane, [title, sub…], kind)  kind: start step decision system email ok alt stop
#   f.e(a, b, label=None, via='down', kind='alt')   'down' only when both nodes share a column
# Keep each figure to one screenful; split a long path into two FRs instead.
#   Keep the first line short (about 24 characters) — only the sub-lines wrap.
#   via='down' draws a straight drop and is only correct when both nodes share a
#   column; leave it off and the router makes an orthogonal dog-leg.
figures = []

f = Flow(['Actor', 'System', 'Other page'], 6)
f.n('start', 0, 0, ['[ Where it starts ]', '[ sub-line, optional ]'], 'start')
f.n('act', 1, 0, ['[ What the actor does ]'])
f.n('check', 2, 1, ['[ What the system checks ]'], 'decision')
f.n('ok', 3, 1, ['[ What the system does ]', '[ result ]'], 'system')
f.n('alt', 3, 2, ['[ Other outcome ]', '[ message shown ]'], 'alt')
f.n('done', 4, 0, ['[ Where the actor lands ]'], 'ok')
f.e('start', 'act'); f.e('act', 'check'); f.e('check', 'ok', 'yes')
f.e('check', 'alt', 'no', kind='alt'); f.e('ok', 'done')
figures.append(dict(id='fr1', svg=f.render('[ One sentence describing this diagram for a screen reader. ]')))

f = Flow(['Actor', 'System'], 5)
f.n('open', 0, 0, ['[ Where it starts ]'], 'start')
f.n('do', 1, 0, ['[ Action ]'])
f.n('save', 1, 1, ['[ What is stored or shown ]'], 'system')   # same column as 'do', so via='down' is straight
f.n('end', 2, 0, ['[ End state ]'], 'ok')
f.e('open', 'do'); f.e('do', 'save', via='down'); f.e('save', 'end')
figures.append(dict(id='fr2', svg=f.render('[ One sentence describing this diagram for a screen reader. ]')))

# ---------------------------------------------------------------- FR definitions
# One entry per figure, keyed by the figure id, in the same order.
FRS = {
 'fr1': dict(fid='FR-01', name='[ Requirement name — a verb phrase ]',
    claim='[ What the actor can do, inventoried in on-screen order. At most one more sentence for the limit the reader asks about next. ]',
    actor='[ Role ]',
    surface='Web',                      # Web / App / Web or App
    trigger='[ The single action or event that starts this. ]',
    pre=['[ What must already be true. One item per line. ]'],
    steps=['[ Numbered happy path, one action per step. ]',
           '[ What the system shows in return. ]',
           '[ Where the actor ends up. ]'],
    post='[ End state on success. ]',
    alt=[f'[ Condition ] {B} [ result ].',
         f'[ Another condition ] {B} [ result ].'],
    err=[f'[ Invalid input or refused action ] {B} [ what the actor sees; nothing is saved ].']),
 'fr2': dict(fid='FR-02', name='[ Requirement name ]',
    claim='[ What the actor can do. ]',
    actor='[ Role ]',
    surface='Web',
    trigger='[ What starts it. ]',
    pre=['[ Precondition. ]'],
    steps=['[ Step. ]', '[ Step. ]'],
    post='[ End state. ]',
    alt=[f'[ Condition ] {B} [ result ].']),
}

# ---------------------------------------------------------------- screenshots per FR
# Screenshots live in their own folder per module, so a file can be traced back to
# the document that uses it:  ui/<module>/NN-what-it-shows.webp
# NN is the FR number the screen belongs to, so the folder sorts in reading order.
# ('file.webp', 'caption', 'wide')  — 'wide' spans both columns, '' is half width.
UI_DIR = 'ui/[ module ]'
UI = {
 # 'fr1': [('fr1-main.webp', '[ What this screen shows ]', 'wide'),
 #         ('fr1-empty.webp', '[ The empty or error state ]', '')],
 'fr1': [],
 'fr2': [],
}

# ---------------------------------------------------------------- data model per FR
# One table per entity. Rows: (Field, Type, Required, Default, Rules)
# Types in plain words: Number · Text · Date and time · Yes / No · Choice · List · Link to <entity>
DATA_MODEL = {
 'fr1': [
    ('[ Entity name ]', '[ One line: what one record is, and who owns it. ]', [
        ('[ Field ]', 'Text', 'Yes', '—', '[ Limits, allowed values, when it changes. ]'),
        ('[ Field ]', 'Choice', 'Yes', '[ default ]', '[ List the values: A · B · C. ]'),
        ('[ Field ]', 'Date and time', 'No', '—', '[ Still to be confirmed ]'),
    ]),
 ],
 'fr2': [
    ('[ Entity name ]', '[ What one record is. ]', [
        ('[ Field ]', 'Number', 'Yes', '0', '[ Rule. ]'),
    ]),
 ],
}

# ---------------------------------------------------------------- business rules per FR
# (Rule name, Behaviour). Numbered BR-01, BR-02 … across the whole document.
# A rule with two or more inputs: 'Whether ...:' + dtable([inputs..., result], rows).
RULES = {
 'fr1': [
    ('[ The case ]', '[ What the system does. One sentence. ]'),
    ('[ A limit ]', '[ The limit, and what happens at it. ]'),
    ('[ Open point ]', '[ The decision still needed ]'),
 ],
 'fr2': [
    ('[ The case ]', '[ What the system does. ]'),
 ],
}

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Refused')]

FOOTER = f'Software Requirement Specification — {MODULE}, {PRODUCT}. [ version ], [ date ].'

# Page shell: shared by every draft SRS, in toolkit/srs/srs_page.py. No edits needed below.
srs_engine.build(globals())
