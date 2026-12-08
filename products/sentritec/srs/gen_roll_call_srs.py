#!/usr/bin/env python3
"""Roll Call SRS generator.

Run from products/sentritec/srs:
    python gen_roll_call_srs.py org-admin-roll-call-srs.html --inline
Screenshots: python capture_srs_ui.py roll-call (after a vite build).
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
#   3. Run:  python3 gen_<module>_srs.py out.html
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

MODULE = 'Roll Call'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST121126-1 - Sentritec One - (Roll Call) SRS'
DOC_TITLE_PLAIN = 'ST121126-1 - Sentritec One - (Roll Call) SRS'
_here = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:0] = [_here, _os.path.join(_here, '..')]   # beside this file, or srs/
from last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
from _glossary import glossary
BYLINE = 'Prepared (by Siti Aisyah) 12/11/2026; Last Updated ' + LAST_UPDATED

B = '→'
KIV = lambda t: t
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
NYS = 'Not yet settled. Aisyah Razali settles it.'

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Roll Call module under Reports in Sentritec One, where an admin starts a roll call from a '
           'template and tracks who on a site is Safe and who is still Unknown.')
SCOPE = [
    '<b>Records:</b> the Records tab, which lists every roll call (<a href="#fr-01">FR-01</a>).',
    '<b>Templates:</b> the Templates tab, creating, editing and deleting a template, and a template&rsquo;s '
    'preview (<a href="#fr-02">FR-02</a> to <a href="#fr-05">FR-05</a>).',
    '<b>Roll calls:</b> starting a roll call, its report, marking a person Safe, ending a roll call and exporting '
    'its report (<a href="#fr-06">FR-06</a> to <a href="#fr-10">FR-10</a>).',
    '<b>Outside the page:</b> the Start roll call icon in the top bar (<a href="#fr-06">FR-06</a>).',
    '<b>Not covered:</b> Sentritec Pass is out of scope for now.',
]
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. Roll Call, under '
               'Reports, lists who is on a site from the doors each person entered and left by.')
OVERVIEW_SHOT = None
from _concept_figures import roll_call_figures
CONCEPT_FIGURES = roll_call_figures()
ROLES = [
    ('Admin', _ul(['Creates, edits and deletes roll call templates.',
                   'Starts and ends roll calls.',
                   'Marks a person Safe.',
                   'Exports a roll call&rsquo;s report.'])),
    ('Person on a roll call', 'A user or a temp key holder who came in at an Entrance Door. Becomes Safe at an '
                              'Exit Door, or by tapping &ldquo;I&rsquo;m safe&rdquo; in Sentritec Pass when the '
                              'template allows it (<a href="#br-11">BR-11</a>).'),
    ('Notified user', 'A user named under Select Who To Notify. Is notified when a roll call from the template '
                      'starts (<a href="#br-08">BR-08</a>).'),
]
CONSTRAINTS = [
    'An admin reaches Roll Call only when their admin role enables the Roll Call permission.'
    '<blockquote class="dev-note"><b>Note for developers:</b> the role editor does not list a Roll Call '
    'permission yet. Add it under Reports in Roles &amp; Permissions.</blockquote>',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_QUESTION = 'Who is still on the site, and who is safe?'
MODULE_INTRO = (
    '<p class="body">A roll call template names a site and two sets of its doors:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li><b>Entrance Doors</b> &mdash; where people present a credential to come in.</li>'
    '<li><b>Exit Doors</b> &mdash; where people present a credential on the way out.</li></ul>'
    '<p class="body" style="margin-top:10px">An admin creates a template ahead of time. In an emergency, the admin '
    'starts a roll call from it without entering any settings.</p>'
    '<p class="body" style="margin-top:10px">When a roll call starts, everyone who came in at an Entrance Door '
    'since the template&rsquo;s Start Time, and has not left, is on the roll call. Each person is Unknown until '
    'they become Safe. For example, on the KL HQ Fire Drill roll call:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li>Ali came in at Main Lobby Entrance in the morning, so he is on the roll call as Unknown.</li>'
    '<li>Ali presents his credential at Loading Bay Door, the template&rsquo;s Exit Door, and becomes Safe.</li></ul>'
    '<blockquote class="reader-note"><b>Note:</b> This list shows only people the system has recorded. Wardens must '
    'still check every floor.</blockquote>'
)
MODULE_PURPOSE = ('To give the admin, in an emergency, one list of the people on a site and whether each is '
                  'Safe or still Unknown.')
ACTORS = [
    ('Admin', 'View', 'The Records and Templates tabs, a template&rsquo;s preview and a roll call&rsquo;s report.'),
    ('Admin', 'Create / edit / delete', 'Roll call templates.'),
    ('Admin', 'Start / end', 'Roll calls, from a template.'),
    ('Admin', 'Mark Safe', 'A person who is Unknown, on a running or an ended roll call.'),
    ('Person on a roll call', 'Check in', 'Taps &ldquo;I&rsquo;m safe&rdquo; in Sentritec Pass, when the template '
                                          'allows it.'),
    ('Notified user', 'Receive notification', 'When a roll call from the template starts '
                                              '(<a href="#br-08">BR-08</a>).'),
]

# ---------------------------------------------------------------- diagrams, one per FR
figures = []
figures.append(dict(id='fr1', svg=None))
figures.append(dict(id='fr2', svg=None))
figures.append(dict(id='fr3', svg=None))
figures.append(dict(id='fr4', svg=None))
figures.append(dict(id='fr5', svg=None))

f = Flow(['Admin', 'System', 'Notified user'], 6)
f.n('sel', 0, 0, ['Template selected', 'as an Emergency or a Drill'], 'start')
f.n('chk', 1, 1, ['Running on the site?'], 'decision')
f.n('stop', 1, 0, ['Drill does not start', 'an Emergency is running'], 'stop')
f.n('ask', 2, 0, ['Admin confirms', 'the running roll call ends'], 'alt')
f.n('start', 3, 1, ['Roll call starts', 'Type, start time and admin kept'], 'system')
f.n('mail', 4, 2, ['Notified', 'app push and email'], 'email')
f.n('rep', 5, 0, ['Report opens', 'Status Running'], 'ok')
f.e('sel', 'chk')
f.e('chk', 'stop', kind='stop')
f.e('chk', 'ask', 'yes', kind='alt')
f.e('chk', 'start', 'no')
f.e('ask', 'start')
f.e('start', 'mail'); f.e('start', 'rep')
figures.append(dict(id='fr6', svg=f.render('The admin selects a template. If nothing is running on its site, the roll '
                                           'call starts. If a roll call is running there, the admin confirms first and '
                                           'the running one ends, except that a Drill never starts while an Emergency '
                                           'is running. The notified users are told and the report opens.')))
figures.append(dict(id='fr7', svg=None))
figures.append(dict(id='fr8', svg=None))
figures.append(dict(id='fr9', svg=None))
figures.append(dict(id='fr10', svg=None))
figures.append(dict(id='fr11', svg=None))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View roll call records',
    claim='An admin can see every roll call, running and ended, in one table on the Records tab: its Template '
          'Name, Type, Site, Status, Started, Ended and People. Clicking a row opens that roll call&rsquo;s report '
          '(<a href="#fr-07">FR-07</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks Reports &rsaquo; Roll Call in the sidebar.',
    pre=['The admin is signed in.'],
    steps=['Admin clicks Reports &rsaquo; Roll Call. The Roll Call page opens on the <b>Records</b> tab.',
           'Admin may filter by Type, Site, Status or Started, or sort by Template Name, Started or Ended.',
           'Admin clicks a row to open that roll call&rsquo;s report (<a href="#fr-07">FR-07</a>).'],
    post='&mdash;',
    alt=[f'A roll call is running {B} its Status shows <b>Running</b> in green, and its Ended cell shows '
         f'<b>Running for</b> and the elapsed time, such as <b>Running for 00:12:03</b>.',
         f'A date is selected in the Started filter {B} the table lists every roll call that ran on that date. A '
         f'running roll call counts as running up to today.',
         f'No roll call has run, or none matches the filters {B} the table shows <b>No rows match the current '
         f'filters.</b>']),

 'fr2': dict(fid='FR-02', name='View roll call templates',
    claim='An admin can see every roll call template on the Templates tab: its Name, Site, Exit Doors, Entrances, '
          'Notified and Status. Each row has an icon to run the template or to view its running roll call, and a '
          'More actions menu with Run as drill, Edit and Delete. Clicking a row opens the template&rsquo;s preview '
          '(<a href="#fr-05">FR-05</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks the <b>Templates</b> tab on the Roll Call page.',
    pre=['The admin is on the Roll Call page.'],
    steps=['Admin clicks the <b>Templates</b> tab.',
           'Admin may filter by Name, Site, Exit Doors or Status, or sort by Name or Site.',
           'Admin clicks a row to open its preview (<a href="#fr-05">FR-05</a>), or clicks a row action:'
           '<ul><li><b>Run roll call</b> (<a href="#fr-06">FR-06</a>)</li>'
           '<li><b>View the running roll call</b> (<a href="#fr-07">FR-07</a>)</li>'
           '<li>More actions &rsaquo; <b>Run as drill</b> (<a href="#fr-06">FR-06</a>)</li>'
           '<li>More actions &rsaquo; <b>Edit</b> (<a href="#fr-03">FR-03</a>)</li>'
           '<li>More actions &rsaquo; <b>Delete</b> (<a href="#fr-04">FR-04</a>)</li></ul>'],
    post='&mdash;',
    alt=[f'A roll call from the template is running {B} the row shows <b>View the running roll call</b> in place '
         f'of <b>Run roll call</b>. See <a href="#br-04">BR-04</a>.',
         f'No user is under Select Who To Notify {B} Notified shows <b>No one</b>.',
         f'No template exists {B} the table shows <b>No rows match the current filters.</b>']),

 'fr3': dict(fid='FR-03', name='Create or edit a roll call template',
    claim='An admin can create a roll call template in four steps, Name, Entrance Doors, Exit Doors and '
          'Notifications, and edit any template later in the same dialog. Editing a template does not change a '
          'roll call that has already started (<a href="#br-02">BR-02</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks one of:<ul><li><b>Create</b> at the top of the Roll Call page, on either tab.</li>'
            '<li>More actions &rsaquo; <b>Edit</b> on a template&rsquo;s row.</li></ul>',
    pre=['The admin is on the Roll Call page.'],
    steps='<b>CREATE A TEMPLATE</b><ol>'
          '<li>Admin clicks <b>Create</b>. The <b>Create Roll Call Template</b> dialog opens on step 1, Name.</li>'
          '<li>Admin types a <b>Roll Call Name</b> and selects a <b>Site</b>.</li>'
          '<li>Admin may change <b>Start Time Format</b>, <b>Start Time</b> and <b>Timezone</b> '
          '(<a href="#br-05">BR-05</a>), and clicks <b>Next</b>.</li>'
          '<li>Admin checks one or more doors under <b>Select Entrance Doors</b>, and clicks <b>Next</b>.</li>'
          '<li>Admin checks one or more doors under <b>Select Exit Doors</b>, and clicks <b>Next</b>.</li>'
          '<li>Admin may check users under <b>Select Who To Notify</b>, and may uncheck <b>Allow Sentritec Pass '
          'users to mark themselves Safe</b>.</li>'
          '<li>Admin clicks <b>Save</b>.</li></ol>'
          '<b style="display:block;margin-top:18px">EDIT A TEMPLATE</b><ol>'
          '<li>Admin clicks More actions &rsaquo; <b>Edit</b> on the template&rsquo;s row. The <b>Edit Roll Call '
          'Template</b> dialog opens on step 1, with every step open in the sidebar.</li>'
          '<li>Admin clicks a step in the sidebar and changes its fields.</li>'
          '<li>Admin clicks <b>Save</b> on step 4.</li></ol>',
    post='The template is saved and listed on the Templates tab.',
    alt=[f'The admin clicks a step in the sidebar {B} the step opens if the admin has reached it. Moving forward '
         f'checks the current step first, as <b>Next</b> does.',
         f'The admin selects a different Site {B} the checked Entrance Doors and Exit Doors are cleared.',
         f'A checked Entrance Door has no exit reader {B} a warning shows for that door: <b>&lt;door&gt; has no '
         f'exit reader. People who leave by it stay on the list. Use a short Start Time, for example 8&ndash;12 '  # srs-style: ok
         f'hours.</b> The template still saves.',
         f'A door is checked in the other door step {B} its checkbox is disabled and labelled <b>Exit Door</b> or '
         f'<b>Entrance Door</b>. See <a href="#br-06">BR-06</a>.',
         f'The site has no doors {B} the door step shows <b>This site has no doors yet.</b>',
         f'The admin clicks <b>Back</b> {B} the previous step opens, with its fields as they were.',
         f'The admin clicks <b>Cancel</b> on step 1, or the close icon {B} the dialog closes and nothing is saved.'],
    err=[f'<b>Roll Call Name</b> or <b>Site</b> is empty when <b>Next</b> is clicked {B} the field is outlined in '
         f'red and step 2 does not open.',
         f'No Entrance Door is checked when <b>Next</b> is clicked {B} the door search field is outlined in red and '
         f'step 3 does not open.',
         f'No Exit Door is checked when <b>Next</b> is clicked {B} the door search field is outlined in red and '
         f'step 4 does not open.',
         f'A step is incomplete when <b>Save</b> is clicked, such as after the Site of an edited template changes '
         f'{B} the first incomplete step opens with its field outlined in red, and nothing is saved.']),

 'fr4': dict(fid='FR-04', name='Delete a roll call template',
    claim='An admin can delete a roll call template after typing its name. The roll calls already started from '
          'the template are kept (<a href="#br-07">BR-07</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks More actions &rsaquo; <b>Delete</b> on a template&rsquo;s row.',
    pre=['The template exists.'],
    steps=['Admin clicks More actions &rsaquo; <b>Delete</b>. The confirmation <b>Delete &lt;template '
           'name&gt;?</b> opens, with <b>Past roll calls from this template are kept.</b>',
           'Admin types the template&rsquo;s name exactly.',
           'Admin clicks <b>Delete</b>.'],
    post='The template is removed from the Templates tab, the Run menu and the Start roll call menu in the top bar.',
    alt=[f'The admin clicks <b>Cancel</b> {B} the confirmation closes and the template is kept.'],
    err=[f'The typed name does not match the template&rsquo;s name exactly {B} <b>Delete</b> remains disabled '
         f'and nothing is deleted.']),

 'fr5': dict(fid='FR-05', name='Preview a roll call',
    claim='An admin can open a template&rsquo;s preview to see who would be on the roll call if it started now, '
          'with the same counts, details and list of people as a report (<a href="#fr-07">FR-07</a>). A yellow '
          'banner says <b>This is a preview of the roll call. In an emergency, run it right away.</b> and has a '
          '<b>Run</b> button.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks a row on the Templates tab.',
    pre=['The template exists.'],
    steps=['Admin clicks the template&rsquo;s row. The preview opens, marked <b>Preview</b> under the template '
           'name.',
           'Admin views the counts, the details and the people.',
           'Admin may click <b>Run</b> to start an Emergency roll call (<a href="#fr-06">FR-06</a>), or the back '
           'arrow to return to the Templates tab.'],
    post='&mdash;',
    alt=[f'The preview is open {B} <b>Started</b> shows <b>Not run yet</b>, the Action column is empty, and the '
         f'page has no Type, Duration, <b>End Report</b>, Export or <b>Add person</b>.',
         f'No one would be on the roll call {B} the list shows the same message as an empty report '
         f'(<a href="#fr-07">FR-07</a>).'
         '<blockquote class="dev-note"><b>Note for developers:</b> the empty message tells the admin to use Add '
         'person, which the preview does not have. Give the preview its own empty message.</blockquote>']),

 'fr6': dict(fid='FR-06', name='Start a roll call',
    claim='An admin can start a roll call from a template, as an Emergency or as a Drill. The Start roll call icon '
          'in the top bar starts one from any page of the portal. Only one roll call runs on a site at a time '
          '(<a href="#br-10">BR-10</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks one of:<ul>'
            '<li><b>Run</b> at the top of the Roll Call page, on either tab, and selects a template.</li>'
            '<li><b>Run roll call</b> on a template&rsquo;s row on the Templates tab.</li>'
            '<li><b>Run</b> on the banner of a template&rsquo;s preview (<a href="#fr-05">FR-05</a>).</li>'
            '<li><b>Start roll call</b> in the top bar, on any page, and selects a template.</li>'
            '<li>More actions &rsaquo; <b>Run as drill</b> on a template&rsquo;s row.</li></ul>'
            'Which of these starts an Emergency and which a Drill is in <a href="#br-09">BR-09</a>.',
    pre=['The template exists.'],
    steps=['Admin selects a template from one of the places in the trigger.',
           'The system starts the roll call (<a href="#br-10">BR-10</a>) and keeps its Type, its start time and '
           'the admin who started it.',
           'The system notifies every user under Select Who To Notify (<a href="#br-08">BR-08</a>).',
           'The roll call&rsquo;s report opens (<a href="#fr-07">FR-07</a>).'],
    post='The roll call is Running, is listed first on the Records tab, and its template&rsquo;s Status shows '
         '<b>&lt;Type&gt; running</b>.',
    alt=[f'A roll call is running on the template&rsquo;s site {B} the Run menu and the Start roll call menu show '
         f'<b>&lt;Type&gt; running</b> beside the template it started from, and <b>&lt;Type&gt; on site</b> beside '
         f'the other templates for that site.',
         f'A roll call of the same Type is running on the site {B} the confirmation <b>&lt;Type&gt;: &lt;template&gt; '
         f'is running</b> opens, with <b>Since &lt;date, time&gt; &middot; by &lt;admin&gt; &middot; &lt;n&gt; Safe '
         f'&middot; &lt;n&gt; Unknown &middot; Starting a new one ends it.</b> <b>Start new</b> ends the running roll '
         f'call and starts this one. <b>Open</b> opens the running roll call&rsquo;s report.',
         f'A Drill is running on the site and the admin starts an Emergency {B} the confirmation <b>Start an '
         f'emergency roll call?</b> opens, with <b>&lt;template&gt; drill ends.</b> <b>Start</b> ends the drill and '
         f'starts the Emergency.',
         f'The admin clicks <b>Cancel</b> in either confirmation {B} nothing starts, and the running roll call keeps '
         f'running.',
         f'No user is under Select Who To Notify {B} no one is notified, and the toast says only <b>Emergency: roll '
         f'call started.</b> or <b>Drill: roll call started.</b>',
         f'A roll call is running anywhere {B} the Start roll call icon shows a dot: green while any Emergency is '
         f'running, otherwise amber.',
         f'A lockdown is active {B} the Start roll call icon remains in the top bar.',
         f'No template exists {B} the Run menu and the Start roll call menu show <b>No templates yet</b>, '
         f'disabled.',
         f'The admin clicks <b>All roll calls</b> in the Start roll call menu {B} the Roll Call page opens on the '
         f'Records tab.'],
    err=[f'An Emergency is running on the site {B} More actions &rsaquo; <b>Run as drill</b> is disabled, with '
         f'<b>An emergency roll call is running on this site.</b> below it, and no drill starts.']),

 'fr7': dict(fid='FR-07', name='View a roll call report',
    claim='An admin can open a roll call&rsquo;s report to see who is Unknown, Not on site and Safe. The left '
          'panel shows the counts, the roll call&rsquo;s details and its Roll call setup. The right panel lists every '
          'person on the roll call with their Name, Last Location, Last Seen, Status and Action, under the line '
          '<b>Counting people who came in since &lt;Start Time&gt;</b>.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks a row on the Records tab, clicks <b>View the running roll call</b> on the Templates '
            'tab, or the report opens after a roll call starts (<a href="#fr-06">FR-06</a>).',
    pre=['The roll call exists.'],
    steps=['Admin opens the report. The header shows the template name, the Type, and <b>Running</b> or '
           '<b>Ended</b>.',
           'Admin may click <b>All</b>, <b>Unknown</b>, <b>Not on site</b> or <b>Safe</b> to list those people, '
           'and may check groups under <b>Groups</b>.',
           'Admin may filter by Name, Last Location or Last Seen, or sort by Name or Last Seen.',
           'Admin may click <b>Refresh</b> to sort the list again (<a href="#br-14">BR-14</a>).',
           'Admin may mark a person (<a href="#fr-08">FR-08</a>), or click <b>Add person</b> '
           '(<a href="#fr-09">FR-09</a>), <b>End Report</b> (<a href="#fr-10">FR-10</a>) or Export '
           '(<a href="#fr-11">FR-11</a>).'],
    post='&mdash;',
    alt=[f'The roll call is running {B} the header shows the elapsed time beside <b>End Report</b>, and Last Seen '
         f'shows how long ago, such as <b>3 hours ago</b> or <b>Just now</b>. Hovering shows the date and time.',  # srs-style: ok
         f'The roll call has ended {B} Last Seen shows the date and time, and the header has no <b>End Report</b>.',
         f'The roll call is a Drill {B} the line above the list starts <b>DRILL &middot;</b>.',
         f'Groups are checked {B} the list, and the counts on the All, Unknown, Not on site and Safe buttons, show '
         f'only people in those groups. The counts in the left panel do not change.',
         f'A person is a temp key holder {B} the row shows <b>TEMP KEY</b> beside the name and <b>Host: '
         f'&lt;name&gt;</b> below it. <b>Temp key holders</b> under Groups lists only them.',
         f'The admin hovers over a Last Location {B} a tooltip shows the door&rsquo;s building and floor, and its '
         f'site when the door is on another site.',
         f'The admin hovers over a Status {B} a tooltip shows what set the status (<a href="#br-12">BR-12</a>).',
         f'The roll call ends while the admin has the report open {B} a banner shows <b>This roll call ended at '
         f'&lt;time&gt; &middot; &lt;how it ended&gt;.</b>',
         f'A status view has no one in it {B} the list shows <b>No one is Unknown.</b>, <b>No one is Not on '
         f'site.</b> or <b>No one is Safe yet.</b>',
         f'No one is on the roll call {B} the list shows <b>No one has come in through an Entrance Door since '
         f'&lt;Start Time&gt;. Use Add person to add people.</b>',
         f'The column filters match no one {B} the list shows <b>No one matches the filters.</b>',
         f'The roll call does not exist {B} the page shows <b>Roll call not found</b> with <b>Back to Roll '
         f'Call</b>.']),

 'fr8': dict(fid='FR-08', name='Mark a person Safe, Not on site or Unknown',
    claim='An admin can mark a person on a running or an ended roll call Safe, Not on site or Unknown. The Status '
          'cell then shows which admin marked the person, and when.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks <b>Mark Safe</b> on an Unknown person&rsquo;s row, or clicks a mark under More '
            'actions on any row.',
    pre=['The person is on a running or an ended roll call.'],
    steps=['Admin clicks <b>Mark Safe</b>, or More actions &rsaquo; <b>Mark Safe</b>, <b>Mark not on site</b> or '
           '<b>Mark Unknown</b>.',
           'The person&rsquo;s Status changes, with <b>Marked by &lt;admin&gt; &middot; &lt;time&gt;</b> below it.',
           'Admin may click <b>Undo</b> on the row.'],
    post='The person has the new status, and the Status tooltip says <b>Marked &lt;status&gt; by an admin</b>.',
    alt=[f'The admin opens More actions on a row {B} the menu lists the marks for the two statuses the person does '
         f'not have.',
         f'The admin clicks <b>Undo</b> {B} the mark is removed, and the person&rsquo;s status is set by their latest '
         f'remaining event (<a href="#br-12">BR-12</a>).',
         f'The list is sorted again (<a href="#br-14">BR-14</a>) {B} <b>Undo</b> no longer shows. The admin changes '
         f'the status with another mark.',
         f'The roll call has ended {B} marking still works, and the People counts on the Records tab include the '
         f'mark.',
         f'The roll call ended while the admin had the report open {B} the confirmation <b>Mark &lt;name&gt; '
         f'&lt;status&gt;?</b> opens first, with <b>This roll call has ended.</b> <b>Mark</b> applies the mark. '
         f'<b>Cancel</b> leaves the status as it was.']),

 'fr9': dict(fid='FR-09', name='Add a person to a roll call',
    claim='An admin can add people to a roll call&rsquo;s list: users and temp key holders who are not on it, and '
          'anyone by name. Everyone added together gets one status, Unknown or Safe. An added person can be taken '
          'off the list again with Remove from list.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks <b>Add person</b> on a roll call&rsquo;s report.',
    pre=['The roll call is running or has ended.'],
    steps=['Admin clicks <b>Add person</b>. The <b>Add person</b> dialog opens.',
           'Admin types in <b>Search users and temp key holders&hellip;</b> and clicks a person. The person is '
           'listed under <b>To add</b>.',
           'Admin may click <b>Add by name</b>, type a <b>Name</b> and a <b>Note</b>, and click <b>Add to list</b>.',
           'Admin may select <b>Safe</b> in place of <b>Unknown</b> under <b>Status</b>.',
           'Admin clicks <b>Add</b>, which reads <b>Add &lt;n&gt; people</b> when more than one person is listed.'],  # srs-style: ok
    post='Each person is on the list with the status given, and the row shows <b>Added by &lt;admin&gt; &middot; '
         '&lt;time&gt;</b>.',
    alt=[f'A typed name is added {B} the row shows <b>ADDED BY NAME</b> beside the name, and <b>Note: '
         f'&lt;note&gt;</b> below it when a note was typed.',
         f'The search matches no one who is not on the list {B} the dialog shows <b>No one matches who is not on '
         f'the list.</b>',
         f'The admin clicks <b>Add by name</b> with text in the search {B} the Name field starts with that text.',
         f'The admin clicks <b>Remove</b> beside a person under To add {B} the person is no longer listed there.',
         f'The admin clicks <b>Back to search</b> {B} the search shows again, and To add keeps its people.',
         f'The admin clicks <b>Cancel</b> or the close icon {B} the dialog closes and no one is added.',
         f'The admin clicks More actions &rsaquo; <b>Remove from list</b> on an added person&rsquo;s row {B} the '
         f'confirmation <b>Remove &lt;name&gt; from the list?</b> opens, with <b>Their status on this roll call is '
         f'removed too.</b> <b>Remove</b> takes the person and their marks off the list.',
         f'The person is also on the list for another reason (<a href="#br-11">BR-11</a>) {B} <b>Remove from '
         f'list</b> is hidden.'],
    err=[f'No one is under To add when <b>Add</b> is clicked {B} the search field is outlined in red and no one is '
         f'added.',
         f'<b>Name</b> is empty when <b>Add to list</b> is clicked {B} the field is outlined in red and nothing is '
         f'listed under To add.']),

 'fr10': dict(fid='FR-10', name='End a roll call',
    claim='An admin can end a running roll call. The roll call then remains on the Records tab as Ended '
          '(<a href="#br-15">BR-15</a>).',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks <b>End Report</b> in the report&rsquo;s header.',
    pre=['The roll call is running.'],
    steps=['Admin clicks <b>End Report</b>. The confirmation <b>End roll call?</b> opens, with <b>Once it ends, it '
           'stays in Records as Ended.</b>',  # srs-style: ok
           'Admin clicks <b>End</b>.'],
    post='The roll call is Ended, and Ended shows the time with <b>Ended by &lt;admin&gt;</b>.',
    alt=[f'The admin clicks <b>Cancel</b> {B} the confirmation closes and the roll call keeps running.']),

 'fr11': dict(fid='FR-11', name='Export a roll call report',
    claim='An admin can export everyone on a running or an ended roll call as a CSV file.',
    actor='Admin',
    surface='Web',
    trigger='The admin clicks the Export icon in the report&rsquo;s header.',
    pre=['The roll call is running or has ended.'],
    steps=['Admin clicks the Export icon.',
           'The file downloads, named with the template name and the date the roll call started, such as <b>KL HQ '
           'Fire Evacuation 2026-05-19.csv</b>.'],
    post='&mdash;',
    alt=[f'A view, Groups or a column filter is set {B} the file still lists every person on the roll call, '
         f'Unknown first, then Not on site, then Safe (<a href="#br-14">BR-14</a>).']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/roll-call'
UI = {
 'fr1': [('01-records.webp', 'The Records tab. KL HQ Fire Evacuation is running as an Emergency; the two roll calls '
                             'below it have ended.', 'wide')],
 'fr2': [('02-templates.webp', 'The Templates tab. KL HQ Fire Evacuation is running, so its row shows View the '
                               'running roll call; Penang Branch Muster has never run.', 'wide')],
 'fr3': [('03-step-1-name.webp', 'Step 1, Name, of a new template, with Hours Ago and 24 hours ago selected.', 'modal group'),
         ('03-step-1-time-of-day.webp', 'Step 1 of Tower A Evacuation, which counts from 07:00 (Time of Day).', 'modal group'),
         ('03-step-2-entrance-doors.webp', 'Step 2, Entrance Doors, of KL HQ Fire Evacuation. Four of its Entrance '
                                           'Doors have no exit reader, so each shows a warning.', 'modal group'),
         ('03-step-3-exit-doors.webp', 'Step 3, Exit Doors, of KL HQ Fire Evacuation. The doors checked as Entrance '
                                       'Doors are disabled.', 'modal group'),
         ('03-step-4-notifications.webp', 'Step 4, Notifications, of KL HQ Fire Evacuation: two users notified, and '
                                          'check-in allowed.', 'modal group')],
 'fr4': [('04-delete-template.webp', 'Deleting Penang Branch Muster. Delete is disabled until the name is typed.', '')],
 'fr5': [('05-preview.webp', 'The preview of Tower A Evacuation, counting from 7:00 am.', 'wide')],
 'fr6': [('06-run-menu.webp', 'The Run menu. An Emergency from KL HQ Fire Evacuation is running on the KL HQ '
                              'site.', 'modal group'),
         ('06-top-bar-menu.webp', 'The Start roll call menu in the top bar.', 'modal group'),
         ('06-run-as-drill-disabled.webp', 'More actions on KL HQ Fire Evacuation. Run as drill is disabled while '
                                           'an Emergency is running on the site.', 'modal group'),
         ('06-already-running.webp', 'Tower A Evacuation run while an Emergency is running on the same site.', 'modal group')],
 'fr7': [('07-running.webp', 'A running Emergency, KL HQ Fire Evacuation, with Unknown listed first.', 'wide group'),
         ('07-ended.webp', 'An ended Drill, Tower A Evacuation. Last Seen shows the date and time.', 'wide group')],
 'fr8': [('08-mark-safe.webp', 'Nurul Aziz marked Safe. The row shows who marked him and Undo.', 'wide group'),
         ('08-row-menu.webp', 'More actions on an Unknown person&rsquo;s row.', 'modal group')],
 'fr9': [('09-add-person.webp', 'The Add person dialog. Unknown is selected by default.', '')],
 'fr10': [('10-end-roll-call.webp', 'The confirmation before a roll call ends.', '')],
 'fr11': [],
}

# ---------------------------------------------------------------- data model per FR
DM_HEAD = ['Field', 'Type', 'Required', 'Default', 'Rules']
DATA_MODEL = {
 'fr1': [
    ('Roll call', 'One roll call, started from a template. A roll call is never deleted.', [
        ('Template', 'Link to Roll call template', 'Yes', '&mdash;', 'The template the roll call started from. '
         'Shown as Template Name.'),
        ('Settings', 'List', 'Yes', '&mdash;', 'Every field of the template as it was when the roll call started. '
         'See <a href="#br-02">BR-02</a>.'),
        ('Type', 'Choice<div class="enum-vals">(Emergency &middot; Drill)</div>', 'Yes', '&mdash;',
         'See <a href="#br-09">BR-09</a>.'),
        ('Started', 'Date and time', 'Yes', '&mdash;', 'When the roll call started.'),
        ('Started by', 'Link to Admin', 'Yes', '&mdash;', 'The admin who started the roll call.'),
        ('Ended', 'Date and time', 'No', 'Empty', 'Empty while the roll call is running.'),
        ('Ended by', 'Link to Admin', 'No', 'Empty', 'The admin who ended the roll call, or who started the roll '
         'call that ended it.'),
        ('How it ended', 'Choice', 'No', 'Empty', 'See <a href="#br-03">BR-03</a>.'),
        ('Status', 'Choice<div class="enum-vals">(Running &middot; Ended)</div>', 'Yes', 'Running', 'Derived. See '
         '<a href="#br-03">BR-03</a>.'),
        ('People', 'Number', 'Yes', '&mdash;', 'Derived. How many people are Unknown, Not on site and Safe now, '
         'such as <b>1 Unknown</b> <b>0 Not on site</b> <b>7 Safe</b>. See <a href="#br-12">BR-12</a>.'),
        ('Marks', 'List', 'No', 'Empty', 'Each mark an admin made, with the person, the status, the admin and the '
         'time (<a href="#fr-08">FR-08</a>).'),
        ('Added people', 'List', 'No', 'Empty', 'Each person an admin added (<a href="#fr-09">FR-09</a>).'),
        ('Moved people', 'List', 'No', 'Empty', 'Everyone moved from the roll call this one ended '
         '(<a href="#br-11">BR-11</a>).'),
    ], DM_HEAD),
 ],
 'fr3': [
    ('Roll call template', 'The fields of the four steps. A missing required field is outlined in red; there is no '
     'helper text.', [
        ('Roll Call Name', '1 &mdash; Name', 'Text', 'Yes', '&mdash;', 'Spaces at the start and end are removed '
         'on save.'),
        ('Site', '1 &mdash; Name', 'Choice', 'Yes', '&mdash;', 'The site the roll call counts people in. Steps 2 '
         'and 3 list this site&rsquo;s doors, by building and floor.'),
        ('Start Time Format', '1 &mdash; Name', 'Choice<div class="enum-vals">(Hours Ago &middot; Time of '
         'Day)</div>', 'Yes', 'Hours Ago', 'Its info icon recommends Hours Ago for a site with night shifts. See '
         '<a href="#br-05">BR-05</a>.'),
        ('Start Time', '1 &mdash; Name', 'Choice', 'Yes', '24 hours ago, or 08:00', '<ul><li>With Hours Ago: 4, '
         '8, 12 or 24 hours ago.</li><li>With Time of Day: a time of day.</li></ul>See <a href="#br-05">BR-05</a>.'),
        ('Timezone', '1 &mdash; Name', 'Choice', 'No', 'Asia/Kuala_Lumpur (GMT+8)', 'See '
         '<a href="#br-05">BR-05</a>.'),
        ('Entrance Doors', '2 &mdash; Entrance Doors', 'List', 'Yes', 'Empty', 'At least one. The step says '
         '<b>Entrance Doors lead from outside into the site.</b> See <a href="#br-06">BR-06</a> and '  # srs-style: ok
         '<a href="#br-11">BR-11</a>.'),
        ('Exit Doors', '3 &mdash; Exit Doors', 'List', 'Yes', 'Empty', 'At least one. The step says <b>Use only '
         'doors people leave by in an evacuation.</b> See <a href="#br-06">BR-06</a> and '
         '<a href="#br-12">BR-12</a>.'),
        ('Select Who To Notify', '4 &mdash; Notifications', 'List', 'No', 'Empty', 'Any user, found by name or '
         'email. See <a href="#br-08">BR-08</a>.'),
        ('Allow Sentritec Pass users to mark themselves Safe', '4 &mdash; Notifications', 'Yes / No', 'No', 'Yes',
         'Whether a person&rsquo;s taps in Sentritec Pass set their status (<a href="#br-12">BR-12</a>). The report '
         'shows <b>Allowed in Sentritec Pass</b> or <b>Not allowed</b> beside Check-in.'),
    ], ['Field', 'Step', 'Type', 'Required', 'Default', 'Rules']),
 ],
 'fr7': [
    ('Person on a roll call', 'One row of the report: a user, a temp key holder, or a person added by name. Who '
     'is on the list is set by <a href="#br-11">BR-11</a>.', [
        ('Name', 'Text', 'Yes', '&mdash;', 'A temp key holder&rsquo;s row shows <b>TEMP KEY</b> and <b>Host: '
         '&lt;name&gt;</b>. A typed name shows <b>ADDED BY NAME</b>.'),
        ('Person', 'Choice<div class="enum-vals">(User &middot; Temp key &middot; Added by name)</div>', 'Yes',
         '&mdash;', 'Shown in the export.'),
        ('Note', 'Text', 'No', 'Empty', 'For a person added by name. Shown as <b>Note: &lt;note&gt;</b>.'),
        ('Added by', 'Link to Admin', 'No', 'Empty', 'For an added person, with the time. Shown as <b>Added by '
         '&lt;admin&gt; &middot; &lt;time&gt;</b>.'),
        ('From', 'Link to Roll call', 'No', 'Empty', 'For a person moved from an ended roll call. Shown as <b>From '
         '&lt;template name&gt;</b>.'),
        ('Last Location', 'Link to Door', 'No', 'Empty', 'Derived. See <a href="#br-13">BR-13</a>.'),
        ('Last Seen', 'Date and time', 'No', 'Empty', 'Derived. See <a href="#br-13">BR-13</a>. Filtered by '
         '<b>Before the roll call</b>, <b>During the roll call</b> or <b>Never seen</b>.'),
        ('Status', 'Choice<div class="enum-vals">(Unknown &middot; Not on site &middot; Safe)</div>', 'Yes',
         'Unknown', 'Derived. See <a href="#br-12">BR-12</a>.'),
        ('Status set by', 'Choice', 'No', 'Empty', 'What set the status. Shown as the Status tooltip and in the '
         'export:<ul><li><b>Read at an Exit Door</b></li><li><b>Read at a door on the site</b></li>'
         '<li><b>Tapped I&rsquo;m safe in Sentritec Pass</b></li><li><b>Tapped I&rsquo;m not on site in Sentritec '
         'Pass</b></li><li><b>Marked &lt;status&gt; by an admin</b></li><li><b>Added as &lt;status&gt;</b></li>'
         '<li><b>No event since the look-back</b></li></ul>'),
        ('Status set at', 'Date and time', 'No', 'Empty', 'When the event that set the status happened. Shown in '
         'the export.'),
        ('Status history', 'List', 'No', 'Empty', 'Every event in the status window, with what set it, when it '
         'happened and when it arrived. See <a href="#br-12">BR-12</a>.'),
    ], DM_HEAD),
    ('Details panel', 'The left panel of a report or a preview.', [
        ('Unknown / Not on site / Safe', 'How many people on the roll call have each status.'),
        ('Type', '<b>Emergency</b> or <b>Drill</b>. Not shown on a preview.'),
        ('Duration', 'How long the roll call has run, or ran. Not shown on a preview.'),
        ('Started', 'The start time and the admin who started the roll call, such as <b>11:48 am &middot; Mei '
         'Ling Wong</b>. A preview shows <b>Not run yet</b>.'),
        ('Ended', 'The end time and how the roll call ended (<a href="#br-03">BR-03</a>). Shown only after it ends.'),
        ('Site', 'The template&rsquo;s site.'),
        ('Start Time', 'Where the counting window starts (<a href="#br-05">BR-05</a>), with the date when it is '
         'not today. Below it, the template&rsquo;s Start Time, such as <b>24 hours ago</b> or <b>From 07:00</b>.'),
        ('Entrance Doors / Exit Doors', 'The template&rsquo;s Entrance Doors and Exit Doors, by name.'),
        ('Check-in', '<b>Allowed in Sentritec Pass</b> or <b>Not allowed</b>.'),
        ('Notified', 'The users under Select Who To Notify, or <b>No one</b>.'),
    ], ['Field', 'Shows']),
 ],
 'fr9': [
    ('Add person form', 'The fields of the Add person dialog. A missing required field is outlined in red; there '
     'is no helper text.', [
        ('Search users and temp key holders&hellip;', 'Text', 'No', 'Empty', 'Matches name, email and host. Shows '
         'at most eight people, none of them already on the list or under To add.'),
        ('To add', 'List', 'Yes', 'Empty', 'At least one person.'),
        ('Name', 'Text', 'With Add by name', 'The search text', 'Spaces at the start and end are removed.'),
        ('Note', 'Text', 'No', 'Empty', 'Shown on the row as <b>Note: &lt;note&gt;</b>.'),
        ('Status', 'Choice<div class="enum-vals">(Unknown &middot; Safe)</div>', 'Yes', 'Unknown', 'Applies to '
         'everyone under To add.'),
    ], DM_HEAD),
 ],
 'fr11': [
    ('Exported CSV', 'One row per person on the roll call, with these columns.', [
        ('Roll Call Type', '<b>Emergency</b> or <b>Drill</b>.'),
        ('Name', 'First and last name, or the typed name.'),
        ('Person', '<b>User</b>, <b>Temp key</b> or <b>Added by name</b>.'),
        ('Groups / Host / Note', 'A user&rsquo;s groups, or <b>&mdash;</b>. For a temp key holder, the host and the '
         'purpose of the visit, such as <b>Host: Aisyah Razali &middot; Acme Suppliers</b>. For a typed name, its '
         'note.'),
        ('Last Location / Building / Floor', 'The door of Last Location, and its building and floor.'),
        ('Last Seen', 'Date and time, or <b>Never seen</b>.'),
        ('Status', '<b>Unknown</b>, <b>Not on site</b> or <b>Safe</b>.'),
        ('Status Set By / Status Set At', 'What set the status and when (<a href="#br-12">BR-12</a>). A mark or an '
         'added person also names the admin.'),
        ('Added By', 'For an added person, the admin and the time.'),
        ('From', 'For a moved person, the roll call they moved from.'),
    ], ['Column', 'Holds']),
 ],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('Order of roll calls on the Records tab',
     'Running roll calls are listed first, then ended ones. Within each, the most recently started is first.'),
    ('What a roll call keeps from its template',
     'A roll call keeps a copy of its template&rsquo;s settings from the moment it starts. Editing or deleting '
     'the template afterwards does not change the roll call.'),
    ('Roll call Status',
     '<ul><li><b>Running</b> &mdash; an admin started the roll call (<a href="#fr-06">FR-06</a>); door events and '
     'Sentritec Pass taps still set statuses.</li>'
     '<li><b>Ended</b> &mdash; the roll call stopped; see <a href="#br-15">BR-15</a> for what still changes. Ended '
     'shows how:<ul>'
     '<li><b>Ended by &lt;admin&gt;</b> &mdash; an admin clicked <b>End Report</b> (<a href="#fr-10">FR-10</a>).</li>'
     '<li><b>Ended by a new roll call &middot; &lt;admin&gt;</b> &mdash; an admin started a roll call of the same '
     'Type on the site (<a href="#br-10">BR-10</a>).</li>'
     '<li><b>Ended by an emergency roll call</b> &mdash; an admin started an Emergency on the site while this '
     'Drill was running (<a href="#br-10">BR-10</a>).</li></ul></li></ul>'
     'Nothing else ends a roll call: it has no time limit, and a lockdown never starts or ends one. A roll call '
     'never locks or unlocks a door.'),
 ],
 'fr2': [
    ('Template Status',
     '<ul><li><b>&lt;Type&gt; running &middot; &lt;elapsed time&gt;</b>, such as <b>Emergency running &middot; '
     '00:12:03</b> &mdash; a roll call from the template is running; the row shows <b>View the running roll '
     'call</b>.</li>'
     '<li><b>Last run (&lt;Type&gt;) &lt;date and time&gt;</b> &mdash; the template has run, and no roll call from '
     'it is running; the row shows <b>Run roll call</b>.</li>'
     '<li><b>Never run</b> &mdash; no roll call has started from the template; the row shows <b>Run roll '
     'call</b>.</li></ul>'
     'The Status filter offers <b>Running</b>, <b>Has run</b> and <b>Never run</b>. A roll call from another '
     'template on the same site does not change this Status.'),
 ],
 'fr3': [
    ('Where the counting window starts',
     'The Start Time is where a roll call&rsquo;s counting window starts. Start Time Format sets how it is worked '
     'out:'
     '<ul><li><b>Hours Ago</b> &mdash; that many hours before the roll call starts: 4, 8, 12 or 24. The default is '
     '24.</li>'
     '<li><b>Time of Day</b> &mdash; the latest time before the roll call starts with that time of day: today if '
     'the roll call starts after it, otherwise yesterday. A roll call that starts exactly at that time counts from '
     'the day before.</li></ul>'
     'The time of day is in the template&rsquo;s Timezone. Every other time in the module shows in the time zone of '
     'the admin&rsquo;s device.'
     '<blockquote class="dev-note"><b>Note for developers:</b> the prototype works out Time of Day in the time zone '
     'of the admin&rsquo;s device, not the template&rsquo;s Timezone. Use the template&rsquo;s Timezone.</blockquote>'
     '<div style="margin-top:10px"><b>Example:</b> Tower A Evacuation uses Time of Day, 07:00. Started at 9:00 AM, '
     'the roll call counts from 7:00 AM today. Started at 6:00 AM, it counts from 7:00 AM yesterday.</div>'),
    ('A door is an Entrance Door or an Exit Door, not both',
     'In one template, a door is checked under Entrance Doors or under Exit Doors, never both. Another template '
     'can use the same door either way.'),
 ],
 'fr4': [
    ('Deleting a template',
     'Deleting a template never changes a roll call started from it. Its roll calls remain on the Records tab with '
     'the settings they started with, and a running one keeps running.'),
 ],
 'fr6': [
    ('Who is notified',
     'When a roll call starts, every user under Select Who To Notify receives an app push notification and an '
     'email. The template has no setting for the channel.'
     '<ul><li>Each notification starts with <b>Emergency:</b> or <b>Drill:</b>, by the roll call&rsquo;s Type.</li>'
     '<li>Not yet settled: the rest of what the notification says. Aisyah Razali settles it.</li>'
     '<li>A prompt in Sentritec Pass to the people on the roll call is for a later phase.</li></ul>'),
    ('Type of a roll call',
     'A roll call is an Emergency or a Drill. The Type is set when the roll call starts and never changes.'
     '<ul><li><b>Emergency</b> &mdash; started by <b>Run</b>, <b>Run roll call</b>, the preview&rsquo;s <b>Run</b> '
     'or the <b>Start roll call</b> icon.</li>'
     '<li><b>Drill</b> &mdash; started by More actions &rsaquo; <b>Run as drill</b>.</li></ul>'
     'An Emergency outranks a Drill on the same site (<a href="#br-10">BR-10</a>). '
     'The Type shows on the report, in the Records Type column and filter, in the export, and in the '
     'template&rsquo;s Status.'),
    ('One running roll call per site',
     'Whether a roll call starts, by what is running on the template&rsquo;s site at that moment:'
     + dtable(['Running on the site', 'The admin starts', 'Result'], [
         ['Nothing', 'Any', 'The roll call starts.'],
         ['Emergency', 'Emergency', 'The roll call starts once the admin confirms. The running roll call ends.'],
         ['Drill', 'Drill', 'The roll call starts once the admin confirms. The running roll call ends.'],
         ['Drill', 'Emergency', 'The Emergency starts once the admin confirms. The drill ends.'],
         ['Emergency', 'Drill', 'The drill does not start.'],
     ]) +
     '<div style="margin-top:10px">A roll call on another site never affects this. Each site can run one roll call '
     'at the same time as the others. Everyone on the list of the roll call that ends moves to the new one '
     '(<a href="#br-11">BR-11</a>).</div>'),
 ],
 'fr7': [
    ('Who is on a roll call',
     'A person is on a roll call&rsquo;s list for any of these reasons, and is listed once:'
     '<ol><li><b>Inside at the start</b> &mdash; the person&rsquo;s latest granted read at an Entrance Door, between '
     'the Start Time (<a href="#br-05">BR-05</a>) and the moment the roll call starts, is at the door&rsquo;s entry '
     'reader. Either of these, later in that time, takes the person out:<ul>'
     '<li>a granted read at an Entrance Door&rsquo;s exit reader;</li>'
     '<li>any read at a door on another site.</li></ul>'
     'A read made while a roll call was running on the site never takes anyone out.</li>'
     '<li><b>Read on the site</b> &mdash; any read at any reader on the site, granted or not, from the start of the '
     'status window (<a href="#br-12">BR-12</a>) to the end of the roll call.</li>'
     '<li><b>Added by an admin</b> (<a href="#fr-09">FR-09</a>).</li>'
     '<li><b>Moved from an ended roll call</b> &mdash; everyone on the list of a roll call this one ended '
     '(<a href="#br-10">BR-10</a>). Their marks do not move with them.</li></ol>'
     'Users and temp key holders are listed alike.'
     '<blockquote class="reader-note"><b>Note:</b> People who enter without using their card at an Entrance Door are '
     'not on the list, unless they use a card later or an admin adds them.</blockquote>'
     '<div style="margin-top:10px"><b>Example:</b> Ali came in at Main Lobby Entrance at 8:42 AM. During the Tower A '
     'Evacuation drill at 9:10 AM he went out by its exit reader, and came back in without using his card. He is still on the '
     '11:48 AM roll call, because his exit read was made while the drill was running. A person who came in at Main '
     'Lobby Entrance and went out by its exit reader with no roll call running is not on it '
     '(<a href="#fig-1">Figure 1</a>).</div>'),
    ('Status of a person',
     'A person&rsquo;s status is set by their latest event, by when the event happened. A person with no event is '
     'Unknown.'
     '<ul><li>Granted read at an Exit Door&rsquo;s exit reader ' + B + ' Safe.</li>'
     '<li>Tapping I&rsquo;m safe in Sentritec Pass, or Mark Safe ' + B + ' Safe.</li>'
     '<li>Any other read at a door on the site, granted or not ' + B + ' Unknown.</li>'
     '<li>Tapping I&rsquo;m not on site in Sentritec Pass, or Mark not on site ' + B + ' Not on site.</li>'
     '<li>Mark Unknown ' + B + ' Unknown.</li>'
     '<li>Added by an admin ' + B + ' the status the admin gave (<a href="#fr-09">FR-09</a>).</li></ul>'
     'Only events in the status window count. The window runs from 10 minutes before the roll call starts to its '
     'end. The window never starts before the moment an admin last ended a roll call on the site.'
     '<ul><li>A Sentritec Pass tap counts only on the roll call it was made for, only while Allow Sentritec Pass '
     'users to mark themselves Safe is checked, and only until that roll call ends.</li>'
     '<li>A mark or an added person counts only on its own roll call.</li>'
     '<li>A read after the roll call ends does not count. A mark or an added person after the end does '
     '(<a href="#br-15">BR-15</a>).</li>'
     '<li>Every event is kept with what set it, when it happened and when it arrived.</li></ul>'
     'What each status means:'
     '<ul><li><b>Unknown</b> &mdash; the person has no event, or their latest event leaves them Unknown; the person '
     'needs action, and the row shows <b>Mark Safe</b>.</li>'
     '<li><b>Not on site</b> &mdash; the person is reported away from the site; no action is needed.</li>'
     '<li><b>Safe</b> &mdash; the person is reported safe; no action is needed.</li></ul>'
     '<div style="margin-top:10px"><b>Example:</b> Ali taps I&rsquo;m safe at 12:02 PM. His card is then read at '
     'Finance &amp; Legal Entry at 12:05 PM. He is Unknown again, because the read is his latest event.</div>'
     '<div style="margin-top:10px">Not yet settled:</div><ul>'
     '<li>Whether a read at an Exit Door that has no exit reader, such as Loading Bay Door, sets Safe. Aisyah Razali '
     'settles it.</li>'
     '<li>Whether a roll call ended by <b>Start new</b> counts as ended by an admin for the status window. Aisyah '
     'Razali settles it.</li></ul>'
     '<blockquote class="dev-note"><b>Note for developers:</b> the prototype sets Safe on a granted read at an Exit '
     'Door unless the read is at an entry reader, so a read at Loading Bay Door sets Safe. For the status window, it '
     'counts only a roll call ended with <b>End Report</b>.</blockquote>'),
    ('Last Location and Last Seen',
     '<ul><li><b>Last Location</b> &mdash; the door of the person&rsquo;s latest read, granted or not, at any door on '
     'any site, from the Start Time (<a href="#br-05">BR-05</a>) to the end of the roll call.</li>'
     '<li><b>Last Seen</b> &mdash; when that read happened. <b>Never seen</b> when there is no such read.</li></ul>'
     'A Sentritec Pass tap, a mark or being added changes neither value.'),
    ('Order of people',
     'Unknown people are listed first, then Not on site, then Safe. Within each status, the most recently seen '
     'person is first, and people never seen are last.'
     '<ul><li>The order is set when the report opens, when the view or Groups change, and when the admin clicks '
     '<b>Refresh</b>.</li>'
     '<li>Until the next of those, every row remains where it is, and a person new to the list is added at the '
     'end.</li>'
     '<li>In a status view, a row the admin marks remains, showing its new status. A row whose status changes '
     'any other way leaves the view.</li></ul>'),
 ],
 'fr10': [
    ('What changes after a roll call ends',
     'An ended roll call keeps its list. A read or a Sentritec Pass tap after the end no longer changes a status.'
     '<ul><li>Admins can still mark people (<a href="#fr-08">FR-08</a>) and add people '
     '(<a href="#fr-09">FR-09</a>).</li>'
     '<li>Duration stops at the end.</li></ul>'),
 ],
}

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('email', 'Notification'), ('ok', 'End point'), ('alt', 'Other outcome')]

FOOTER = ''

# Page shell: shared by every draft SRS, in toolkit/srs/srs_page.py. No edits needed below.
srs_engine.build(globals())
