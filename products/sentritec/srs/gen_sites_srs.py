#!/usr/bin/env python3
"""Sites SRS generator.

Run from products/sentritec/srs:
    python gen_sites_srs.py org-admin-sites-srs.html --inline
Screenshots: python capture_srs_ui.py sites (after a vite build).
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
from _glossary import glossary              # one glossary for every SRS
from _concept_figures import sites_figures  # the module box figures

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

MODULE = 'Sites'
FR_PREFIX = 'FR'
DOC_TITLE = 'ST021026-5 - Sentritec One - (Sites) SRS'
DOC_TITLE_PLAIN = 'ST021026-5 - Sentritec One - (Sites) SRS'
from last_updated import TOKEN as LAST_UPDATED   # the generator fills in the date and time
BYLINE = ('Prepared (by Siti Aisyah) 02/10/2026; Last Updated ' + LAST_UPDATED + '. '
          'Sources: the prototype, and decisions agreed with Aisyah Razali on 06/10/2026 and 23/10/2026')

B = '→'                                   # arrow used in alternate and error paths
# No KIV marking: an unsettled point is written as ordinary prose, naming what
# is undecided. The helper is a no-op, kept only so an older copy still runs.
KIV = lambda t: t

# ---------------------------------------------------------------- 1 Introduction
PURPOSE = ('This document specifies the Sites module of Sentritec One: the sites, buildings and floors an '
           'organisation controls, and the floor plans that show where each door is.')
SCOPE_INTRO = ('<a href="#fig-1">Figure 1</a> shows how sites, buildings, floors and doors fit together '
               '(<a href="#br-01">BR-01</a>).')
SCOPE = [
    '<b>Structure</b> (<a href="#fr-01">FR-01</a>, <a href="#fr-03">FR-03</a>, <a href="#fr-07">FR-07</a>): '
    'the tree of sites, buildings and floors, searching it, and the overview of the selected site, building or '
    'floor.',
    '<b>Sites and buildings</b> (<a href="#fr-02">FR-02</a>, <a href="#fr-04">FR-04</a>, '
    '<a href="#fr-05">FR-05</a>, <a href="#fr-09">FR-09</a>): adding, editing and deleting them, with a '
    'site&rsquo;s address, map pin and boundary, and a building&rsquo;s address, geofence and Wi-Fi allow-list.',
    '<b>Floors and floor plans</b> (<a href="#fr-06">FR-06</a>, <a href="#fr-08">FR-08</a>, '
    '<a href="#fr-09">FR-09</a>): renaming, adding, reordering and deleting floors, uploading a floor plan, and '
    'marking where each door is on the floor plan.',
]
# What the Sites page shows but another module sets: (item, where it is set, where it is specified).
DOORS_SRS = '<a href="org-admin-doors-access-levels-srs.html">Doors &amp; Access Levels SRS</a>'
SCOPE_ELSEWHERE = [
    ('A door and its reader', 'Doors module', f'{DOORS_SRS}; <a href="#br-14">BR-14</a>'),
    ('Whether a door is an emergency exit', 'Doors module', f'{DOORS_SRS}; <a href="#br-12">BR-12</a>'),
    ('Whether the Sentritec Pass app must be inside the building&rsquo;s geofence',
     'Settings &rsaquo; Mobile Restriction &rsaquo; Geofencing', '<a href="#br-07">BR-07</a>'),
    ('Whether the Sentritec Pass app must be on a network in the building&rsquo;s Wi-Fi allow-list',
     'Settings &rsaquo; Mobile Restriction &rsaquo; WiFi Networks', '<a href="#br-08">BR-08</a>'),
]
# Every SRS shares one glossary — see products/sentritec/srs/_glossary.py.
GLOSSARY = glossary()

# ---------------------------------------------------------------- 2 System Overview
PERSPECTIVE = ('Sentritec One is the web portal organisations use to manage access control. The Sites module is '
               'where an admin records the organisation&rsquo;s sites, buildings and floors, and marks where each '
               'door is on its floor plan.')
OVERVIEW_SHOT = None
ROLES = [
    ('User Admin', '<ul style="margin:0;padding-left:18px"><li>Adds, edits and deletes sites, buildings and floors</li>'
                   '<li>Sets a building&rsquo;s geofence</li>'
                   '<li>Adds Wi-Fi networks to a building&rsquo;s Wi-Fi allow-list, and removes one</li>'
                   '<li>Uploads a floor plan for each floor</li>'
                   '<li>Marks where each door is on its floor plan, with a pin</li></ul>'),
    ('Normal user', '<ul style="margin:0;padding-left:18px"><li>Does not use the Sites page</li>'
                    '<li>Unlocks a door from the Sentritec Pass app only inside the geofence of the door&rsquo;s '
                    'building, while Geofencing is on and the user is not exempted (<a href="#br-07">BR-07</a>)</li>'
                    '<li>Unlocks a door from the Sentritec Pass app only on a network in the Wi-Fi allow-list of the '
                    'door&rsquo;s building, while WiFi Networks is on and the user is not exempted (<a href="#br-08">BR-08</a>)</li></ul>'),
]
CONSTRAINTS = [
    'Web only.',
]

# ---------------------------------------------------------------- 3 Module Specification
MODULE_QUESTION = 'Where is each door?'
MODULE_INTRO = (
    '<p class="body">Every door belongs to one fixed structure: a site contains buildings, a building contains '
    'floors, and a floor contains doors. A floor can have a floor plan. Each pin on the plan marks where one of the floor&rsquo;s doors is.</p>'
    '<p class="body" style="margin-top:10px">For example, at KL HQ:</p>'
    '<ul class="body" style="margin-top:4px">'
    '<li><b>KL HQ — Menara TechHub</b> is the site. Its map pin and boundary show where it is, and restrict '
    'nothing.</li>'
    '<li><b>Tower A</b> is a building. While Geofencing is on, Ali can unlock its doors from the Sentritec Pass '
    'app only inside its geofence.</li>'
    '<li><b>Level 8 — HR &amp; People Ops</b> is a floor. Its plan shows Level 8 Fire Exit as a green pin, '
    'because that door is an emergency exit.</li></ul>'
)
CONCEPT_FIGURES = sites_figures()
MODULE_PURPOSE = ('To give the admin one place to record the organisation&rsquo;s sites, buildings and floors, '
                  'and to show where each door is on its floor.')
_ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
ACTORS = [
    ('User Admin', 'View', 'The tree, the overview of the selected site, building or floor, and the floor plans.'),
    ('User Admin', 'Create / edit', 'Sites, buildings and floors, floor plans, and where each door is placed on '
                                    'its floor plan.'),
    ('User Admin', 'Delete', 'A site, building or floor, after a confirmation.'),
]

# ---------------------------------------------------------------- diagrams, one per FR
figures = []

# FR-01 to FR-07 are views or straight form submits — no flow diagram.
for _k in range(1, 8):
    figures.append(dict(id=f'fr{_k}', svg=None))

f = Flow(['Admin', 'System'], 5)
f.n('open', 0, 0, ['Manage doors opened', 'doors on this floor listed'], 'start')
f.n('click', 1, 0, ['Plan clicked'])
f.n('pin', 2, 1, ['Next door pinned', 'first one not placed'], 'system')
f.n('more', 3, 1, ['Doors left to place?'], 'decision')
f.n('save', 4, 0, ['Save clicked', 'pins and markers stored'], 'ok')
f.e('open', 'click'); f.e('click', 'pin'); f.e('pin', 'more')
f.e('more', 'click', 'yes', kind='alt'); f.e('more', 'save', 'no')
figures.append(dict(id='fr8', svg=f.render('Each click on the plan pins the next door that is not placed, until '
                                           'no door is left and the admin clicks Save.')))

f = Flow(['Admin', 'System'], 5)
f.n('menu', 0, 0, ['Delete clicked', 'site · building · floor'], 'start')
f.n('ask', 1, 1, ['Confirmation shown', 'counts what goes with it'], 'system')
f.n('sure', 2, 0, ['Name typed and', 'delete confirmed?'], 'decision')
f.n('gone', 3, 1, ['Location removed', 'with everything below it'], 'system')
f.n('keep', 3, 0, ['Nothing deleted'], 'alt')
f.n('done', 4, 0, ['Parent selected'], 'ok')
f.e('menu', 'ask'); f.e('ask', 'sure'); f.e('sure', 'gone', 'yes')
f.e('sure', 'keep', 'cancel', kind='alt'); f.e('gone', 'done')
figures.append(dict(id='fr9', svg=f.render('The confirmation counts what is deleted with the location; confirming '
                                           'removes it and everything below it, and Cancel deletes nothing.')))

# ---------------------------------------------------------------- FR definitions
FRS = {
 'fr1': dict(fid='FR-01', name='View sites',
    claim='An admin can see the organisation&rsquo;s sites, buildings and floors in a tree, search it, and '
          'select any of them. For a selected site, the right pane shows the counts of its buildings, doors, '
          'devices and users, a map of the site, and a Details panel with its address, access methods, created '
          'date and coordinates.',
    actor='User Admin',
    surface='Web',
    trigger='The admin opens <b>Sites</b> from the sidebar.',
    pre=['The admin is signed in and has permission to view the Sites module.'],
    steps=['Admin opens Sites. The first site is selected.',
           'Admin may type in <b>Search sites, buildings, floors…</b> to narrow the tree.',
           'Admin selects a site, a building (<a href="#fr-03">FR-03</a>) or a floor '
           '(<a href="#fr-07">FR-07</a>) in the tree.',
           'Admin may click a building on the map to select it.',
           'Admin may click the <b>Doors</b>, <b>Devices</b> or <b>Users</b> count to open that page.'],
    post='&mdash;',
    alt=[f'No sites yet {B} the page shows <b>No sites yet</b> with <b>Add your first site</b> in place of the tree.',
         f'The search matches nothing {B} the tree shows <b>No matches for &ldquo;&lt;search&gt;&rdquo;</b>.',
         f'The site has a boundary {B} the map shows the area outside it in grey, and the boundary as a dashed line.',
         f'No building in the site has a geofence {B} the map shows the site&rsquo;s pin with its name, city, number '
         f'of buildings and number of doors.',
         f'The <b>Doors</b>, <b>Devices</b> or <b>Users</b> count is 0 {B} that count cannot be clicked.',
         f'Admin clicks the close icon on the Details panel {B} the panel hides.',
         f'Admin clicks the <b>Show details</b> icon {B} the Details panel opens again.']),

 'fr2': dict(fid='FR-02', name='Add or edit a site',
    claim='An admin can add a site, or edit one: its name, address, map pin and boundary, and whether Bluetooth '
          'Unlock and Remote Unlock are allowed at the site. The map pin and the boundary show where the site is '
          '(<a href="#br-04">BR-04</a>).',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Add Site</b>, or <b>Edit site</b> in the selected site&rsquo;s '
            '<b>More actions</b> menu.',
    pre=['The admin is on the Sites page. To edit, a site is selected.'],
    steps=['Admin clicks <b>Add Site</b> or <b>Edit site</b>.',
           'Admin enters the <b>Site Name</b>.',
           'Admin may type at least three characters in <b>Search address</b> and select a result. The address, <b>Latitude</b> and '
           '<b>Longitude</b> are filled in.',
           'Admin may enter or change the address, <b>Latitude</b> and <b>Longitude</b>.',
           'Admin may drag the pin on the map, and click the map to add boundary points.',
           'Admin may toggle off <b>Bluetooth Unlock</b> or <b>Remote Unlock</b>.',
           'Admin clicks <b>Create</b> or <b>Save</b>.'],
    post='The site has its new details, and the tree shows it.',
    alt=[f'Latitude or Longitude is changed {B} the address fields are looked up again and replaced.',
         f'<b>Latitude</b> and <b>Longitude</b> are both empty {B} the dialog shows no map, and the site is saved '
         f'without a map pin.',
         f'The boundary has fewer than three points {B} the site is saved without a boundary.',
         f'Admin clicks <b>Clear boundary</b> {B} every boundary point is removed.',
         f'Admin clicks <b>Cancel</b> or the close icon {B} the dialog closes and nothing is saved.'],
    err=[f'<b>Site Name</b> is empty {B} the field is outlined in red and nothing is saved.',
         f'Only one of <b>Latitude</b> and <b>Longitude</b> is entered {B} the empty field is outlined in red.',
         f'A latitude outside &minus;90 to 90, or a longitude outside &minus;180 to 180 {B} the field is outlined '
         f'in red.']),

 'fr3': dict(fid='FR-03', name='View a building',
    claim='An admin can select a building to see the counts of its floors, doors, devices and users, a drawing '
          'of the building with one slab per floor, and a Details panel with its address, Wi-Fi '
          'allow-list, created date, coordinates and geofence radius.',
    actor='User Admin',
    surface='Web',
    trigger='The admin selects a building in the tree, or on the site map.',
    pre=['The building exists.'],
    steps=['Admin selects a building. The tree shows its floors.',
           'Admin may click a floor&rsquo;s slab, or select the floor in the tree, to open it '
           '(<a href="#fr-07">FR-07</a>).',
           'Admin may open the building&rsquo;s <b>More actions</b> menu: <b>Edit building</b> '
           '(<a href="#fr-04">FR-04</a>), <b>Manage floors</b> (<a href="#fr-06">FR-06</a>) or '
           '<b>Delete building</b> (<a href="#fr-09">FR-09</a>).'],
    post='&mdash;',
    alt=[f'The building has no floors {B} the page shows no floor drawing and no Details panel.',
         f'The building has no geofence {B} the Details panel shows no <b>Coordinates</b> or <b>Geofence radius</b>.',
         f'The building has no address {B} the Details panel shows no <b>About</b> section.',
         f'WiFi Networks is off in Settings &rsaquo; Mobile Restriction {B} the Wi-Fi allow-list section is hidden.',
         f'The allow-list is empty {B} the section shows <b>No networks assigned. Mobile unlocks will rely on the '
         f'geofence alone.</b>']),

 'fr4': dict(fid='FR-04', name='Add or edit a building',
    claim='An admin can add a building to a site, or edit one: its name, address, map pin, geofence radius and '
          'the registered Wi-Fi networks it allows. A new building also gets its first floors.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Add building</b> on the selected site, or <b>Edit building</b> in the selected '
            'building&rsquo;s <b>More actions</b> menu.',
    pre=['The site exists. To edit, a building is selected.'],
    steps=['Admin clicks <b>Add building</b> or <b>Edit building</b>. A new building starts with the '
           'site&rsquo;s address and coordinates.',
           'Admin enters the <b>Building Name</b>.',
           'Admin may type at least three characters in <b>Search address</b> and select a result, or enter the address, <b>Latitude</b> and <b>Longitude</b>.',
           'Admin may enter the <b>Geofence radius</b> in meters.',
           'When adding, Admin enters the <b>Number of floors</b>.',
           'Admin may select networks in <b>Wi-Fi restriction</b>.',
           'Admin clicks <b>Create</b> or <b>Save</b>.'],
    post='The building has its new details under its site. A new building has its floors, named Level 1 to '
         'Level N.',
    alt=[f'<b>Geofence radius</b> is empty {B} the building is saved with a radius of 100 meters, the organisation '
         f'default.',
         f'<b>Latitude</b> and <b>Longitude</b> are both empty {B} the building is saved without a geofence, and '
         f'the site map does not show it.',
         f'<b>Number of floors</b> is zero, negative or empty {B} the field shows 1.',
         f'<b>Number of floors</b> has a decimal {B} it is rounded down, such as 2.5 to 2.',
         f'The building is edited {B} <b>Number of floors</b> is hidden.',
         f'Admin clicks <b>Cancel</b> or the close icon {B} the dialog closes and nothing is saved.'],
    err=[f'<b>Building Name</b> is empty {B} the field is outlined in red and nothing is saved.',
         f'Only one of <b>Latitude</b> and <b>Longitude</b> is entered, or one is out of range {B} the field is '
         f'outlined in red.',
         f'<b>Geofence radius</b> is zero or less {B} the field is outlined in red.']),

 'fr5': dict(fid='FR-05', name='Add or remove a Wi-Fi network',
    claim='An admin can add registered Wi-Fi networks to a building&rsquo;s Wi-Fi allow-list, and remove one. '
          'A network is registered in Settings, not on the Sites page.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Add</b> in the Wi-Fi allow-list section of a building&rsquo;s Details panel, or '
            'the remove icon on a network.',
    pre=['The building is selected.', 'WiFi Networks is on in Settings &rsaquo; Mobile Restriction.'],
    steps='<b>ADD</b><ol>'
          '<li>Admin clicks <b>Add</b>. The <b>Add Wi-Fi</b> dialog lists the registered networks the building '
          'does not allow yet.</li>'
          '<li>Admin may search by SSID or BSSID.</li>'
          '<li>Admin checks one or more networks, or checks the box above the list to check them all.</li>'
          '<li>Admin clicks <b>Create</b>. Each network is shown in the allow-list.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">REMOVE</b><ol>'
          '<li>Admin clicks the remove icon on a network in the allow-list. The network is removed at once, '
          'without a confirmation.</li>'
          '</ol>',
    post='The allow-list contains the added networks, and no longer contains a removed one.',
    alt=[f'No network is checked {B} <b>Create</b> is disabled.',
         f'Every registered network is already allowed {B} the dialog shows <b>No networks to add</b>.',
         f'Admin clicks <b>Cancel</b> or the close icon {B} the dialog closes and nothing is added.']),

 'fr6': dict(fid='FR-06', name='Manage floors',
    claim='An admin can rename a floor, give it a short tag, and upload, replace or remove its floor plan: one '
          'floor at a time in Edit floor, or every floor of a building at once in Manage floors. Manage floors '
          'also adds, deletes and reorders floors.',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Edit floor</b> in a floor&rsquo;s <b>More actions</b> menu, or <b>Manage '
            'floors</b> in a building&rsquo;s <b>More actions</b> menu.',
    pre=['The floor or building is selected.'],
    steps='<b>EDIT FLOOR</b><ol>'
          '<li>Admin clicks <b>Edit floor</b>.</li>'
          '<li>Admin changes the <b>Floor name</b> or <b>Tag</b>.</li>'
          '<li>Admin may click the floor plan area to upload a plan, or click <b>Replace</b> or <b>Remove</b>.</li>'
          '<li>Admin clicks <b>Save</b>.</li>'
          '</ol>'
          '<b style="display:block;margin-top:18px">MANAGE FLOORS</b><ol>'
          '<li>Admin clicks <b>Manage floors</b>. Each floor is a card with its tag, name and plan.</li>'
          '<li>Admin may click the add icon to add a floor, the delete icon to delete one, or drag a card&rsquo;s '
          'handle to reorder.</li>'
          '<li>Admin may drop images on the upload area and drag each one onto a card, or drop an image on a card '
          'directly.</li>'
          '<li>Admin may change any tag or name.</li>'
          '<li>Admin clicks <b>Save</b>. Nothing is saved before this step.</li>'
          '</ol>',
    post='The floors have their new names, tags, order and plans. A deleted floor no longer exists.',
    alt=[f'Nothing is changed in Edit floor {B} <b>Save</b> is disabled.',
         f'A floor has no tag when Manage floors opens {B} the card shows a tag made from its name, such as '
         f'<b>G</b> for Ground or <b>B2</b> for Basement 2, and Save stores it.',
         f'Admin clicks the order icon in Manage floors {B} the cards are listed bottom to top instead of top to '
         f'bottom, or back.',
         f'Admin clicks <b>Cancel</b>, or the close icon in Manage floors {B} the dialog closes and nothing is '
         f'saved.',
         f'A tag or name is empty in Manage floors {B} the card and the empty field are outlined in red. '
         f'<b>Save</b> still saves the floor.'],
    err=[f'<b>Floor name</b> is empty in Edit floor {B} the field is outlined in red and <b>Save</b> is disabled.',
         f'The file is not a PNG, JPG or WEBP image {B} it is not uploaded.']),

 'fr7': dict(fid='FR-07', name='View a floor plan',
    claim='An admin can select a floor to see the counts of its doors, devices, users and emergency exits, and its '
          'floor plan with a pin for each door placed on it. A green pin is an emergency exit. Clicking a pin '
          'shows that door&rsquo;s device, auto-lock delay, schedules and access levels.',
    actor='User Admin',
    surface='Web',
    trigger='The admin selects a floor in the tree, or clicks its slab on a building (<a href="#fr-03">FR-03</a>).',
    pre=['The floor exists.'],
    steps=['Admin selects a floor. The plan shows a pin for each placed door, and the legend <b>Door</b> and '
           '<b>Emergency exit</b>.',
           'Admin may click a pin. The door&rsquo;s card opens beside the plan.',
           'Admin may click <b>Manage doors</b> to place the floor&rsquo;s doors (<a href="#fr-08">FR-08</a>).'],
    post='&mdash;',
    alt=[f'The floor has no plan {B} the page shows <b>No floor plan uploaded</b> with a <b>Manage doors</b> button.',
         f'Some doors are not placed {B} the count beside <b>Manage doors</b> shows, for example, <b>1 of 2 doors '
         f'placed</b>, in amber.',
         f'The floor has no doors {B} the count shows <b>No doors on this floor</b>.',
         f'The door is an emergency exit {B} its card shows <b>Emergency exit</b> under the door&rsquo;s name.',
         f'Admin clicks the same pin again, or the close icon on the card {B} the card closes.']),

 'fr8': dict(fid='FR-08', name='Place doors on a floor plan',
    claim='An admin can pin each of the floor&rsquo;s doors at its place on the floor plan, move a pin, remove '
          'it, and give it a short marker. The list shows the floor&rsquo;s doors '
          '(<a href="#br-14">BR-14</a>).',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Manage doors</b> on the floor plan, or in the floor&rsquo;s <b>More actions</b> '
            'menu.',
    pre=['The floor is selected.'],
    steps=['Admin clicks <b>Manage doors</b>. Each door is listed as <b>Placed</b> or <b>Not placed</b>.',
           'Admin may upload a plan when the floor has none, or click <b>Replace plan</b> or <b>Remove plan</b>.',
           'Admin clicks the plan. The next door that is not placed is pinned there.',
           'Admin may click a door in the list to place it next, drag a pin to move it, or click '
           '<b>Remove pin</b>.',
           'Admin may type a marker of up to 4 characters in a door&rsquo;s circle in the list.',
           'Admin clicks <b>Save</b>.'],
    post='Each door has its new place and marker on the floor plan.',
    alt=[f'No door has a marker {B} <b>Reset</b> is disabled.',
         f'Admin clicks <b>Reset</b> {B} every marker returns to the door&rsquo;s number in the list.',
         f'The floor has no doors {B} the list shows <b>No doors on this floor yet.</b>',
         f'Admin clicks <b>Cancel</b> or the close icon {B} the dialog closes and nothing is saved.'],
    err=[f'The file is not a PNG, JPG or WEBP image {B} it is not uploaded.']),

 'fr9': dict(fid='FR-09', name='Delete a site, building or floor',
    claim='An admin can delete a site, a building or a floor, with everything under it '
          '(<a href="#br-15">BR-15</a>).',
    actor='User Admin',
    surface='Web',
    trigger='The admin clicks <b>Delete site</b>, <b>Delete building</b> or <b>Delete floor</b> in the selected '
            'location&rsquo;s <b>More actions</b> menu.',
    pre=['The site, building or floor is selected.'],
    steps=['Admin clicks <b>Delete site</b>, <b>Delete building</b> or <b>Delete floor</b>.',
           'The confirmation names the location and counts what is deleted with it.',
           'Admin types the location&rsquo;s name in the confirmation.',
           'Admin clicks <b>Delete site</b>, <b>Delete building</b> or <b>Delete floor</b> to confirm.'],
    post='The location, and every location under it, no longer exists. The parent location is selected; after a '
         'site is deleted, the first site is selected.',
    alt=[f'A site is deleted {B} the confirmation counts its buildings and floors.',
         f'A building is deleted {B} the confirmation counts its floors.',
         f'A floor that has doors is deleted {B} the confirmation counts its doors.',
         f'The typed name does not match the location&rsquo;s name exactly {B} the delete button is disabled.',
         f'Admin clicks <b>Cancel</b> {B} the confirmation closes and nothing is deleted.']),
}

# ---------------------------------------------------------------- screenshots per FR
UI_DIR = 'ui/sites'
UI = {
 'fr1': [('01-site.webp', 'A site selected: the tree on the left; counts, the site map and the Details panel '
                          'on the right.', 'wide')],
 'fr2': [('02-edit-site.webp', 'Edit Site: the address, map pin and boundary, and the access methods.', '')],
 'fr3': [('03-building.webp', 'A building selected: one slab per floor, and the Details panel with its Wi-Fi '
                              'allow-list and geofence radius.', 'wide')],
 'fr4': [('04-add-building.webp', 'Add Building, starting with the site’s address and coordinates.', '')],
 'fr5': [('05-add-wifi.webp', 'Add Wi-Fi, listing the registered networks the building does not allow yet.', '')],
 'fr6': [('06-edit-floor.webp', 'Edit floor: name, tag and floor plan.', ''),
         ('06-manage-floors.webp', 'Manage floors: every floor of the building as a card.', '')],
 'fr7': [('07-floor-plan.webp', 'A floor plan with three doors placed; pin 3 is an emergency exit.', 'wide'),
         ('07-door-card.webp', 'The card for Level 8 Fire Exit, opened from its pin.', 'wide')],
 'fr8': [('08-manage-doors.webp', 'Manage doors: the floor plan with its pins, and the floor’s doors.', '')],
 'fr9': [('09-delete-site.webp', 'Deleting a site: the confirmation counts its buildings and floors.', ''),
         ('09-delete-floor.webp', 'Deleting a floor that has doors.', '')],
}

# ---------------------------------------------------------------- data model per FR
DATA_MODEL = {
 'fr2': [
    ('Site', 'One physical location of the organisation. A site groups buildings.', [
        ('Site Name', 'Text', 'Yes', '&mdash;', 'Not checked for duplicates. See <a href="#br-03">BR-03</a>.'),
        ('Address 1, Address 2, City, State, Postal Code, Country', 'Text', 'No', '&mdash;',
         'Filled in by Search address, or entered by hand.'),
        ('Latitude, Longitude', 'Number', 'No', '&mdash;',
         'Entered together. Latitude &minus;90 to 90, longitude &minus;180 to 180. The site&rsquo;s map pin; not a '
         'geofence. See <a href="#br-04">BR-04</a>.'),
        ('Boundary', 'List', 'No', '&mdash;',
         'Map points drawn by the admin. Saved only with at least three points. See <a href="#br-04">BR-04</a>.'),
        ('Bluetooth Unlock, Remote Unlock', 'Yes / No', 'Yes', 'Yes',
         'Whether the method is allowed at the site. See <a href="#br-05">BR-05</a>.'),
        ('Created', 'Date and time', 'Yes', 'On create', '&mdash;'),
    ]),
 ],
 'fr4': [
    ('Building', 'A structure at a street address inside a site. A building groups floors.', [
        ('Building Name', 'Text', 'Yes', '&mdash;', 'Not checked for duplicates. See <a href="#br-03">BR-03</a>.'),
        ('Site', 'Link to Site', 'Yes', 'The selected site', 'The direct parent.'),
        ('Address 1, Address 2, City, State, Postal Code, Country', 'Text', 'No', 'The site&rsquo;s address',
         'Filled in by Search address, or entered by hand.'),
        ('Latitude, Longitude', 'Number', 'No', 'The site&rsquo;s map pin',
         'Entered together. The centre of the geofence. Without them the building has no geofence.'),
        ('Geofence radius', 'Number', 'No', '100',
         'In meters, above zero. See <a href="#br-07">BR-07</a>.'),
        ('Wi-Fi allow-list', 'List', 'No', '&mdash;',
         'Links to registered Wi-Fi networks. See <a href="#br-08">BR-08</a>.'),
        ('Number of floors', 'Number', 'Yes', '1',
         'Add only. Creates the floors Level 1 to Level N.'),
        ('Created', 'Date and time', 'Yes', 'On create', '&mdash;'),
    ]),
 ],
 'fr6': [
    ('Floor', 'A level inside a building. A floor contains doors.', [
        ('Floor name', 'Text', 'Yes', '&mdash;', 'Not checked for duplicates. See <a href="#br-03">BR-03</a>.'),
        ('Tag', 'Text', 'No', '&mdash;', 'At most 4 characters, such as G, L8 or B2. Shown on the floor&rsquo;s slab.'),
        ('Building', 'Link to Building', 'Yes', 'The selected building', 'The direct parent.'),
        ('Order', 'Number', 'Yes', 'Top of the building', 'The floor&rsquo;s place in its building, set by dragging in Manage floors.'),
        ('Floor plan', 'Image', 'No', '&mdash;', 'A PNG, JPG or WEBP image.'),
        ('Created', 'Date and time', 'Yes', 'On create', '&mdash;'),
    ]),
 ],
 'fr8': [
    ('Door placement', 'What this module stores on a door. The door itself belongs to the Doors module.', [
        ('Place on plan', 'Two numbers', 'No', '&mdash;',
         'Across and down, each from 0 to 1 of the plan. Empty means Not placed. See <a href="#br-13">BR-13</a>.'),
        ('Marker', 'Text', 'No', 'The door&rsquo;s number in the Manage doors list', 'At most 4 characters. Shown on the pin.'),
        ('Emergency exit', 'Yes / No', 'Yes', 'No',
         'Set in the Doors module; shown here only. See <a href="#br-12">BR-12</a>.'),
    ]),
 ],
}

# ---------------------------------------------------------------- business rules per FR
RULES = {
 'fr1': [
    ('The structure is fixed',
     'Four levels, from largest to smallest: Site, Building, Floor, Door. A floor belongs to one building and a '
     'building to one site. A door belongs to at most one floor; it has none after its floor is deleted '
     '(<a href="#br-16">BR-16</a>). A level cannot contain another of the same level.'),
    ('How the counts are worked out',
     '<ul style="margin:0;padding-left:18px">'
     '<li><b>Buildings</b> — the buildings in the site.</li>'
     '<li><b>Floors</b> — the floors in the building.</li>'
     '<li><b>Doors</b> — the doors on a floor of the selected location, whether or not they are placed on its '
     'floor plan.</li>'
     '<li><b>Devices</b> — the same number as Doors.</li>'
     '<li><b>Users</b> — the users whose user groups are assigned an access level that covers at least one of '
     'those doors.</li>'
     '<li><b>Emergency exits</b> — the floor&rsquo;s doors marked as an emergency exit.</li></ul>'),
 ],
 'fr2': [
    ('Names are not checked for duplicates',
     'Two sites, two buildings in one site, or two floors in one building may have the same name, and the tree then '
     'shows two rows a reader cannot tell apart. Whether a duplicate is refused is not yet settled; Aisyah Razali '
     'settles it.'),
    ('A site’s map pin and boundary restrict nothing',
     'They only show where the site is. No unlock, credential or door is checked against them, and a site has no '
     'geofence. Geofencing belongs to '
     'each building; see <a href="#br-07">BR-07</a>.'),
    ('A site can only narrow the organisation’s unlock methods',
     'Bluetooth Unlock and Remote Unlock are on at a new site, and the admin can turn either off for that site. A '
     'method turned off for the whole organisation in Settings cannot be turned on at a site: its switch is '
     'disabled and shows <b>Disabled org-wide — enable in Access methods first.</b>'),
 ],
 'fr3': [
    ('How a floor’s slab is labelled',
     'The front of the slab shows the floor name up to its first &mdash;, &ndash;, : or &middot;, such as '
     '<b>Level 8</b>. A name longer than 14 characters is cut to 13 characters and &hellip;. The side shows the '
     'floor&rsquo;s tag, or its position when it has none. A slab is shaded when the floor has at least one door.'),
 ],
 'fr4': [
    ('A building’s geofence restricts app unlocks',
     'While Geofencing is on in Settings &rsaquo; Mobile Restriction, the Sentritec Pass app unlocks a door only for '
     'a user inside the geofence of the door&rsquo;s building. For example, Ali cannot unlock a Tower A door from '
     'the app while he is outside Tower A&rsquo;s geofence. A keycard, PIN or face at the reader is not checked '
     'against the geofence. A user or user group listed with <b>Exempt from GPS</b> in Settings &rsaquo; Mobile '
     'Restriction &rsaquo; <b>Exemptions</b> is not checked against the geofence either.'),
 ],
 'fr5': [
    ('A building’s Wi-Fi allow-list restricts app unlocks',
     'While WiFi Networks is on in Settings &rsaquo; Mobile Restriction, the Sentritec Pass app unlocks a door only '
     'from a phone connected to a network on the allow-list of the door&rsquo;s building. A keycard, PIN or face '
     'at the reader is not checked against the allow-list. A user or user group listed with <b>Exempt from '
     'WiFi</b> in Settings &rsaquo; Mobile Restriction &rsaquo; <b>Exemptions</b> is not checked against the '
     'allow-list either.'),
    ('Which networks can be added',
     'Any network registered in Settings &rsaquo; Mobile Restriction &rsaquo; WiFi Networks that the building does not '
     'allow yet. Settings holds the list of the organisation&rsquo;s networks; a network can be added to any '
     'number of buildings.'),
 ],
 'fr6': [
    ('Deleting a floor in Manage floors',
     'The delete icon on a card deletes the floor when Save is clicked, without a confirmation. Its doors are '
     'treated as in <a href="#br-16">BR-16</a>.'),
 ],
 'fr7': [
    ('What a pin shows',
     '<ul style="margin:0;padding-left:18px">'
     '<li><b>Label</b> — the door&rsquo;s marker. A door with no marker shows its number in the Manage doors list, '
     'such as <b>2</b>, whether or not the doors before it are placed.</li>'
     '<li><b>Colour</b> — purple for a door, green for an emergency exit.</li>'
     '<li><b>Tooltip</b> — the door&rsquo;s name, followed by &ldquo;· Emergency exit&rdquo; for an emergency '
     'exit.</li></ul>'),
    ('An emergency exit is set on the door',
     'Whether a door is an emergency exit is set with the <b>Emergency exit</b> checkbox when the door is added or '
     'edited in the Doors module. The floor plan shows it and cannot change it.'),
 ],
 'fr8': [
    ('A pin keeps its place when the plan changes',
     'A pin&rsquo;s place is stored as a share of the plan&rsquo;s width and height. A replaced plan shows every '
     'pin at the same share; a removed plan keeps the pins for the next plan.'),
    ('A door is added in the Doors module',
     'Manage doors lists only the doors already added to this floor. A door is added, moved to another floor or '
     'deleted in the Doors module.'),
 ],
 'fr9': [
    ('Deleting a location deletes every location under it',
     'Deleting a site deletes its buildings and their floors. Deleting a building deletes its floors. A deletion '
     'cannot be undone.'),
    ('Doors under a deleted location become unassigned',
     'Deleting a site, building or floor does not delete its doors. Each door loses its floor and becomes '
     'unassigned, and the confirmation says so. Each door can then be moved to another floor in the Doors module. The prototype does not do this yet: each door keeps the '
     'deleted floor, and the Sites page no longer shows it.'),
 ],
}

LEGEND = [('step', 'Actor action'), ('decision', 'Check'), ('system', 'System response'),
          ('ok', 'End point'), ('alt', 'Other outcome'), ('stop', 'Refused')]

FOOTER = f'Software Requirement Specification — {MODULE}, Sentritec One. [ version ], [ date ].'

# Page shell: shared by every draft SRS, in toolkit/srs/srs_page.py. No edits needed below.
srs_engine.build(globals())
