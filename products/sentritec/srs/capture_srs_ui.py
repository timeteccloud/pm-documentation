#!/usr/bin/env python3
"""
Capture the SRS screenshots from the running app.

The SRS method says screenshots come from the real application, never
from a mock-up. This drives headless Chrome over a static `vite build`,
crops each shot to the region that matters, and writes the WebP files
the generators read from `products/sentritec/srs/ui/<module>/`.

    cd frontend && npx vite build          # in the prototype repo (product.yml)
    python3 products/sentritec/srs/capture_srs_ui.py            # every shot
    python3 products/sentritec/srs/capture_srs_ui.py admins     # one module

Chrome's --screenshot grabs the whole viewport, so each SHOT names a
crop box in CSS pixels; Pillow does the cropping and the WebP encode.
Re-run after a UI change and commit the result — the point is that a
stale screenshot can be refreshed rather than redrawn by hand.

Requires: Chrome (found below), Pillow. No Playwright/Puppeteer.
"""
import http.server
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow is required: python -m pip install Pillow')

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import _product  # noqa: E402  product.yml: where the prototype repo is

ROOT = _product.REPO
DIST = _product.prototype_frontend() / 'dist'
UI = Path(__file__).resolve().parent / 'ui'
PORT = 4399

CHROME_CANDIDATES = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
]

# One entry per screenshot.
#   file  — output name, NN-what-it-shows.webp (NN = the FR it belongs to)
#   route — app path, served from the static build
#   crop  — (left, top, right, bottom) in CSS pixels, or None for the
#           whole viewport. Element shots are cropped, not full pages.
#   wait  — extra milliseconds before the shot, for a dialog or chart.
#   mark  — (left, top, right, bottom) in CSS pixels, relative to the
#           CROPPED image: draws the red box the SRS uses to point at the
#           control a trigger refers to. Omit for a plain shot.
#   steps — a list of JavaScript expressions run in order after the page
#           loads, each awaited, 0.9 s apart. Use it when a shot needs more
#           than click + then_click (e.g. rail -> floor -> menu -> dialog).
#           CLICK_TEXT(t) below builds one that clicks a label by its text.
#   viewport — (width, height) for this shot; defaults to VIEWPORT.
# Ticks the 2nd and 3rd row checkboxes on the Users list (the 1st is
# ticked by the shot's `click`), so the bulk-actions bar shows.
SELECT_ROWS_2_3 = ("(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                   "b[1].click();b[2].click();return null;})()")

def CLICK_TEXT(text, sel='p,span,div,li,button,a'):
    """A step that clicks the first element whose own text is `text`."""
    return ("(()=>{const e=[...document.querySelectorAll(%r)].find(x=>"
            "x.textContent.trim()===%r&&[...x.children].every(c=>c.textContent.trim()!==%r));"
            "if(!e)throw new Error('not found: '+%r);e.click();return true;})()") % (sel, text, text, text)


def CLICK(selector):
    """A step that clicks the last element matching a CSS selector."""
    return ("(()=>{const e=[...document.querySelectorAll(%r)].pop();"
            "if(!e)throw new Error('not found: '+%r);e.click();return true;})()") % (selector, selector)


SHOTS = {
    'admins-roles': [
        dict(file='01-admin-list.webp',
             route='/user-admin/settings/admins?tab=admins',
             crop=(88, 78, 1750, 648)),
        dict(file='04-roles-list.webp',
             route='/user-admin/settings/admins?tab=roles',
             crop=(88, 78, 1750, 450)),
        # Shot on Nadia Rahman's row — her portal access is revoked, so
        # the menu reads Restore access rather than Revoke access.
        # FR-06 trigger: the Assigned Admin pane in the role editor's
        # left rail. Opened from the custom role's Edit role menu item.
        dict(file='06-trigger-pane.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             then_click="[...document.querySelectorAll('.MuiMenuItem-root')].find(x=>x.textContent.includes('Edit role'))",
             crop=(392, 150, 672, 340),
             mark=(10, 118, 254, 170),
             wait=5000),
        # FR-06 trigger: the system role's two icons, Assign admin marked.
        dict(file='06-trigger-assign-icon.webp',
             route='/user-admin/settings/admins?tab=roles',
             crop=(1605, 335, 1690, 378),
             mark=(41, 7, 69, 35)),
        # FR-06 trigger: a custom role's More actions menu, Assign admin
        # marked.
        dict(file='06-trigger-assign-menu.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             crop=(1560, 410, 1722, 570),
             mark=(7, 77, 155, 111),
             wait=5000),
        # FR-06 rule "three places": the Edit admin icon on an admin's
        # row (same crop as 03-trigger-remove, the other icon marked).
        dict(file='06-from-admin-edit.webp',
             route='/user-admin/settings/admins?tab=admins',
             crop=(1610, 585, 1745, 645),
             mark=(52, 13, 86, 47)),
        # FR-06 rule "three places": Users' Add User dialog with Assign
        # as admin checked, so the Role field shows.
        dict(file='06-from-users.webp',
             route='/user-admin/users',
             click='button.MuiButton-contained',
             then_click="[...document.querySelectorAll('label')].find(x=>x.textContent.includes('Assign as admin'))",
             crop_el='.MuiDialog-paper',
             mark=(10, 290, 582, 386),
             wait=5000),
        # FR-06 step 2: the edit-assignment icon on the Assigned Admin
        # pane. Measured at (1296,105), 26px square.
        dict(file='06-trigger-edit.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             then_click=("(()=>{[...document.querySelectorAll('.MuiMenuItem-root')]"
                         ".find(x=>x.textContent.includes('Edit role')).click();"
                         "return new Promise(r=>setTimeout(()=>{[...document.querySelectorAll('button')]"
                         ".find(b=>/Assigned Admin/.test(b.textContent)).click();r(null);},900));})()"),
             crop=(1282, 91, 1324, 133),
             mark=(8, 8, 36, 36),
             wait=5000),
        # FR-07: the delete confirmation for a role admins still hold.
        dict(file='07-delete-role.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             then_click=("[...document.querySelectorAll('.MuiMenuItem-root')]"
                         ".find(x=>x.textContent.includes('Delete role'))"),
             crop=(628, 274, 1104, 630),
             wait=5000),
        # FR-02's Add Admin dialog, opened from the tab's Add Admin
        # button (the only contained button on the Admins tab).
        dict(file='02-add-admin.webp',
             route='/user-admin/settings/admins?tab=admins',
             click='button.MuiButton-contained',
             crop_el='.MuiDialog-paper',
             wait=5000),
        # FR-02's Edit Admin dialog, opened from the first row's Edit
        # admin icon (its Tooltip labels the wrapping span "Edit admin").
        dict(file='02-edit-admin.webp',
             route='/user-admin/settings/admins?tab=admins',
             click='tbody tr:first-child [aria-label="Edit admin"] button',
             crop=(470, 255, 1290, 625),
             wait=5000),
        # FR-03 trigger: the last row's two icons, Remove admin marked.
        dict(file='03-trigger-remove.webp',
             route='/user-admin/settings/admins?tab=admins',
             crop=(1610, 585, 1745, 645),
             mark=(80, 13, 114, 47)),
    ],
    'users': [
        dict(file='01-user-list.webp',
             route='/user-admin/users',
             crop=(88, 78, 1750, 700)),
        # FR-02's Add User dialog. The button carries no aria-label, so
        # it is addressed by its position among the page's buttons —
        # :nth-of-type would count only siblings, which it has none of.
        dict(file='02-add-user.webp',
             route='/user-admin/users',
             click='button.MuiButton-contained',
             crop_el='.MuiDialog-paper',
             wait=5000),
        # FR-07's Edit User dialog, on Sarah Chen (an Access user, so
        # Assign as admin is unchecked). The pencil's Tooltip gives it
        # aria-label="Edit".
        dict(file='07-edit-user.webp',
             route='/user-admin/users/u1',
             click='button[aria-label="Edit"]',
             crop_el='.MuiDialog-paper',
             wait=5000),
        # FR-07 bulk-actions bar: rows 1-3 selected (Sarah Chen, Daniel
        # Tan, Mei Ling Wong). The first click ticks row 1; then_click
        # ticks rows 2 and 3.
        dict(file='07-bulk-actions.webp',
             route='/user-admin/users',
             click='tbody tr:first-child input[type=checkbox]',
             then_click=SELECT_ROWS_2_3,
             wait=5000),
        # The bar's icon group alone, for FR-07 step 2.
        dict(file='07-step-actions.webp',
             route='/user-admin/users',
             click='tbody tr:first-child input[type=checkbox]',
             then_click=SELECT_ROWS_2_3,
             crop=(1320, 230, 1720, 290),
             wait=5000),
        # FR-07 pop-up: the Door Access menu opened from the bar's door
        # icon (Tooltip gives it aria-label="Change door access").
        dict(file='07-action-status.webp',
             route='/user-admin/users',
             click='tbody tr:first-child input[type=checkbox]',
             then_click=("(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                         "b[1].click();b[2].click();"
                         "return new Promise(r=>setTimeout(()=>{document.querySelector("
                         "'button[aria-label=\"Change door access\"]').click();r(null);},600));})()"),
             crop_el='.MuiPopover-paper',
             wait=5000),
        # FR-06 trigger: the same strip with the send icon marked.
        dict(file='06-trigger-bulk.webp',
             route='/user-admin/users',
             click='tbody tr:first-child input[type=checkbox]',
             then_click=SELECT_ROWS_2_3,
             crop=(1320, 230, 1720, 290),
             mark=(252, 13, 288, 49),
             wait=5000),
        dict(file='08-group-list.webp',
             route='/user-admin/users?tab=groups',
             crop=(88, 78, 1750, 700)),
    ],
    'doors-access-levels': [
        dict(file='01-doors.webp',
             route='/user-admin/access',
             crop=(88, 90, 1745, 1000)),
        dict(file='02-filters.webp',
             route='/user-admin/access',
             click='button[aria-label="Filter"]',
             crop=None,
             crop_el='.MuiPopover-paper',
             wait=5000),
        dict(file='03-door-overview.webp',
             route='/user-admin/doors/door1',
             click='body',
             crop=(88, 70, 1745, 1000),
             wait=5000),
        dict(file='04-door-schedule-tab.webp',
             route='/user-admin/doors/door1',
             click='body',
             then_click="[...document.querySelectorAll('[role=tab]')].find(x=>x.textContent.trim()==='Schedule')",
             crop=(88, 70, 1745, 1000),
             wait=5000),
        dict(file='05-new-door.webp',
             route='/user-admin/access',
             click='button.MuiButton-contained',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='06-edit-door.webp',
             route='/user-admin/doors/door1',
             click='button[aria-label="Edit door"]',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='06-delete-door.webp',
             route='/user-admin/doors/door1',
             click='button[aria-label="Delete door"]',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='07-remote-unlock.webp',
             route='/user-admin/access',
             click='[aria-label="Remote unlock"] button, button[aria-label="Remote unlock"]',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='08-unlock-all.webp',
             route='/user-admin/access',
             click='[aria-label="Unlock all doors"] button, button[aria-label="Unlock all doors"]',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='09-override.webp',
             route='/user-admin/doors/door1',
             click='body',
             then_click="[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='Override')",
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='10-access-methods.webp',
             route='/user-admin/doors/door1',
             click='button[aria-label="Access methods"]',
             crop=None,
             crop_el='.MuiDrawer-paper',
             wait=5000),
        dict(file='11-access-levels.webp',
             route='/user-admin/access?tab=levels',
             crop=(88, 90, 1745, 760)),
        dict(file='12-new-level.webp',
             route='/user-admin/access?tab=levels',
             click='button.MuiButton-contained',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='13-lockdowns.webp',
             route='/user-admin/access?tab=lockdowns',
             crop=(88, 90, 1745, 900)),
        dict(file='14-new-lockdown.webp',
             route='/user-admin/access?tab=lockdowns',
             click='button.MuiButton-contained',
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='15-activate.webp',
             route='/user-admin/access?tab=lockdowns',
             click='body',
             then_click="[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='Activate')",
             crop=None,
             crop_el='.MuiDialog-paper',
             wait=5000),
        dict(file='16-more-actions.webp',
             route='/user-admin/access?tab=lockdowns',
             click='button[aria-label="More actions"]',
             crop=None,
             crop_el='.MuiMenu-paper',
             wait=5000),
    ],
    # Sites: KL HQ — Menara TechHub is selected on load. Tower A's
    # Level 8 — HR & People Ops has an emergency exit (Level 8 Fire
    # Exit), so the floor shots use it. Map tiles load from the internet.
    'sites': [
        dict(file='01-site.webp',
             route='/user-admin/sites',
             steps=['true'],
             crop=(88, 90, 1745, 1000), wait=8000),
        dict(file='02-edit-site.webp',
             route='/user-admin/sites',
             steps=[CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Edit site')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=8000),
        dict(file='03-building.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A')],
             crop=(88, 90, 1745, 1000), wait=6000),
        dict(file='04-add-building.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add building', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=8000),
        dict(file='05-add-wifi.webp',
             route='/user-admin/sites',
             # The demo's two registered networks are both on Tower A, so
             # one is removed from its chips first; Add Wi-Fi then offers it.
             steps=[CLICK_TEXT('Tower A'),
                    "(()=>{const e=[...document.querySelectorAll('.MuiChip-deleteIcon')].pop();"
                    "e.dispatchEvent(new MouseEvent('click',{bubbles:true}));return true})()",
                    CLICK_TEXT('Add', 'button')],
             crop_el='.MuiDialog-paper', wait=6000),
        dict(file='06-manage-floors.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK('button[aria-label="More actions"]'),
                    CLICK_TEXT('Manage floors')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
        dict(file='06-edit-floor.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Edit floor')],
             crop_el='.MuiDialog-paper', wait=6000),
        dict(file='07-floor-plan.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops')],
             crop=(88, 90, 1745, 935), viewport=(1750, 1280), wait=6000),
        dict(file='07-door-card.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK('[aria-label="Level 8 Fire Exit · Emergency exit"]')],
             crop=(88, 90, 1745, 935), viewport=(1750, 1280), wait=6000),
        dict(file='08-manage-doors.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK_TEXT('Manage doors', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
        dict(file='09-delete-site.webp',
             route='/user-admin/sites',
             steps=[CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Delete site')],
             crop_el='.MuiDialog-paper', wait=6000),
        dict(file='09-delete-floor.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Delete floor')],
             crop_el='.MuiDialog-paper', wait=6000),
    ],
    'schedules': [
        dict(file='01-door-schedules.webp',
             route='/user-admin/schedules',
             crop=(88, 90, 1745, 825)),
        # FR-02: New Schedule is the only contained button on the tab.
        dict(file='02-new-schedule.webp',
             route='/user-admin/schedules',
             click='button.MuiButton-contained',
             crop=(266, 45, 1466, 859), wait=5000),
        # FR-03: the edit icon on Office Hours, the first row.
        dict(file='03-edit-schedule.webp',
             route='/user-admin/schedules',
             click='tbody tr:first-child td:last-child button',
             crop=(266, 45, 1466, 859), wait=5000),
        dict(file='03-delete-schedule.webp',
             route='/user-admin/schedules',
             click='tbody tr:first-child td:last-child button:last-of-type',
             crop=(686, 305, 1046, 599), wait=5000),
        dict(file='04-door-exceptions.webp',
             route='/user-admin/schedules?tab=exceptions',
             crop=(88, 90, 1745, 1000)),
        dict(file='05-edit-exception.webp',
             route='/user-admin/schedules?tab=exceptions',
             click='tbody tr:nth-child(2) td:last-child button',
             crop=(266, 45, 1466, 859), wait=5000),
        dict(file='05-holiday-source.webp',
             route='/user-admin/schedules?tab=exceptions',
             click='button.MuiButton-contained',
             then_click="[...document.querySelectorAll('div')].find(x=>x.textContent==='Holiday Calendar')",
             crop=(266, 45, 1466, 859), wait=5000),
        # FR-07 / FR-08: the Access Exceptions tab, and the edit dialog
        # on IT Weekend Maintenance (row 2) — its overnight window shows
        # as two Access Granted windows on each date.
        dict(file='07-access-exceptions.webp',
             route='/user-admin/schedules?tab=access-exceptions',
             crop=(88, 90, 1745, 905)),
        dict(file='08-edit-access-exception.webp',
             route='/user-admin/schedules?tab=access-exceptions',
             click='tbody tr:nth-child(2) td:last-child button',
             crop=(266, 45, 1466, 859), wait=5000),
        dict(file='10-holidays.webp',
             route='/user-admin/schedules?tab=holidays',
             crop=(88, 90, 1745, 1000)),
        dict(file='10-year-view.webp',
             route='/user-admin/schedules?tab=holidays',
             click='body',
             then_click="[...document.querySelectorAll('div')].find(x=>x.textContent==='Year')",
             crop=(88, 90, 1730, 904), wait=5000),
        dict(file='11-add-holiday.webp',
             route='/user-admin/schedules?tab=holidays',
             click='button.MuiButton-contained',
             crop=(644, 238, 1088, 666), wait=5000),
        dict(file='12-import-calendar.webp',
             route='/user-admin/schedules?tab=holidays',
             click='button.MuiButton-outlined',
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
    ],
    # Roll Call (Reports > Roll Call). The demo clock starts at 19 May 2026,
    # 12:00 PM; KL HQ Fire Evacuation has run as an Emergency for 12 minutes.
    # NN is the FR: 01 Records, 02 Templates, 03 template dialog, 04 delete,
    # 05 preview, 06 start, 07 report, 08 mark, 09 add person, 10 end.
    'roll-call': [
        dict(file='01-records.webp', route='/user-admin/reports/roll-call',
             crop=(88, 90, 1745, 765)),
        dict(file='02-templates.webp', route='/user-admin/reports/roll-call?tab=templates',
             crop=(88, 90, 1745, 765)),
        # FR-03: Create opens step 1; editing Tower A Evacuation shows Time of Day.
        dict(file='03-step-1-name.webp', route='/user-admin/reports/roll-call',
             steps=[CLICK_TEXT('Create', 'button')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='03-step-1-time-of-day.webp', route='/user-admin/reports/roll-call?tab=templates',
             steps=[CLICK('tbody tr:nth-child(2) button[aria-label="More actions"]'),
                    CLICK_TEXT('Edit', 'li')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='03-step-2-entrance-doors.webp', route='/user-admin/reports/roll-call?tab=templates',
             steps=[CLICK('tbody tr:nth-child(1) button[aria-label="More actions"]'),
                    CLICK_TEXT('Edit', 'li'), CLICK_TEXT('Entrance Doors', '.MuiDialog-paper p')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='03-step-3-exit-doors.webp', route='/user-admin/reports/roll-call?tab=templates',
             steps=[CLICK('tbody tr:nth-child(1) button[aria-label="More actions"]'),
                    CLICK_TEXT('Edit', 'li'), CLICK_TEXT('Exit Doors', '.MuiDialog-paper p')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='03-step-4-notifications.webp', route='/user-admin/reports/roll-call?tab=templates',
             steps=[CLICK('tbody tr:nth-child(1) button[aria-label="More actions"]'),
                    CLICK_TEXT('Edit', 'li'), CLICK_TEXT('Notifications', '.MuiDialog-paper p')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        # FR-04: Delete on Penang Branch Muster asks for the name.
        dict(file='04-delete-template.webp', route='/user-admin/reports/roll-call?tab=templates',
             steps=[CLICK('tbody tr:nth-child(4) button[aria-label="More actions"]'),
                    CLICK_TEXT('Delete', 'li')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='05-preview.webp', route='/user-admin/reports/roll-call/templates/rc-kl-tower-a',
             crop=(88, 88, 1745, 795)),
        # FR-06: the Run menu, the top bar menu, Run as drill disabled while
        # an Emergency runs on the site, and Run on a site where the same
        # type already runs.
        dict(file='06-run-menu.webp', route='/user-admin/reports/roll-call',
             steps=[CLICK_TEXT('Run', 'button')],
             crop=None, crop_el='.MuiMenu-paper', wait=5000),
        dict(file='06-top-bar-menu.webp', route='/user-admin/reports/roll-call',
             steps=[CLICK('button[aria-label="Start roll call"]')],
             crop=None, crop_el='.MuiMenu-paper', wait=5000),
        dict(file='06-run-as-drill-disabled.webp', route='/user-admin/reports/roll-call?tab=templates',
             steps=[CLICK('tbody tr:nth-child(1) button[aria-label="More actions"]')],
             crop=None, crop_el='.MuiMenu-paper', wait=5000),
        dict(file='06-already-running.webp', route='/user-admin/reports/roll-call',
             steps=[CLICK_TEXT('Run', 'button'),
                    CLICK_TEXT('Tower A Evacuation', '.MuiMenu-paper p')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='07-running.webp', route='/user-admin/reports/roll-call/reports/rcr-1',
             crop=(88, 90, 1745, 760)),
        dict(file='07-ended.webp', route='/user-admin/reports/roll-call/reports/rcr-2',
             crop=(88, 90, 1745, 760)),
        # FR-08: Mark Safe on the first Unknown row: the row shows Undo.
        dict(file='08-mark-safe.webp', route='/user-admin/reports/roll-call/reports/rcr-1',
             steps=[CLICK_TEXT('Mark Safe', 'button')],
             crop=(88, 0, 1745, 760), wait=5000),
        dict(file='08-row-menu.webp', route='/user-admin/reports/roll-call/reports/rcr-1',
             steps=[CLICK('tbody tr:nth-child(1) button[aria-label="More actions"]')],
             crop=None, crop_el='.MuiMenu-paper', wait=5000),
        # FR-09: Add person.
        dict(file='09-add-person.webp', route='/user-admin/reports/roll-call/reports/rcr-1',
             steps=[CLICK_TEXT('Add person', 'button')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
        dict(file='10-end-roll-call.webp', route='/user-admin/reports/roll-call/reports/rcr-1',
             steps=[CLICK_TEXT('End Report', 'button')],
             crop=None, crop_el='.MuiDialog-paper', wait=5000),
    ],
}

VIEWPORT = (1750, 1000)
SCALE = 2  # device pixel ratio — retina-sharp in the printed sheet


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    found = shutil.which('chrome') or shutil.which('chromium')
    if found:
        return found
    sys.exit('Chrome not found. Edit CHROME_CANDIDATES in this script.')


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves the build, falling back to index.html so client-side
    routes resolve on a hard GET."""

    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(DIST), **kw)

    def do_GET(self):
        path = self.translate_path(self.path)
        if not os.path.exists(path) or os.path.isdir(path):
            self.path = '/index.html'
        return super().do_GET()

    def log_message(self, *a):
        pass


def serve() -> socketserver.TCPServer:
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(('127.0.0.1', PORT), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def capture(chrome: str, route: str, out_png: Path, wait: int,
            click: str = None, then_click: str = None, crop_el: str = None,
            steps: list = None, viewport: tuple = None):
    """Shoot one route. A plain shot goes through Chrome's --screenshot; a
    shot that needs a control opened first (`click`, a CSS selector) is
    driven over the DevTools protocol, because --screenshot cannot
    interact with the page."""
    url = f'http://127.0.0.1:{PORT}{route}'
    if click or steps:
        return capture_after_click(chrome, url, out_png, wait, click, then_click, crop_el, steps,
                                   viewport)
    profile = tempfile.mkdtemp(prefix='srs-chrome-')
    try:
        subprocess.run([
            chrome,
            '--headless=new',
            '--disable-gpu',
            '--hide-scrollbars',
            '--no-first-run',
            '--no-default-browser-check',
            f'--user-data-dir={profile}',
            f'--force-device-scale-factor={SCALE}',
            f'--window-size={VIEWPORT[0]},{VIEWPORT[1]}',
            f'--virtual-time-budget={wait}',
            f'--screenshot={out_png}',
            url,
        ], check=True, capture_output=True, timeout=120)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def capture_after_click(chrome: str, url: str, out_png: Path, wait: int,
                        selector: str, then_click: str = None, crop_el: str = None,
                        steps: list = None, viewport: tuple = None):
    """Open the page, click `selector`, let the menu settle, then shoot.
    Speaks raw CDP over the debugging port, so there is no Playwright or
    Puppeteer dependency to install."""
    import base64
    import json
    import urllib.request
    from urllib.error import URLError

    port = PORT + 1
    profile = tempfile.mkdtemp(prefix='srs-chrome-')
    proc = subprocess.Popen([
        chrome,
        '--headless=new',
        '--disable-gpu',
        '--hide-scrollbars',
        '--no-first-run',
        '--no-default-browser-check',
        f'--user-data-dir={profile}',
        f'--force-device-scale-factor={SCALE}',
        f'--window-size={(viewport or VIEWPORT)[0]},{(viewport or VIEWPORT)[1]}',
        f'--remote-debugging-port={port}',
        url,
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    try:
        ws_url = None
        for _ in range(120):
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/json') as r:
                    tabs = json.load(r)
                page = next((t for t in tabs if t.get('type') == 'page'
                             and t.get('webSocketDebuggerUrl')), None)
                if page:
                    ws_url = page['webSocketDebuggerUrl']
                    break
            except (URLError, OSError, ValueError):
                pass
            time.sleep(0.25)
        if not ws_url:
            raise RuntimeError('Chrome debugging port never came up')

        ws = connect_ws(ws_url)
        send_cdp(ws, 1, 'Runtime.enable', {})
        time.sleep(wait / 1000)          # let the SPA render
        if selector:
            send_cdp(ws, 2, 'Runtime.evaluate', {
                'expression': f'document.querySelector({selector!r}).click()',
                'awaitPromise': False,
            })
            time.sleep(0.6)              # menu open + transition
        for k, step in enumerate(steps or []):
            r = send_cdp(ws, 100 + k, 'Runtime.evaluate', {
                'expression': step, 'awaitPromise': True, 'returnByValue': True,
            })
            exc = r.get('result', {}).get('exceptionDetails')
            if exc:
                raise RuntimeError('step %d failed: %s' % (k + 1, exc.get('exception', {}).get('description', exc)))
            time.sleep(0.9)
        if then_click:
            # A second step — e.g. a menu item that opens a dialog. The
            # expression returns the element; we click it here.
            send_cdp(ws, 4, 'Runtime.evaluate', {
                'expression': '(%s)?.click()' % then_click,
                'awaitPromise': False,
            })
            time.sleep(1.4)
        rect = None
        if crop_el:
            # Crop to an element's box (e.g. the open dialog) instead of
            # hand-measured coordinates, so a resized dialog still crops.
            r = send_cdp(ws, 5, 'Runtime.evaluate', {
                'expression': ('(()=>{const e=[...document.querySelectorAll(%r)].pop();'
                               'if(!e)return null;const r=e.getBoundingClientRect();'
                               'return [r.left,r.top,r.right,r.bottom].map(Math.round)})()') % crop_el,
                'returnByValue': True,
            })
            rect = r.get('result', {}).get('result', {}).get('value')
        res = send_cdp(ws, 3, 'Page.captureScreenshot', {'format': 'png'})
        out_png.write_bytes(base64.b64decode(res['result']['data']))
        return rect
    finally:
        if ws:
            ws.close()
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
        shutil.rmtree(profile, ignore_errors=True)


def connect_ws(url: str):
    """Minimal WebSocket client for CDP - stdlib only."""
    import base64 as _b64
    import os as _os
    import socket as _socket
    from urllib.parse import urlparse

    u = urlparse(url)
    sock = _socket.create_connection((u.hostname, u.port), timeout=30)
    key = _b64.b64encode(_os.urandom(16)).decode()
    path = u.path + (('?' + u.query) if u.query else '')
    handshake = (
        'GET ' + path + ' HTTP/1.1\r\n'
        'Host: ' + str(u.hostname) + ':' + str(u.port) + '\r\n'
        'Upgrade: websocket\r\n'
        'Connection: Upgrade\r\n'
        'Sec-WebSocket-Key: ' + key + '\r\n'
        'Sec-WebSocket-Version: 13\r\n\r\n'
    )
    sock.sendall(handshake.encode())
    buf = b''
    while b'\r\n\r\n' not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            raise RuntimeError('websocket handshake failed')
        buf += chunk
    return WS(sock, buf.split(b'\r\n\r\n', 1)[1])


class WS:
    """Just enough of RFC 6455 to send a text frame and read one back."""

    def __init__(self, sock, rest=b''):
        self.sock = sock
        self.buf = rest

    def send(self, text):
        import os as _os
        import struct
        payload = text.encode()
        n = len(payload)
        hdr = b'\x81'
        if n < 126:
            hdr += struct.pack('!B', n | 0x80)
        elif n < 65536:
            hdr += struct.pack('!BH', 126 | 0x80, n)
        else:
            hdr += struct.pack('!BQ', 127 | 0x80, n)
        mask = _os.urandom(4)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(hdr + mask + masked)

    def _read(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError('websocket closed')
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def recv(self):
        import struct
        _b1, b2 = self._read(2)
        n = b2 & 0x7F
        if n == 126:
            n = struct.unpack('!H', self._read(2))[0]
        elif n == 127:
            n = struct.unpack('!Q', self._read(8))[0]
        return self._read(n).decode('utf-8', 'replace')

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass


def send_cdp(ws, mid, method, params):
    """Send one CDP command and return its reply, skipping events."""
    import json
    ws.send(json.dumps({'id': mid, 'method': method, 'params': params}))
    for _ in range(400):
        msg = json.loads(ws.recv())
        if msg.get('id') == mid:
            return msg
    raise RuntimeError('no CDP reply for ' + method)


def main() -> None:
    only = sys.argv[1] if len(sys.argv) > 1 else None
    if not (DIST / 'index.html').exists():
        sys.exit(f'No build at {DIST}. In the prototype repo, run: cd frontend && npx vite build')

    chrome = find_chrome()
    srv = serve()
    print(f'serving {DIST} on :{PORT}')
    made = 0
    try:
        for module, shots in SHOTS.items():
            if only and only not in module:
                continue
            out_dir = UI / module
            out_dir.mkdir(parents=True, exist_ok=True)
            for shot in shots:
                tmp = Path(tempfile.gettempdir()) / 'srs-shot.png'
                rect = capture(chrome, shot['route'], tmp, shot.get('wait', 4000),
                               shot.get('click'), shot.get('then_click'),
                               shot.get('crop_el'), shot.get('steps'),
                               shot.get('viewport'))
                if not tmp.exists():
                    print(f'  FAILED {shot["file"]} — no image produced')
                    continue
                img = Image.open(tmp)
                box = shot.get('crop') or (tuple(rect) if rect else None)
                if box:
                    # Crop box is CSS pixels; the shot is SCALE times that.
                    box = tuple(v * SCALE for v in box)
                    box = (box[0], box[1],
                           min(box[2], img.width), min(box[3], img.height))
                    img = img.crop(box)
                mark = shot.get('mark')
                if mark:
                    # Same red as the SRS --blocker, 2px at CSS scale.
                    from PIL import ImageDraw
                    d = ImageDraw.Draw(img)
                    box = tuple(v * SCALE for v in mark)
                    d.rounded_rectangle(box, radius=6 * SCALE,
                                        outline=(237, 81, 69), width=2 * SCALE)
                dest = out_dir / shot['file']
                img.save(dest, 'WEBP', quality=92, method=6)
                print(f'  {dest.relative_to(ROOT)}  {img.width}x{img.height}')
                made += 1
                tmp.unlink(missing_ok=True)
    finally:
        srv.shutdown()
    print(f'{made} screenshot(s) written')


if __name__ == '__main__':
    main()
