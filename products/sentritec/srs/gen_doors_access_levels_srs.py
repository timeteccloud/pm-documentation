#!/usr/bin/env python3
"""Doors & Access Levels SRS generator.

Run from products/sentritec/srs:
    python gen_doors_access_levels_srs.py org-admin-doors-access-levels-srs.html --inline
Screenshots: python capture_srs_ui.py doors-access-levels (after a vite build).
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
from _glossary import glossary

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
# gate (products/sentritec/srs/_srs_style.py) and will fail the build, not just review.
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

# Page shell: shared by every draft SRS, in toolkit/srs/srs_page.py. No edits needed below.
srs_engine.build(globals())
