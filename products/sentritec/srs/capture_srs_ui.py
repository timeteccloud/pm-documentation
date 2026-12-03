#!/usr/bin/env python3
"""
Capture the SRS screenshots from the running app.

The SRS method says screenshots come from the real application, never
from a mock-up. The engine is shared (toolkit/screenshots/capture.py):
headless Chrome over a static `vite build` of the prototype named in
product.yml, cropped to the region that matters, written as WebP into
products/sentritec/srs/ui/<module>/. This file holds only the shot list.

    cd frontend && npx vite build          # in the prototype repo (product.yml)
    python products/sentritec/srs/capture_srs_ui.py            # every shot
    python products/sentritec/srs/capture_srs_ui.py admins     # modules whose key contains "admins"

The shot fields (file, route, crop, crop_el, mark, click, then_click,
steps, wait, viewport) are described at the top of the engine. Re-run after
a UI change and commit the result. A confirmed SRS's screenshots are frozen:
capture only the modules whose SRS is a draft, unless Aisyah names it.

Requires: Chrome, Pillow. No Playwright/Puppeteer.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'toolkit' / 'screenshots'))
import capture as engine  # noqa: E402  the shared screenshot engine
from capture import CLICK_TEXT, CLICK  # noqa: E402,F401  used by the shot list

# Ticks the 2nd and 3rd row checkboxes on the Users list (the 1st is
# ticked by the shot's `click`), so the bulk-actions bar shows.
SELECT_ROWS_2_3 = ("(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                   "b[1].click();b[2].click();return null;})()")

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


def main(args):
    # A module is picked by part of its key, as before: "admins" picks "admins-roles".
    only = args[0] if args else None
    shots = {k: v for k, v in SHOTS.items() if not only or only in k}
    if not shots:
        sys.exit(f'No shots for "{only}". Keys with shots: ' + ', '.join(SHOTS))
    engine.run(HERE.parent, shots, HERE / 'ui', [])


if __name__ == '__main__':
    main(sys.argv[1:])
