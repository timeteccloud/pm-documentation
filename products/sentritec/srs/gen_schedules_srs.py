#!/usr/bin/env python3
"""Schedules SRS generator.

Run from products/sentritec/srs:
    python gen_schedules_srs.py org-admin-schedules-srs.html --inline
Screenshots: python capture_srs_ui.py schedules (after a vite build).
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

MODULE = 'Schedules'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST051026-5 - Sentritec One - (Schedules) SRS'
DOC_TITLE_PLAIN = 'ST051026-5 - Sentritec One - (Schedules) SRS'
from _last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = 'Prepared (by Siti Aisyah) 05/10/2026; Last Updated ' + LAST_UPDATED

B = '→'
KIV = lambda t: t

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Schedules module of Sentritec One, where the admin sets how each door behaves through the '
           'week and on chosen dates, such as public holidays.')
SCOPE = [
    '<b>Door schedules:</b> the Door Schedules tab, creating, editing and deleting a schedule.',
    '<b>Door exceptions:</b> the Door Exceptions tab, creating, editing and deleting an exception.',
    '<b>Access exceptions:</b> the Access Exceptions tab, creating, editing and deleting an exception.',
    '<b>Holidays:</b> the Holidays tab, adding a holiday by hand, and importing a holiday calendar.',
    '<b>Not covered:</b> doors and access levels, both specified in the Doors &amp; Access Levels SRS.',
]
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. On the Schedules '
               'page, the admin sets the weekly schedule of each door, and the exceptions that change a door or an '
               'access level on chosen dates.')
OVERVIEW_SHOT = None
from _concept_figures import schedules_figures
CONCEPT_FIGURES = schedules_figures()
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ROLES = [
    ('Admin with Schedules access', _ul(['Creates door schedules, door exceptions, access exceptions, holidays and '
                                        'holiday calendars.',
                                        'Assigns doors to door schedules and door exceptions.',
                                        'Assigns access levels to access exceptions.'])),
    ('Admin with Doors access', _ul(['Views a door’s schedule on the door’s page.',
                                    'Changes a door’s schedule on the door’s Schedule tab.'])),
]
CONSTRAINTS = [
    'The module runs on the web portal. It is not available in the Sentritec Pass app.',
    'A week has seven rows, Sunday to Saturday, and each row covers 12:00 AM to 11:59 PM.',
    'Holiday calendars can be imported for any country.',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_QUESTION = 'How does each door behave, and when?'
MODULE_INTRO = (
    '<p class="body">The Schedules page manages four things:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li><b>Door schedule</b> &mdash; sets a door’s state through the week, for example Unlocked from 8 AM to 5 PM on weekdays.</li>'
    '<li><b>Door exception</b> &mdash; sets a door’s state on chosen dates instead, for example Locked all day on Wesak Day.</li>'
    '<li><b>Access exception</b> &mdash; changes when an access level grants access on chosen dates, for example only from 9 AM to 5 PM on 19 May.</li>'
    '<li><b>Holiday calendar</b> &mdash; lists holidays whose dates a door or access exception can use, for example Merdeka Day and Deepavali in HQ Kuala Lumpur.</li>'
    '</ul>'
    '<p class="body" style="margin-top:10px">A door state says what the door does, not which users may open it. '
    'For Ali Rahman, a user in the Finance group, at the Finance &amp; Legal Floor door:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li><b>Unlocked</b> &mdash; anyone can open it, with no credential.</li>'
    '<li><b>Access Controlled</b> &mdash; Ali can open it, because his group is assigned an access level covering the door.</li>'
    '<li><b>Locked</b> &mdash; no one can open it, Ali included.</li>'
    '</ul>'
)
MODULE_PURPOSE = ('To give the admin one place to set how each door behaves through the week and on chosen dates.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('Admin with Schedules access', 'View', 'Every door schedule, door exception, access exception, holiday and holiday calendar.'),
    ('Admin with Schedules access', 'Create / edit', 'Door schedules, door exceptions, access exceptions and holidays.'),
    ('Admin with Schedules access', 'Create', 'Holiday calendars. A holiday calendar cannot be renamed or deleted.'),
    ('Admin with Schedules access', 'Delete', 'Door schedules, door exceptions, access exceptions and holidays.'),
]

# ---------------------------------------------------------------- diagrams, one per FR
figures = []
figures.append(dict(id='fr1', svg=None))
figures.append(dict(id='fr2', svg=None))
figures.append(dict(id='fr3', svg=None))
figures.append(dict(id='fr4', svg=None))

# FR-05: which record sets a door's state on a date.
f = Flow(['Check', 'Door state'], 5)
f.n('q1', 0, 0, ['Door exception?', 'applies to this door on this date'], 'decision')
f.n('exc', 1, 1, ['Set by the exception', 'its time blocks for that date'], 'ok')
f.n('q2', 2, 0, ['Door schedule?', 'assigned to this door'], 'decision')
f.n('sch', 3, 1, ['Set by the schedule', 'its time blocks for that weekday'], 'ok')
f.n('ac', 4, 1, ['Access Controlled', 'at all times'], 'ok')
f.e('q1', 'exc', 'yes'); f.e('q1', 'q2', 'no')
f.e('q2', 'sch', 'yes'); f.e('q2', 'ac', 'no')
figures.append(dict(id='fr5', svg=f.render('A door exception on the date sets the door state. Without one, the door schedule sets it; without a schedule, the door is Access Controlled.')))
figures.append(dict(id='fr6', svg=None))
figures.append(dict(id='fr7', svg=None))
figures.append(dict(id='fr8', svg=None))
figures.append(dict(id='fr9', svg=None))
figures.append(dict(id='fr10', svg=None))
figures.append(dict(id='fr11', svg=None))
figures.append(dict(id='fr12', svg=None))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View door schedules',
    claim='The admin can see every door schedule in one table on the Door Schedules tab, with its Name, Doors, Last updated and Updated by, an edit icon and a delete icon on each row, and a <b>Search schedules&hellip;</b> box above the table.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin opens Schedules. The <b>Door Schedules</b> tab opens first.',
    pre=['The admin is signed in and their role allows Schedules.'],
    steps=['Admin opens Schedules.',
           'Admin may click a column header to sort by it.'],
    post='&mdash;',
    alt=[f'A schedule is assigned to no door {B} its <b>Doors</b> shows <b>None assigned</b>.',
         f'Admin checks one or more rows {B} an export icon appears above the table; clicking it downloads the checked rows as a spreadsheet.']),

 'fr2': dict(fid='FR-02', name='Create a door schedule',
    claim='The admin can create a door schedule by naming it, adding time blocks to a seven-day grid, and checking the doors it applies to. Every hour starts as Access Controlled.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks <b>New Schedule</b> on the Door Schedules tab.',
    pre=['The admin is on the Door Schedules tab.'],
    steps=['Admin clicks <b>New Schedule</b>.',
           'Admin types the <b>Schedule Name</b>.',
           'Admin selects an access mode beside <b>Access Mode</b> and drags across a day row to add a time block. Dragging up or down adds the same hours to every row the pointer crosses.',
           'Admin may select <b>Edit</b>, click a time block, change its access mode, its <b>From</b> and <b>To</b> times or the days under <b>Repeat on these days</b>, and click <b>Apply</b>.',
           'Admin may expand <b>Assign Doors</b> and check the doors the schedule applies to.',
           'Admin clicks <b>Create</b>.'],
    post='The schedule is listed on the Door Schedules tab, and every door checked under Assign Doors uses its week.',
    alt=[f'Admin clicks once on a time block while an access mode is selected {B} the whole block changes to that access mode and opens in Edit Time Block.',
         f'Admin clicks <b>Office Hours (8-5)</b> or <b>All Day</b> under the times {B} <b>From</b> and <b>To</b> become 8:00 AM to 5:00 PM, or the whole day.',
         f'Admin clicks <b>Remove</b> in Edit Time Block {B} the block’s hours return to Access Controlled. See <a href="#br-04">BR-04</a>.',
         f'Admin clicks <b>Cancel</b> {B} nothing is created.'],
    err=[f'<b>Schedule Name</b> is empty {B} <b>Create</b> is disabled.']),

 'fr3': dict(fid='FR-03', name='Edit / delete a door schedule',
    claim='The admin can change a door schedule in the dialog used to create it, or delete it. Both ask for confirmation first.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks the edit icon or the delete icon on a schedule’s row.',
    pre=['The schedule exists.'],
    steps='<b>EDIT SCHEDULE</b><ol>'
          '<li>Admin clicks the edit icon on the row. <b>Edit Door Schedule</b> opens with the schedule’s name, week and doors.</li>'
          '<li>Admin changes the name, the time blocks or the doors (FR-02).</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '<li>Admin clicks <b>Save</b> in the <b>Save changes to &ldquo;&lt;name&gt;&rdquo;?</b> confirmation.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE SCHEDULE</b><ol>'
          '<li>Admin clicks the delete icon on the row.</li>'
          '<li>Admin clicks <b>Delete</b> in the <b>Delete &ldquo;&lt;name&gt;&rdquo;?</b> confirmation.</li>'
          '</ol>',
    post='<ul><li><b>Edit</b> &mdash; every door assigned to the schedule uses the new week.</li>'
         '<li><b>Delete</b> &mdash; the schedule no longer exists, and every door that used it is Access Controlled at all times. See <a href="#br-01">BR-01</a>.</li></ul>',
    alt=[f'The schedule applies to one or more doors {B} the save confirmation shows <b>Applies to N doors.</b> and the delete confirmation shows <b>Currently applied to N doors.</b>',
         f'Admin clicks <b>Cancel</b> in the save confirmation {B} the edit dialog remains open with the changes in place.',
         f'Admin clicks <b>Cancel</b> in the delete confirmation {B} the schedule is not deleted.']),

 'fr4': dict(fid='FR-04', name='View door exceptions',
    claim='The admin can see every door exception in one table on the Door Exceptions tab, with its Name, Date / Holiday, Time, Effect and Doors, an edit icon and a delete icon on each row, and a <b>Search door exceptions&hellip;</b> box above the table.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin opens Schedules and selects the <b>Door Exceptions</b> tab.',
    pre=['The admin is signed in and their role allows Schedules.'],
    steps=['Admin selects the <b>Door Exceptions</b> tab.',
           'Admin may select a date in the filter row under <b>Date / Holiday</b> to list only the exceptions whose first-to-last date range includes it.',
           'Admin may select one or more holiday calendars, <b>Specific dates</b>, or both, in the <b>Calendar</b> list beside the date.',
           'Admin may point at a <b>Doors</b> value to see the names of the doors.'],
    post='&mdash;',
    alt=[f'No door exception exists {B} the tab shows <b>No door exceptions yet</b> and an <b>Add a door exception</b> button, which opens New Door Exception (FR-05).',
         f'Admin selects <b>Specific dates</b> in the Calendar list {B} only the exceptions whose Date source is Custom dates are listed.']),

 'fr5': dict(fid='FR-05', name='Create a door exception',
    claim='The admin can create a door exception by naming it, taking its dates from Custom dates or a Holiday Calendar, adding time blocks on each date, and checking the doors it applies to.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks <b>New Exception</b> on the Door Exceptions tab.',
    pre=['The admin is on the Door Exceptions tab.'],
    steps=['Admin clicks <b>New Exception</b>.',
           'Admin types the <b>Exception name</b>.',
           'Under <b>Date source</b>, admin selects <b>Custom dates</b> and selects dates on the calendar, or selects <b>Holiday Calendar</b> and a calendar under <b>Holiday calendar</b>.',
           'Admin adds time blocks to the grid, which has one row per date (FR-02).',
           'Admin may check <b>Apply to all selected dates</b> in Edit Time Block to copy the block to every row.',
           'Admin expands <b>Apply to doors</b> and checks the doors, or checks a site, building or floor to check every door under it.',
           'Admin clicks <b>Create</b>.'],
    post='The exception is listed on the Door Exceptions tab, and on each of its dates its time blocks set the door state at the doors it applies to.',
    alt=[f'Admin clicks a first day, then a second day {B} every day from the first to the second is selected, replacing the earlier selection.',
         f'Admin Ctrl-clicks (Cmd-clicks on a Mac) a day {B} that day alone is added or removed, and the other selected days remain selected.',
         f'A holiday in any holiday calendar, Active or Inactive, falls between the first and last selected custom date {B} an amber note under the calendar names it: <b>Falls on &lt;holiday&gt; &mdash; use this exception to set the holiday behavior for the selected doors.</b> (Figure 9).',
         f'The selected holiday calendar has no Active holiday {B} <b>No active holidays &mdash; this exception would never run.</b> is shown in red.',
         f'No date is selected yet {B} the grid is replaced by <b>Choose the dates on the right. The week grid opens here once there is a date to apply it to.</b> See <a href="#br-11">BR-11</a>.']),  # srs-style: ok — quotes the on-screen text

 'fr6': dict(fid='FR-06', name='Edit / delete a door exception',
    claim='The admin can change a door exception in the dialog used to create it, or delete it after a confirmation.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks the edit icon or the delete icon on an exception’s row.',
    pre=['The exception exists.'],
    steps='<b>EDIT EXCEPTION</b><ol>'
          '<li>Admin clicks the edit icon on the row. <b>Edit Door Exception</b> opens with the exception’s name, date source, dates, time blocks and doors.</li>'
          '<li>Admin changes any of them (FR-05).</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE EXCEPTION</b><ol>'
          '<li>Admin clicks the delete icon on the row.</li>'
          '<li>Admin clicks <b>Delete</b> in the <b>Delete &ldquo;&lt;name&gt;&rdquo;?</b> confirmation.</li>'
          '</ol>',
    post='<ul><li><b>Edit</b> &mdash; on each of its dates the new time blocks set the door state at the doors it applies to.</li>'
         '<li><b>Delete</b> &mdash; the exception no longer exists, and its doors use their door schedule on those dates.</li></ul>',
    alt=[f'The exception applies to one or more doors {B} the confirmation says <b>Removes the override from N doors. The regular schedule resumes on the affected date.</b>',
         f'Admin clicks <b>Cancel</b> in the confirmation {B} the exception is not deleted.']),

 'fr7': dict(fid='FR-07', name='View access exceptions',
    claim='The admin can see every access exception in one table on the Access Exceptions tab, with its Name, Access levels, Date / Calendar, Last updated and Updated by, an edit icon and a delete icon on each row, and a <b>Search access exceptions&hellip;</b> box above the table.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin opens Schedules and selects the <b>Access Exceptions</b> tab.',
    pre=['The admin is signed in and their role allows Schedules.'],
    steps=['Admin selects the <b>Access Exceptions</b> tab.',
           'Admin may select a date in the filter row under <b>Date / Calendar</b> to list only the exceptions whose first-to-last date range includes it.',
           'Admin may select one or more holiday calendars, <b>Specific dates</b>, or both, in the <b>Calendar</b> list beside the date.'],
    post='&mdash;',
    alt=[f'An exception applies to no access level {B} <b>Access levels</b> shows <b>None</b>.']),

 'fr8': dict(fid='FR-08', name='Create an access exception',
    claim='The admin can create an access exception by naming it, taking its dates from Custom dates or a Holiday Calendar, adding the Access Granted windows on each date, and checking the access levels it applies to.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks <b>New Exception</b> on the Access Exceptions tab.',
    pre=['At least one access level exists.'],
    steps=['Admin clicks <b>New Exception</b>.',
           'Admin types the <b>Exception name</b>.',
           'Under <b>Date source</b>, admin selects the dates as in FR-05.',
           'Admin drags across a date row to add an Access Granted window.',
           'Admin may click a window, change its <b>From</b> and <b>To</b> times in Edit Time Block, check <b>Apply to all selected dates</b>, and click <b>Apply</b>.',
           'Admin expands <b>Apply to access levels</b> and checks the access levels, typing in <b>Filter&hellip;</b> to filter the list.',
           'Admin clicks <b>Save</b>.'],
    post='The exception is listed on the Access Exceptions tab, and on each of its dates the access levels it applies to grant access only in its Access Granted windows.',
    alt=[f'No date is selected yet {B} the grid is replaced by <b>Choose the dates on the right. One row appears here per selected date.</b>',  # srs-style: ok — quotes the on-screen text
         f'Admin clicks <b>Remove</b> in Edit Time Block {B} the window is removed and its hours are No Access.',
         f'Admin clicks <b>Clear schedule</b> under the grid {B} every window on every row is removed.',
         f'Admin expands one of the <b>Date source</b>, <b>Edit Time Block</b> and <b>Apply to access levels</b> cards {B} the other two collapse. <b>Edit Time Block</b> cannot be expanded until a window is clicked.',
         f'Admin clicks <b>Cancel</b> {B} nothing is created.']),

 'fr9': dict(fid='FR-09', name='Edit / delete an access exception',
    claim='The admin can change an access exception in the dialog used to create it, or delete it after a confirmation.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks the edit icon or the delete icon on an exception’s row.',
    pre=['The exception exists.'],
    steps='<b>EDIT EXCEPTION</b><ol>'
          '<li>Admin clicks the edit icon on the row. <b>Edit Access Exception</b> opens with the exception’s name, dates, Access Granted windows and access levels.</li>'
          '<li>Admin changes any of them (FR-08).</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE EXCEPTION</b><ol>'
          '<li>Admin clicks the delete icon on the row.</li>'
          '<li>Admin clicks <b>Delete</b> in the <b>Delete &ldquo;&lt;name&gt;&rdquo;?</b> confirmation.</li>'
          '</ol>',
    post='<ul><li><b>Edit</b> &mdash; on each of its dates the access levels it applies to grant access only in the new windows.</li>'
         '<li><b>Delete</b> &mdash; the exception no longer exists, and its access levels grant access in their own Access Granted windows on those dates.</li></ul>',
    alt=[         f'The exception applies to one or more access levels {B} the confirmation says <b>Removes the override from N access levels. Regular access rules resume on the affected date.</b>',
         f'Admin clicks <b>Cancel</b> in the confirmation {B} the exception is not deleted.']),

 'fr10': dict(fid='FR-10', name='View holidays',
    claim='The admin can see the holidays of one holiday calendar in one year, either as a list with Name, Date, Repeat, Status and Actions, or as a twelve-month Year view.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin opens Schedules and selects the <b>Holidays</b> tab.',
    pre=['The admin is signed in and their role allows Schedules.'],
    steps=['Admin selects the <b>Holidays</b> tab.',
           'Admin selects a calendar and a year in the two lists above the table.',
           'Admin may click <b>Year</b> to show the twelve months, and <b>List</b> to return to the table.',
           'Admin may toggle a holiday’s <b>Status</b> switch.'],
    post='A holiday whose switch was toggled is Active or Inactive, as the switch shows.',
    alt=[f'No holiday calendar exists {B} the tab shows <b>No holiday calendars yet</b> and an <b>Import a calendar</b> button (FR-12).',
         f'Admin selects <b>+ New Calendar</b> in the calendar list {B} New Holiday Calendar opens (FR-12).',
         f'In the Year view, admin points at a marked date {B} the names of its holidays are shown. Clicking the date opens the List view.']),

 'fr11': dict(fid='FR-11', name='Add / edit / delete a holiday',
    claim='The admin can add a holiday to one or more holiday calendars by hand, change it, or delete it.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks <b>Add Holiday</b>, or the edit or delete icon on a holiday’s row.',
    pre=['At least one holiday calendar exists.'],
    steps='<b>ADD HOLIDAY</b><ol>'
          '<li>Admin clicks <b>Add Holiday</b>.</li>'
          '<li>Admin selects one or more <b>Calendars</b>. The field is shown only when there is more than one calendar.</li>'
          '<li>Admin types the <b>Name</b> and selects the <b>Date</b>.</li>'
          '<li>Admin may toggle <b>Repeats on this date every year</b> and <b>Active &middot; Apply on Holiday Exception</b>. Both start on.</li>'
          '<li>Admin clicks <b>Create</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">EDIT HOLIDAY</b><ol>'
          '<li>Admin clicks the edit icon on the row. <b>Edit Holiday</b> opens with the same fields and one <b>Calendar</b>.</li>'
          '<li>Admin changes the fields, and may select a different Calendar.</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">DELETE HOLIDAY</b><ol>'
          '<li>Admin clicks the delete icon on the row.</li>'
          '<li>Admin clicks <b>Delete</b> in the <b>Delete &ldquo;&lt;name&gt;&rdquo;?</b> confirmation.</li>'
          '</ol>',
    post='<ul><li><b>Add</b> &mdash; one holiday exists in each calendar selected.</li>'
         '<li><b>Edit</b> &mdash; the holiday has the new values, in the calendar selected.</li>'
         '<li><b>Delete</b> &mdash; the holiday no longer exists, and door and access exceptions whose Date source is that calendar no longer include its date.</li></ul>',
    alt=[f'Admin moves a holiday to another calendar {B} the tab shows that calendar.',
         f'Admin clicks <b>Cancel</b> {B} nothing is saved.'],
    err=[f'<b>Calendars</b>, <b>Name</b> or <b>Date</b> is empty {B} the field is outlined in red and nothing is saved.']),

 'fr12': dict(fid='FR-12', name='Import a holiday calendar',
    claim='The admin can create a holiday calendar from a country’s public holidays: name it, select its Country, State / Region and Year, and adjust the prefilled holidays before creating it.',
    actor='Admin with Schedules access',
    surface='Web',
    trigger='The admin clicks <b>Import Calendar</b> on the Holidays tab, or selects <b>+ New Calendar</b> in the calendar list.',
    pre=['The admin is on the Holidays tab.'],
    steps=['Admin clicks <b>Import Calendar</b>. <b>New Holiday Calendar</b> opens.',
           'Admin types the <b>Calendar name</b>.',
           'Admin selects the <b>Country</b>, the <b>State / Region</b> and the <b>Year</b>.',
           'Admin may change a row’s name or date, check or uncheck <b>Repeat</b>, toggle <b>Status</b>, or click &times; to remove the row.',
           'Admin clicks <b>Create (N)</b>, where N is the number of holidays to create.'],
    post='The calendar is listed in the Holidays tab’s calendar list with one holiday per row, and the tab shows it.',
    alt=[f'The country has no states in the list {B} <b>State / Region</b> is disabled and shows <b>National only</b>.'],
    err=[f'<b>Calendar name</b> is empty {B} the field is outlined in red and nothing is created.',
         f'A row’s name or date is empty {B} the field is outlined in red, the row is not counted in Create (N), and it is not created.',
         f'Every row is removed {B} <b>Create (0)</b> is disabled.']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/schedules'
UI = {
 'fr1': [('01-door-schedules.webp', 'The Door Schedules tab.', 'wide')],
 'fr2': [('02-new-schedule.webp', 'New Door Schedule. Every hour starts as Access Controlled; Edit Time Block and Assign Doors are on the right.', 'wide')],
 'fr3': [('03-edit-schedule.webp', 'Edit Door Schedule for Office Hours: Unlocked 8:00 AM to 5:00 PM, Monday to Friday.', 'wide'),
         ('03-delete-schedule.webp', 'The delete confirmation, with the number of doors that use the schedule.', '')],
 'fr4': [('04-door-exceptions.webp', 'The Door Exceptions tab. Date / Holiday has a date and a Calendar list under it.', 'wide')],
 'fr5': [('05-edit-exception.webp', 'Custom dates: four dates selected, one row each. The note names the holiday among them.', 'wide'),
         ('05-holiday-source.webp', 'Holiday Calendar: one row per Active holiday in HQ Kuala Lumpur. Each new row starts Locked.', 'wide')],
 'fr6': [],
 'fr7': [('07-access-exceptions.webp', 'The Access Exceptions tab. Each access level is shown by name.', 'wide')],
 'fr8': [('08-edit-access-exception.webp', 'An access exception on two dates. Every hour is No Access except the Access Granted windows.', 'wide')],
 'fr9': [],
 'fr10': [('10-holidays.webp', 'The Holidays tab in List view: HQ Kuala Lumpur, 2027.', 'wide'),
         ('10-year-view.webp', 'The Year view. Each holiday date is marked in red, and each month shows how many holidays it has.', 'wide')],
 'fr11': [('11-add-holiday.webp', 'Add Holiday. Both switches start on.', '')],
 'fr12': [('12-import-calendar.webp', 'New Holiday Calendar: Malaysia, national holidays only, 2027.', '')],
}

# ---------------------------------------------------------------- data model per FR
_MODES = ('Enum<div class="enum-vals">(Access Controlled &middot; Unlocked &middot; Card + PIN &middot; '
          'Face + PIN &middot; Face + Card &middot; Locked)</div>')
DATA_MODEL = {
 'fr1': [
    ('Door schedule', 'A week of time blocks, assigned to any number of doors.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown on the Door Schedules tab and on each door that uses it.'),
        ('Week', 'List of Time block', 'Yes', 'Access Controlled', 'Seven rows, Sunday to Saturday, each covering 12:00 AM to 11:59 PM.'),
        ('Doors', 'List of Door', 'No', 'Empty', 'The doors checked under Assign Doors.'),
        ('Last updated', 'Date and time', 'Yes', 'On create', 'When the schedule was last saved.'),
        ('Updated by', 'Text', 'Yes', 'On create', 'The admin who last saved it.'),
    ]),
 ],
 'fr2': [
    ('Time block', 'A stretch of time on one day of a door schedule or door exception, with one door state, such as Unlocked from 8 AM to 5 PM on Monday.', [
        ('Access Mode', _MODES, 'Yes', 'Access Controlled', 'The door state during the block. See <a href="#br-03">BR-03</a>.'),
        ('From', 'Time', 'Yes', '&mdash;', 'Earlier than To.'),
        ('To', 'Time', 'Yes', '&mdash;', 'Later than From.'),
    ]),
 ],
 'fr5': [
    ('Door exception', 'A set of dates on which its time blocks set the door state at the doors it applies to.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown on the Door Exceptions tab.'),
        ('Date source', 'Enum<div class="enum-vals">(Custom dates &middot; Holiday Calendar)</div>', 'Yes', 'Custom dates', 'See <a href="#br-08">BR-08</a>.'),
        ('Dates', 'List of Date', 'When Custom dates', '&mdash;', 'Any dates; they need not be next to each other.'),
        ('Holiday calendar', 'Holiday calendar', 'When Holiday Calendar', 'The first calendar', 'The calendar whose Active holidays are the dates.'),
        ('Hours', 'List of Time block per date', 'Yes', 'Locked all day', 'One row per date. See <a href="#br-09">BR-09</a>.'),
        ('Doors', 'List of Door', 'Yes', '&mdash;', 'At least one.'),
        ('Effect, Time', 'Derived', '&mdash;', '&mdash;', 'Computed from the time blocks. See <a href="#br-07">BR-07</a>.'),
    ]),
 ],
 'fr8': [
    ('Access exception', 'A set of dates on which its Access Granted windows replace those of the access levels it applies to.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown on the Access Exceptions tab.'),
        ('Date source', 'Enum<div class="enum-vals">(Custom dates &middot; Holiday Calendar)</div>', 'Yes', 'Custom dates', 'See <a href="#br-08">BR-08</a>.'),
        ('Dates', 'List of Date', 'When Custom dates', '&mdash;', ''),
        ('Holiday calendar', 'Holiday calendar', 'When Holiday Calendar', 'The first calendar', 'The calendar whose Active holidays are the dates.'),
        ('Access Granted windows', 'List of From&ndash;To per date', 'Yes', 'None', 'At least one, on any date. See <a href="#br-14">BR-14</a>.'),
        ('Access levels', 'List of Access level', 'Yes', '&mdash;', 'At least one.'),
        ('Last updated', 'Date and time', 'Yes', 'On create', 'When the exception was last saved.'),
        ('Updated by', 'Text', 'Yes', 'On create', 'The admin who last saved it.'),
    ]),
 ],
 'fr10': [
    ('Holiday calendar', 'A named list of holidays for one place.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'Shown in the calendar list on the Holidays tab and under Holiday calendar in a door or access exception.'),
        ('Country', 'Text', 'Yes', 'Malaysia', 'The country the holidays were imported from.'),
        ('State', 'Text', 'No', 'National only', 'The state whose holidays were included.'),
    ]),
    ('Holiday', 'A named date in one holiday calendar.', [
        ('Calendar', 'Holiday calendar', 'Yes', 'The calendar on screen', 'Exactly one per holiday.'),
        ('Name', 'Text', 'Yes', '&mdash;', ''),
        ('Date', 'Date', 'Yes', '&mdash;', 'One date. A two-day holiday is two holidays.'),
        ('Repeat', 'Enum<div class="enum-vals">(Yearly &middot; Once)</div>', 'Yes', 'Yearly', 'See <a href="#br-18">BR-18</a>.'),
        ('Status', 'Enum<div class="enum-vals">(Active &middot; Inactive)</div>', 'Yes', 'Active', 'See <a href="#br-17">BR-17</a>.'),
    ]),
 ],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('A door with no door schedule is Access Controlled',
     'The door remains locked, and a valid credential opens it. The door’s page shows its Current '
     'Schedule as <b>Access Controlled indefinitely</b>.'),
    ('One schedule, many doors',
     'A door schedule applies to every door checked under Assign Doors, and a change to the schedule applies to all '
     'of them. Assign Doors does not prevent a door being checked on a second schedule; which schedule then sets the '
     'door state is not yet settled, and Aisyah settles it.'),
 ],
 'fr2': [
    ('Access mode',
     '<ul><li><b>Access Controlled</b> &mdash; the door is locked; a valid credential opens it.</li>'
     '<li><b>Unlocked</b> &mdash; the door is open to anyone, with no credential.</li>'
     '<li><b>Card + PIN</b> &mdash; the user taps a card, then enters their PIN.</li>'
     '<li><b>Face + PIN</b> &mdash; the user passes face recognition, then enters their PIN.</li>'
     '<li><b>Face + Card</b> &mdash; the user passes face recognition, then taps a card.</li>'
     '<li><b>Locked</b> &mdash; the door refuses everyone, including a user whose access level covers it.</li></ul>'
     'The chips beside the Access Mode label offer Access Controlled, Unlocked, Locked and Card + PIN. Face + PIN and Face + '
     'Card are offered only in the Access Mode list in Edit Time Block.'),
    ('Every row covers the whole day',
     '<ul><li>A new time block replaces the hours it is dragged across.</li>'
     '<li>Removing a time block returns its hours to Access Controlled.</li>'
     '<li>Two touching time blocks with the same access mode become one block.</li></ul>'),
    ('Times move in fixed steps',
     'Dragging across a row sets a time block in half-hour steps; holding Alt while dragging sets it in 15-minute '
     'steps. A dragged time block is at least 15 minutes long. A From or To time typed in Edit Time Block is '
     'rounded to the nearest 10 minutes. A time block cannot be moved or resized by dragging.'),
 ],
 'fr4': [
    ('Date / Holiday and Date / Calendar',
     'The Date / Holiday column on the Door Exceptions tab and the Date / Calendar column on the Access '
     'Exceptions tab show the dates the same way.'
     '<ul><li><b>Holiday Calendar</b> source &mdash; the calendar name and its date count, e.g. <b>HQ Kuala Lumpur (11 dates)</b>.</li>'
     '<li><b>Custom dates</b> with a gap between them &mdash; the count, e.g. <b>4 dates</b>.</li>'
     '<li><b>Custom dates</b> with no gap &mdash; the date or range, e.g. <b>May 19, 2026</b> or <b>May 23 &ndash; 24, 2026</b>.</li></ul>'),
    ('Effect and Time summarise the time blocks',
     '<ul><li>The access mode covering the most hours across all the exception’s rows is left out of the summary.</li>'
     '<li><b>Effect</b> shows the access mode covering the most hours among the rest.</li>'
     '<li><b>Time</b> runs from the earliest start to the latest end of the blocks in those other access modes. A '
     'span of the whole day shows <b>All day</b>.</li>'
     '<li>When every block has one access mode, Effect shows it and Time shows <b>All day</b>.</li></ul>'
     'A Year-End Shutdown that is Locked all day on four dates shows Locked, All day.'),
 ],
 'fr5': [
    ('Date source',
     'Door exceptions and access exceptions get their dates in the same way.<ul><li><b>Custom dates</b> &mdash; the dates selected on the calendar.</li>'
     '<li><b>Holiday Calendar</b> &mdash; every Active holiday in the selected calendar. A holiday added to that '
     'calendar later adds its date to the exception; a holiday made Inactive removes it. A Yearly holiday adds '
     'one date for each year in which that calendar has an Active holiday.</li></ul>'),
    ('A door exception sets the whole day on each of its dates',
     'On each date, the exception’s time blocks set the door state at the doors it applies to, from 12:00 AM to '
     '11:59 PM, in place of the door schedule. On every other date the door schedule applies. A new date row starts '
     'Locked for the whole day.'),
    ('Two door exceptions on one door and date',
     'Nothing prevents two door exceptions applying to the same door on the same date. Which one then sets the door '
     'state is not yet settled, and Aisyah settles it.'),
    ('A door exception needs a name, a date and a door',
     '<b>Create</b> and <b>Save</b> remain disabled until the Exception name is filled, the date source gives at least '
     'one date, and at least one door is checked.'),
 ],
 'fr7': [
    ('Access levels column',
     'Shows each access level the exception applies to. An exception saved before access levels could be selected '
     'names doors instead, and the column shows every access level containing one of those doors.'),
 ],
 'fr8': [
    ('An access exception replaces the access level’s hours on its dates',
     'On each of its dates, the access levels it applies to grant access only inside its Access Granted windows; every '
     'other hour of that date is No Access. On every other date the access level’s own Access Granted windows apply. Ali '
     'Rahman is in the Finance group, which is assigned Finance &amp; Legal Floor. An access exception on that level for 19 May, '
     'with one window from 9:00 AM to 5:00 PM, lets him open its doors on 19 May only between those times.'),
    ('Access Granted windows',
     '<ul><li>Dragging across a row sets a window in 15-minute steps.</li>'
     '<li>Two windows on one row that overlap or touch become one window.</li>'
     '<li>Clicking a window opens it in Edit Time Block.</li></ul>'),
    ('An access exception needs a name, a date, an access level and a window',
     '<b>Save</b> remains disabled until the Exception name is filled, the date source gives at least one date, at '
     'least one access level is checked, and at least one Access Granted window is added.'),
 ],
 'fr10': [
    ('A holiday changes nothing on its own',
     'A holiday is only a date in a calendar. It changes a door state, or the times an access level grants access, only through a door exception '
     'or access exception whose Date source is that calendar; an exception with Custom dates is not changed by any holiday.'),
    ('Status',
     '<ul><li><b>Active</b> &mdash; door and access exceptions whose Date source is this calendar apply on its date.</li>'
     '<li><b>Inactive</b> &mdash; the holiday remains listed, and door and access exceptions whose Date source is this calendar do not apply on its date.</li></ul>'),
    ('Repeat',
     '<ul><li><b>Yearly</b> &mdash; the holiday is listed on the same month and day in whichever year is selected.</li>'
     '<li><b>Once</b> &mdash; the holiday is listed only in its own year.</li></ul>'),
 ],
 'fr11': [
    ('Adding to several calendars',
     'Adding a holiday with two calendars selected creates two holidays, one in each. Editing a holiday changes that '
     'one only; the copy in the other calendar is unchanged.'),
 ],
 'fr12': [
    ('Prefilled holidays',
     '<ul><li>National holidays are always listed; a state holiday is listed only when its state is selected.</li>'
     '<li>A holiday lasting two days is listed as two rows, one per date.</li>'
     '<li>Repeat is checked for a holiday on the same date every year, such as Christmas Day, and unchecked for one '
     'whose date moves, such as Hari Raya Aidilfitri.</li>'
     '<li>Every row starts with Status on.</li></ul>'),
    ('Countries and years in the prototype',
     'In the prototype, Country offers Malaysia, Singapore and Indonesia. State / Region offers Kuala Lumpur, '
     'Selangor, Penang and Johor for Malaysia only. Year offers 2027 and 2026, and starts at 2027. The release is '
     'to offer any country (see 2.3).'),
 ],
}

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Refused')]

FOOTER = f'Software Requirement Specification — {MODULE}, Sentritec One. [ version ], [ date ].'

# Page shell: shared by every draft SRS, in toolkit/srs/srs_page.py. No edits needed below.
srs_engine.build(globals())
