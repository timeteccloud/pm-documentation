#!/usr/bin/env python3
"""
Capture the user guide screenshots from the running app.

Same engine as docs/srs/capture_srs_ui.py (headless Chrome over a static
`vite build`, crop, red `mark` box, WebP); only the shot list and the
output folder differ. Shots go to docs/user-guide/ui/<slug>/.

    cd frontend && npx vite build                  # in the prototype repo (product.yml)
    python docs/user-guide/capture_guide_ui.py            # every guide
    python docs/user-guide/capture_guide_ui.py add-user   # one guide

Each entry takes the fields documented above SHOTS in capture_srs_ui.py
(file, route, crop, mark, click, then_click, steps, wait, viewport).
Name files NN-what-it-shows.webp, where NN is the step number in the guide.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'srs'))
import capture_srs_ui as engine  # noqa: E402

CLICK_TEXT = engine.CLICK_TEXT
CLICK = engine.CLICK

# add-a-user: fills the Add User dialog's First Name, Last Name and Email
# with the demo person (Ali Rahman). React reads a controlled input through
# its native value setter, so the value is set that way and an input event
# is fired.
ADD_USER_FILL = (
    "(()=>{const set=(lab,val)=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
    ".find(x=>x.textContent.startsWith(lab));const i=document.getElementById(l.htmlFor);"
    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,val);"
    "i.dispatchEvent(new Event('input',{bubbles:true}));};"
    "set('First Name','Ali');set('Last Name','Rahman');set('Email','ali.rahman@example.com');return true})()")
# Opens User Groups, selects Finance, then closes the list.
ADD_USER_FINANCE = [
    CLICK('.MuiDialog-paper button[aria-label="Open"]'),
    CLICK_TEXT('Finance', 'li[role=option] p'),
    "(()=>{document.activeElement.blur();return true})()",
]
# Types `text` into the box under the User heading of the User list.
def USER_FILTER(text):
    return ("(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
            "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,%r);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()") % text
# Ali Rahman is not in the demo data: these steps add him (Finance, Not
# invited, Manual) with the Add User dialog, then filter the list to him.
# He lives only in the Users page's memory, so his details page cannot open.
ADD_ALI_AND_FILTER = [CLICK_TEXT('Add User', 'button'), ADD_USER_FILL, *ADD_USER_FINANCE,
                      CLICK_TEXT('Create', 'button'), USER_FILTER('Ali')]

# User group guides: clicks the button with this aria-label (its tooltip)
# on the Group list row whose name is `name`.
def GROUP_ROW_BUTTON(name, label):
    return ("(()=>{const r=[...document.querySelectorAll('tbody tr')].find(x=>"
            "x.querySelector('.group-name')?.textContent.trim()===%r);"
            "if(!r)throw new Error('row not found: '+%r);"
            "r.querySelector('button[aria-label=\"%s\"]').click();return true})()") % (name, name, label)

# CSV import guides (import-users-from-a-csv-file,
# import-credentials-from-a-csv-file): hands the open import dialog a CSV
# file, as if it were dropped on it. Demo rows: one with a misspelt group
# and one for an existing user, so the Review step shows both reasons.
def CSV_DROP(csv, name):
    import json
    return ("(()=>{const i=[...document.querySelectorAll('.MuiDialog-paper input[type=file]')].pop();"
            "const dt=new DataTransfer();dt.items.add(new File([%s],%s,{type:'text/csv'}));"
            "i.files=dt.files;i.dispatchEvent(new Event('change',{bubbles:true}));return true})()"
            % (json.dumps(csv), json.dumps(name)))

CSV_USERS = ("first_name,last_name,email,external_id,groups,start_date,end_date\n"
             "Ali,Rahman,ali.rahman@example.com,EMP-2001,Finance,,\n"
             "Aina,Yusof,aina.yusof@example.com,EMP-2002,HR,01-12-2026,31-05-2027\n"
             "Ben,Teo,ben.teo@example.com,EMP-2003,Finanse,,\n"
             "Sarah,Chen,sarah.chen@example.com,,All Employees,,")
CSV_CREDS = ("external_id,email,pin_value,card_type,card_uid,face_id\n"
             ",sarah.chen@example.com,482917,mifare-desfire-felica,04A3-B2C1-7F2A,\n"
             "EMP0212,,305566,,,\n"
             ",nurul.aziz@example.com,,felica,7F2A-04A3-B2C1,\n"
             ",kelvin.goh@example.com,12,,,")
CSV_USERS_OPEN = [CLICK_TEXT('Import', 'button'), CLICK_TEXT('Import users (CSV)', 'p')]
CSV_CREDS_OPEN = [CLICK_TEXT('Import', 'button'), CLICK_TEXT('Import credentials (CSV)', 'p')]

# sign-in-to-sentritec-one: types an organisation admin's email on Get
# started (an address with "useradmin" lands in the User Admin Portal).
SIGNIN_EMAIL = (
    "(()=>{const i=document.querySelector('input[placeholder=\"johndoe@gmail.com\"]');"
    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'useradmin@example.com');"
    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()")

# manage-sites-buildings-and-floors: fills the open dialog's text fields,
# found by their label, e.g. SITES_FILL({'Site Name': 'Penang Office'}).
def SITES_FILL(values):
    import json
    return ("(()=>{const v=%s;for(const [lab,val] of Object.entries(v)){"
            "const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
            ".find(x=>x.textContent.replace(/[\\s*]+$/,'')===lab);"
            "if(!l)throw new Error('label not found: '+lab);"
            "const i=document.getElementById(l.htmlFor);"
            "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,val);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));}return true})()") % json.dumps(values)

# manage-schedules: fills one text field of the open dialog, found by
# the start of its label, e.g. SCHED_FILL('Schedule Name', 'Finance Hours').
def SCHED_FILL(label, value):
    return ("(()=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
            ".find(x=>x.textContent.startsWith(%r));if(!l)throw new Error('label not found: '+%r);"
            "const i=document.getElementById(l.htmlFor);"
            "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,%r);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()") % (label, label, value)

# manage-schedules: drags across the schedule grid of the open dialog, from
# hour `h1` on row `r1` to hour `h2` on row `r2` (rows counted from 0, by
# their weekday label). Three steps: press, move, release, so React has
# hooked up its window listeners between them.
def SCHED_DRAG(r1, h1, r2, h2):
    track = ("const T=(n)=>[...document.querySelectorAll('.MuiDialog-paper p')]"
             ".filter(p=>/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat)$/.test(p.textContent.trim()))[n]"
             ".parentElement.parentElement.children[1];"
             "const P=(n,h)=>{const r=T(n).getBoundingClientRect();"
             "return {clientX:r.left+r.width*h/24,clientY:r.top+r.height/2,bubbles:true,button:0}};")
    return [
        "(()=>{%sT(%d).dispatchEvent(new MouseEvent('mousedown',P(%d,%r)));return true})()" % (track, r1, r1, h1),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mousemove',P(%d,%r)));return true})()" % (track, r2, h2),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mouseup',P(%d,%r)));return true})()" % (track, r2, h2),
    ]

# manage-schedules: in an exception dialog's Custom dates calendar, presses
# the n-th day cell (0 = the first cell of the month grid shown).
def SCHED_DAY(n):
    return ("(()=>{const c=[...document.querySelectorAll('.MuiDialog-paper [role=checkbox][aria-label]')]"
            ".filter(e=>/^\\d{4}-\\d{2}-\\d{2}$/.test(e.getAttribute('aria-label')))[%d];"
            "c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));"
            "window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true}));return true})()") % n

# manage-doors-and-access-levels: fills one text field of the open dialog,
# found by the start of its label, e.g. DOORS_FILL('Name', 'Finance Office').
def DOORS_FILL(label, value):
    return ("(()=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
            ".find(x=>x.textContent.startsWith(%r));if(!l)throw new Error('label not found: '+%r);"
            "const i=document.getElementById(l.htmlFor);"
            "const p=i.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;"
            "Object.getOwnPropertyDescriptor(p,'value').set.call(i,%r);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()") % (label, label, value)

# manage-doors-and-access-levels: drags across the week grid of the open
# dialog, from hour `h1` on row `r1` to hour `h2` on row `r2` (rows from 0 =
# Sun). Press, move, release as three steps.
def DOORS_DRAG(r1, h1, r2, h2):
    track = ("const T=(n)=>[...document.querySelectorAll('.MuiDialog-paper p')]"
             ".filter(p=>/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat)$/.test(p.textContent.trim()))[n]"
             ".parentElement.parentElement.children[1];"
             "const P=(n,h)=>{const r=T(n).getBoundingClientRect();"
             "return {clientX:r.left+r.width*h/24,clientY:r.top+r.height/2,bubbles:true,button:0}};")
    return [
        "(()=>{%sT(%d).dispatchEvent(new MouseEvent('mousedown',P(%d,%r)));return true})()" % (track, r1, r1, h1),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mousemove',P(%d,%r)));return true})()" % (track, r2, h2),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mouseup',P(%d,%r)));return true})()" % (track, r2, h2),
    ]

# manage-devices: fills Serial number and Device name in Add Device
# (Manual Entry), and opens the row menu (the three dots) of a device.
DEVICE_FILL = (
    "(()=>{const set=(lab,val)=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
    ".find(x=>x.textContent.startsWith(lab));const i=document.getElementById(l.htmlFor);"
    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,val);"
    "i.dispatchEvent(new Event('input',{bubbles:true}));};"
    "set('Serial number','SNTC-CR-100310');set('Device name','Level 12 Lift Lobby');return true})()")
def DEVICE_ROW_MENU(name):
    return ("(()=>{const r=[...document.querySelectorAll('tbody tr')].find(x=>x.textContent.includes(%r));"
            "if(!r)throw new Error('row not found: '+%r);"
            "r.querySelector('button[aria-label=\"Device actions\"]').click();return true})()") % (name, name)

# One key per task; its shots go in ui/<key>/. A guide covers a module,
# so one guide uses several keys.
SHOTS = {
    # --- manage-devices. Every shot runs `steps`, so all are the 1732px
    # kind; marks were measured in that kind of shot. ---
    'devices-add-a-device': [
        # Step 4: Add Device, Manual Entry, serial and name filled in.
        dict(file='04-add-device-dialog.webp',
             route='/user-admin/devices',
             steps=[CLICK_TEXT('Add Device', 'button'), DEVICE_FILL],
             crop_el='.MuiDialog-paper',
             wait=3000),
    ],
    'devices-import-devices-from-a-csv-file': [
        # Step 5: the Import CSV tab, the file box marked.
        dict(file='05-import-csv-tab.webp',
             route='/user-admin/devices',
             steps=[CLICK_TEXT('Add Device', 'button'), CLICK_TEXT('Import CSV', 'div')],
             crop_el='.MuiDialog-paper',
             mark=(22, 223, 578, 386),
             wait=3000),
    ],
    'devices-find-a-device': [
        # Step 3: the cards and the list, the filter boxes marked.
        dict(file='03-devices-page.webp',
             route='/user-admin/devices',
             steps=['true'],
             crop=(88, 90, 1732, 720),
             mark=(6, 206, 1630, 254),
             wait=3000),
    ],
    'devices-view-a-devices-details': [
        # Step 2: the details dialog for Reception Reader.
        dict(file='02-device-details.webp',
             route='/user-admin/devices',
             steps=[CLICK_TEXT('Reception Reader', 'p')],
             crop_el='.MuiDialog-paper',
             wait=3000),
    ],
    'devices-view-a-devices-configuration': [
        # Step 2: Reception Reader's row menu, View Config marked.
        dict(file='02-row-menu.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader')],
             crop=(88, 420, 1732, 780),
             mark=(1395, 124, 1615, 166),
             wait=3000),
        # Step 4: Device Config after Get Config, Raw Configuration filled in.
        dict(file='04-device-config-dialog.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader'), CLICK_TEXT('View Config', 'li span'),
                    CLICK_TEXT('Get Config', 'button'),
                    # wait for the config to arrive, so the crop measures
                    # the dialog at its final size
                    "new Promise(r=>setTimeout(()=>r(true),2500))"],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=5000),
    ],
    'devices-rename-a-device': [
        # Step 3: Edit device for Reception Reader.
        dict(file='03-edit-device-dialog.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader'), CLICK_TEXT('Edit', 'li span')],
             crop_el='.MuiDialog-paper', wait=3000),
    ],
    'devices-sync-a-device': [
        # Step 3: Sync Device for Reception Reader, Users and Schedules checked.
        dict(file='03-sync-device-dialog.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader'), CLICK_TEXT('Sync Device', 'li span')],
             crop_el='.MuiDialog-paper', wait=3000),
    ],
    'devices-reboot-a-device': [
        # Step 2: Reception Reader's row menu, Reboot marked.
        dict(file='02-row-menu-reboot.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader')],
             crop=(88, 420, 1732, 780),
             mark=(1395, 164, 1615, 206),
             wait=3000),
    ],
    'devices-decommission-a-device': [
        # Step 2: Reception Reader's row menu, Decommission marked.
        dict(file='02-row-menu-decommission.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader')],
             crop=(88, 420, 1732, 780),
             mark=(1395, 287, 1615, 329),
             wait=3000),
    ],
    # --- manage-schedules. Every shot runs `steps`, so all are the 1732px
    # kind; dialogs are cropped to the dialog. ---
    'schedules-create-a-door-schedule': [
        # Steps 3-6: New Door Schedule, Unlocked dragged Mon-Fri 8 AM-5 PM;
        # the new block is open in Edit Time Block.
        dict(file='04-new-door-schedule.webp',
             route='/user-admin/schedules',
             steps=[CLICK_TEXT('New Schedule', 'button'),
                    SCHED_FILL('Schedule Name', 'Finance Floor Hours'),
                    CLICK_TEXT('Unlocked', '.MuiDialog-paper p'),
                    *SCHED_DRAG(1, 8, 5, 17)],
             crop_el='.MuiDialog-paper', mark=(473, 139, 557, 171), wait=4000),
    ],
    'schedules-create-a-door-exception': [
        # Steps 4-5: New Door Exception, three custom dates, one row each.
        dict(file='04-new-door-exception.webp',
             route='/user-admin/schedules?tab=exceptions',
             steps=[CLICK_TEXT('New Exception', 'button'),
                    SCHED_FILL('Exception name', 'Office Renovation'),
                    SCHED_DAY(15), SCHED_DAY(17)],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'schedules-create-an-access-exception': [
        # Steps 4-6: New Access Exception, three dates, a window dragged on
        # the first, the first access level checked.
        dict(file='05-new-access-exception.webp',
             route='/user-admin/schedules?tab=access-exceptions',
             steps=[CLICK_TEXT('New Exception', 'button'),
                    SCHED_FILL('Exception name', 'Gym Refurbishment'),
                    SCHED_DAY(15), SCHED_DAY(17),
                    *SCHED_DRAG(0, 9, 0, 17),
                    CLICK_TEXT('Apply to access levels', '.MuiDialog-paper p'),
                    "(()=>{document.querySelector('.MuiDialog-paper input[type=checkbox]').click();return true})()"],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'schedules-import-a-holiday-calendar': [
        # Steps 3-6: New Holiday Calendar for Malaysia, Penang, 2027.
        dict(file='03-new-holiday-calendar.webp',
             route='/user-admin/schedules?tab=holidays',
             steps=[CLICK_TEXT('Import Calendar', 'button'),
                    SCHED_FILL('Calendar name', 'Penang Office')],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    # Row-icon shots: the list, the icon on the first row marked.
    'schedules-edit-a-door-schedule': [
        dict(file='02-edit-schedule-icon.webp', route='/user-admin/schedules',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1561, 242, 1593, 274)),
    ],
    'schedules-delete-a-door-schedule': [
        dict(file='02-delete-schedule-icon.webp', route='/user-admin/schedules',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1587, 242, 1619, 274)),
    ],
    'schedules-edit-a-door-exception': [
        dict(file='02-edit-exception-icon.webp', route='/user-admin/schedules?tab=exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1561, 242, 1593, 274)),
    ],
    'schedules-delete-a-door-exception': [
        dict(file='02-delete-exception-icon.webp', route='/user-admin/schedules?tab=exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1587, 242, 1619, 274)),
    ],
    'schedules-edit-an-access-exception': [
        dict(file='02-edit-access-exception-icon.webp', route='/user-admin/schedules?tab=access-exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1561, 242, 1593, 274)),
    ],
    'schedules-delete-an-access-exception': [
        dict(file='02-delete-access-exception-icon.webp', route='/user-admin/schedules?tab=access-exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1587, 242, 1619, 274)),
    ],
    'schedules-add-a-holiday': [
        # Steps 4-8: Add Holiday with a name entered.
        dict(file='05-add-holiday-dialog.webp', route='/user-admin/schedules?tab=holidays',
             steps=[CLICK_TEXT('Add Holiday', 'button'), SCHED_FILL('Name', 'Company Day')],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'schedules-turn-a-holiday-off-or-on': [
        dict(file='03-status-switch.webp', route='/user-admin/schedules?tab=holidays',
             steps=['true'], crop=(88, 90, 1732, 640), mark=(1144, 304, 1210, 350)),
    ],
    'schedules-edit-a-holiday': [
        dict(file='03-edit-holiday-icon.webp', route='/user-admin/schedules?tab=holidays',
             steps=['true'], crop=(88, 90, 1732, 640), mark=(1561, 311, 1593, 343)),
    ],
    'schedules-delete-a-holiday': [
        dict(file='03-delete-holiday-icon.webp', route='/user-admin/schedules?tab=holidays',
             steps=['true'], crop=(88, 90, 1732, 640), mark=(1587, 311, 1619, 343)),
    ],
    # --- manage-sites-buildings-and-floors. KL HQ — Menara TechHub is
    # selected when Sites opens; Tower A's Level 8 — HR & People Ops has
    # an emergency exit. Map tiles load from the internet. Every shot runs
    # `steps`, so all are the 1732px kind. ---
    'sites-add-a-site': [
        # Steps 3-6: New Site with a name and a map pin.
        dict(file='03-new-site-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add Site', 'button'),
                    SITES_FILL({'Site Name': 'Penang Office', 'Latitude': '5.2961',
                                'Longitude': '100.2690'})],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'sites-edit-a-site': [
        # Step 3: the site's More actions menu, Edit site marked.
        dict(file='03-edit-site-menu.webp',
             route='/user-admin/sites',
             steps=[CLICK('button[aria-label="More actions"]')],
             crop=(1126, 147, 1723, 346), mark=(260, 60, 444, 104), wait=6000),
    ],
    'sites-add-a-building': [
        # Steps 4-8: Add Building, starting with the site's address.
        dict(file='04-add-building-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add building', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'sites-add-a-wi-fi-network-to-a-building': [
        # Step 3: Tower A's Details panel, Add beside the Wi-Fi allow-list.
        dict(file='03-wi-fi-allow-list.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A')],
             crop=(1320, 310, 1715, 780), mark=(304, 156, 372, 194), wait=6000),
    ],
    'sites-manage-the-floors-of-a-building': [
        # Step 4: Manage floors for Tower A.
        dict(file='04-manage-floors-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK('button[aria-label="More actions"]'),
                    CLICK_TEXT('Manage floors')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'sites-place-doors-on-a-floor-plan': [
        # Step 4: Manage doors for Level 8, with the emergency exit's pin.
        dict(file='04-manage-doors-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK_TEXT('Manage doors', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'sites-add-an-area': [
        # Steps 3-9: the Configure Area panel for KL HQ.
        dict(file='03-configure-area-panel.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add area', 'button')],
             crop_el='.MuiDrawer-paper', viewport=(1750, 1100), wait=6000),
    ],
    'sites-find-a-site-building-or-floor': [
        # Step 2: the site list searched for Level 8, the search box marked.
        dict(file='02-search-site-list.webp',
             route='/user-admin/sites',
             steps=["(()=>{const i=document.querySelector('input[placeholder^=\"Search sites, buildings\"]');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Level 8');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 80, 1732, 480), mark=(12, 79, 316, 114), wait=6000),
    ],
    'sites-edit-a-building': [
        # Step 3: Edit Building for Tower A.
        dict(file='03-edit-building-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK('button[aria-label="More actions"]'),
                    CLICK_TEXT('Edit building')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'sites-edit-a-floor': [
        # Step 3: Edit floor for Level 8 — HR & People Ops.
        dict(file='03-edit-floor-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Edit floor')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'sites-see-who-is-inside-an-area': [
        # Step 3: the Lobby Area page on People Inside.
        dict(file='03-area-page.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=['true'],
             crop=(88, 80, 1732, 700), wait=4000),
    ],
    'sites-edit-an-area': [
        # Step 3: Configure Area for Lobby Area, filled in.
        dict(file='03-configure-area-panel.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=[CLICK_TEXT('Edit', 'button')],
             crop_el='.MuiDrawer-paper', viewport=(1750, 1100), wait=4000),
    ],
    'sites-delete-an-area': [
        # Step 3: the Lobby Area page header, Delete marked.
        dict(file='03-delete-button.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=['true'],
             crop=(88, 80, 1732, 300), mark=(1540, 58, 1626, 98), wait=4000),
    ],
    'sites-delete-a-site-building-or-floor': [
        # Step 3: Training Centre's More actions menu, Delete building marked.
        dict(file='03-delete-building-menu.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Penang Branch — Bayan Lepas'), CLICK_TEXT('Training Centre'),
                    CLICK('button[aria-label="More actions"]')],
             crop=(440, 147, 1723, 346), mark=(1090, 134, 1264, 178), wait=6000),
    ],
    # sign-in-to-sentritec-one: the sign-in pages fill the right half of
    # the window, so the shot is cropped to that half.
    'sign-in-to-sentritec-one': [
        # Step 2: Get started, Email Address marked.
        dict(file='02-get-started.webp', route='/login', steps=[SIGNIN_EMAIL],
             crop=(1080, 200, 1520, 700), mark=(35, 153, 403, 205)),
        # Email link, step 3 result: How would you like to sign in?,
        # Send me a link marked.
        dict(file='03-how-would-you-like-to-sign-in.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button')],
             crop=(1080, 200, 1520, 700), mark=(35, 209, 403, 261)),
        # Email link, step 4 result: Check your inbox.
        dict(file='04-check-your-inbox.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Send me a link', 'button')],
             crop=(1080, 240, 1520, 680)),
        # Password, step 4 result: Enter your password.
        dict(file='04-enter-your-password.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Password', 'button')],
             crop=(1080, 200, 1520, 700)),
        # Google or Microsoft, step 2: Get started, both buttons marked.
        dict(file='02-google-and-microsoft.webp', route='/login', steps=['true'],
             crop=(1080, 200, 1520, 700), mark=(35, 365, 403, 417)),
        # Reset, step 5: Enter your password, Forgot Password? marked.
        dict(file='05-forgot-password-link.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Password', 'button')],
             crop=(1080, 200, 1520, 700), mark=(155, 334, 283, 363)),
        # Reset, step 6: Reset your password, Send reset link marked.
        dict(file='06-reset-your-password.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Password', 'button'), CLICK_TEXT('Forgot Password?')],
             crop=(1080, 200, 1520, 700), mark=(35, 314, 403, 366)),
        # Sign out, step 2: the menu under the admin's name, Logout marked.
        dict(file='02-logout-menu.webp', route='/user-admin/dashboard',
             steps=[CLICK_TEXT('Mei Ling Wong', 'p')],
             crop=(900, 0, 1732, 200), mark=(546, 144, 772, 187)),
    ],
    # manage-your-profile: the menu under the admin's name, and the page.
    'manage-your-profile': [
        # Step 1: the menu under the admin's name, My Profile marked.
        dict(file='01-my-profile-menu.webp', route='/user-admin/profile',
             steps=[CLICK_TEXT('Mei Ling Wong', 'p')],
             crop=(900, 0, 1732, 200), mark=(547, 72, 771, 141)),
        # Step 2 result: the My Profile page.
        dict(file='02-my-profile-page.webp', route='/user-admin/profile', steps=['true'],
             crop=(98, 95, 1732, 875)),
        # Change your password, step 6: the Change Password half of the
        # Security card, Update Password marked.
        dict(file='06-update-password.webp', route='/user-admin/profile', steps=['true'],
             crop=(448, 475, 1090, 895), mark=(21, 356, 177, 400)),
    ],
    # find-a-user, send-an-invitation, delete-users: every shot runs
    # `steps`, so all are the 1732px kind and the mark boxes below are
    # measured in it. Each first adds Ali Rahman and filters the User list
    # to him (ADD_ALI_AND_FILTER).
    'find-a-user': [
        # Step 3: Ali typed under User; the box marked.
        dict(file='03-filter-by-name.webp',
             route='/user-admin/users',
             steps=[*ADD_ALI_AND_FILTER],
             crop=(88, 200, 1732, 440),
             mark=(96, 72, 344, 107),
             wait=4000),
    ],
    'send-an-invitation': [
        # Option A: Ali's row, the Send invitation icon marked.
        dict(file='03-send-invitation-icon.webp',
             route='/user-admin/users',
             steps=[*ADD_ALI_AND_FILTER],
             crop=(88, 200, 1732, 400),
             mark=(1557, 131, 1591, 165),
             wait=4000),
        # Option B: Ali Rahman added at the top; Ali, Sarah Chen and Rohan
        # Kumar (all Manual) checked; the bar's Send invitation icon marked.
        dict(file='03-bulk-send-invitation-icon.webp',
             route='/user-admin/users',
             steps=[*ADD_ALI_AND_FILTER[:-1],
                    "(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                    "b[0].click();b[1].click();b[4].click();return true})()"],
             crop=(88, 200, 1732, 720),
             mark=(1484, 19, 1520, 55),
             wait=4000),
        # Option C: Adam Yusof's Mobile App section, Send invitation marked.
        # (Ali Rahman lives only in the Users page's memory, so his details
        # page cannot open.)
        dict(file='03-details-send-invitation.webp',
             route='/user-admin/users/u18',
             steps=['true'],
             crop=(88, 80, 1732, 810),
             mark=(1494, 548, 1612, 584),
             wait=4000),
    ],
    'edit-a-user': [
        # Option A: Adam Yusof's User Details card, the Edit icon marked.
        # (Ali Rahman is not in the demo data, so his details page cannot open.)
        dict(file='03-edit-icon.webp',
             route='/user-admin/users/u18',
             steps=['true'],
             crop=(88, 90, 400, 690),
             mark=(249, 91, 283, 125)),
        # Option A: the Edit User dialog for Adam Yusof.
        dict(file='03-edit-user-dialog.webp',
             route='/user-admin/users/u18',
             steps=[CLICK('button[aria-label="Edit"]')],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    'delete-users': [
        # Option A: Ali's row, the Delete user icon marked.
        dict(file='03-delete-user-icon.webp',
             route='/user-admin/users',
             steps=[*ADD_ALI_AND_FILTER],
             crop=(88, 200, 1732, 400),
             mark=(1585, 131, 1619, 165),
             wait=4000),
        # Option B: Ali Rahman added at the top; Ali, Sarah Chen and Rohan
        # Kumar (all Manual) checked; the bar's Delete users icon marked.
        dict(file='03-bulk-delete-users-icon.webp',
             route='/user-admin/users',
             steps=[*ADD_ALI_AND_FILTER[:-1],
                    "(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                    "b[0].click();b[1].click();b[4].click();return true})()"],
             crop=(88, 200, 1732, 720),
             mark=(1541, 19, 1577, 55),
             wait=4000),
        # Option C: Adam Yusof's User Details card, the Delete user icon
        # marked. (Ali Rahman's details page cannot open.)
        dict(file='03-details-delete-user-icon.webp',
             route='/user-admin/users/u18',
             steps=['true'],
             crop=(88, 90, 400, 690),
             mark=(219, 91, 253, 125),
             wait=4000),
    ],
    'add-a-user': [
        # Step 1: the side menu (collapsed to icons by default), Users marked.
        dict(file='01-users-in-side-menu.webp',
             route='/user-admin/users',
             crop=(0, 0, 420, 320),
             mark=(18, 208, 70, 260)),
        # Step 8: the Add User dialog filled in for Ali Rahman, Set
        # validity period checked; the box and dates marked.
        dict(file='08-set-validity-period.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Add User', 'button'), ADD_USER_FILL, *ADD_USER_FINANCE,
                    CLICK_TEXT('Set validity period', 'p')],
             crop_el='.MuiDialog-paper',
             mark=(8, 256, 584, 352),
             wait=4000),
    ],
    'create-a-user-group': [
        # Steps 3-6: the New Group dialog.
        dict(file='03-new-group-dialog.webp',
             route='/user-admin/users?tab=groups',
             steps=[CLICK_TEXT('New Group', 'button')],
             crop=(258, 108, 1474, 796),
             wait=3000),
    ],
    # --- user group guides (add-users-to-a-group, edit-a-user-group,
    # import-groups-from-scim, delete-a-user-group) ---
    'add-users-to-a-group': [
        # Option A step 2: three rows checked, Assign to group marked in
        # the bar (a `steps` shot is 1732px wide).
        dict(file='03-assign-to-group-icon.webp',
             route='/user-admin/users',
             steps=[CLICK('tbody tr:first-child input[type=checkbox]'),
                    engine.SELECT_ROWS_2_3],
             crop=(88, 200, 1732, 560),
             mark=(1401, 16, 1441, 56),
             wait=4000),
        # Option A step 3: the Assign to group dialog, IT and Executive checked.
        dict(file='03-assign-to-group-dialog.webp',
             route='/user-admin/users',
             steps=[CLICK('tbody tr:first-child input[type=checkbox]'),
                    engine.SELECT_ROWS_2_3,
                    CLICK('button[aria-label="Assign to group"]'),
                    CLICK_TEXT('IT', '.MuiDialog-paper p'),
                    CLICK_TEXT('Executive', '.MuiDialog-paper p')],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    'edit-a-user-group': [
        # Step 3: the Group list, the pencil on the IT row marked. The
        # no-op step makes this a 1732px shot like the others.
        dict(file='03-edit-group-icon.webp',
             route='/user-admin/users?tab=groups',
             steps=['true'],
             crop=(88, 95, 1732, 720),
             mark=(1555, 445, 1595, 485),
             wait=3000),
        # Step 5: Edit Group for IT, Sarah Chen checked, the move arrow marked.
        # (Ali Rahman is not in the demo data, so he cannot be shown here.)
        dict(file='05-edit-group-dialog.webp',
             route='/user-admin/users?tab=groups',
             steps=[GROUP_ROW_BUTTON('IT', 'Edit group members'),
                    CLICK_TEXT('Sarah Chen', '.MuiDialog-paper p')],
             crop_el='.MuiDialog-paper',
             mark=(381, 328, 421, 368),
             wait=4000),
    ],
    'import-groups-from-scim': [
        # Step 4: the menu under the New Group arrow, Import SCIM Group marked.
        dict(file='04-import-scim-group-menu.webp',
             route='/user-admin/users?tab=groups',
             steps=[CLICK('button[aria-label="More group options"]')],
             crop=(1150, 140, 1732, 300),
             mark=(322, 54, 570, 116),
             wait=3000),
        # Steps 5-6: Customer Success and Lobby & Reception checked.
        dict(file='06-import-scim-group-dialog.webp',
             route='/user-admin/users?tab=groups',
             steps=[CLICK('button[aria-label="More group options"]'),
                    CLICK_TEXT('Import SCIM Group', 'p'),
                    CLICK_TEXT('Customer Success', '.MuiDialog-paper p'),
                    CLICK_TEXT('Lobby & Reception', '.MuiDialog-paper p')],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    'delete-a-user-group': [
        # Step 4: the Project Phoenix row menu, Delete group marked.
        dict(file='04-delete-group-menu.webp',
             route='/user-admin/users?tab=groups',
             steps=[GROUP_ROW_BUTTON('Project Phoenix', 'More actions')],
             crop=(88, 740, 1732, 960),
             mark=(1462, 125, 1640, 173),
             viewport=(1750, 1200),
             wait=3000),
    ],
    # --- CSV import and credential guides. Every shot here has `steps`, so
    # it renders 1732px wide; marks were measured in that kind of shot. ---
    'import-users-from-a-csv-file': [
        # Step 2: the Import menu open, Import users (CSV) marked.
        dict(file='02-import-users-menu-item.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Import', 'button')],
             crop=(1150, 120, 1732, 330),
             mark=(212, 77, 452, 133),
             wait=4000),
        # Step 6: Step 2 of 3 - Configure, Overwrite existing users marked.
        dict(file='06-configure-step.webp',
             route='/user-admin/users',
             steps=[*CSV_USERS_OPEN, CSV_DROP(CSV_USERS, 'new-staff.csv'),
                    CLICK_TEXT('Next', 'button')],
             crop_el='.MuiDialog-paper',
             mark=(994, 94, 1060, 140),
             wait=4000),
        # Step 7: Step 3 of 3 - Review, two rows that cannot be imported.
        dict(file='07-review-step.webp',
             route='/user-admin/users',
             steps=[*CSV_USERS_OPEN, CSV_DROP(CSV_USERS, 'new-staff.csv'),
                    CLICK_TEXT('Next', 'button'), CLICK_TEXT('Next', 'button')],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    'import-credentials-from-a-csv-file': [
        # Step 2: the Import menu open, Import credentials (CSV) marked.
        dict(file='02-import-credentials-menu-item.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Import', 'button')],
             crop=(1150, 120, 1732, 330),
             mark=(212, 135, 452, 191),
             wait=4000),
        # Step 6: Step 2 of 3 - Review, one row that cannot be imported.
        dict(file='06-review-step.webp',
             route='/user-admin/users',
             steps=[*CSV_CREDS_OPEN, CSV_DROP(CSV_CREDS, 'staff-credentials.csv'),
                    CLICK_TEXT('Next', 'button')],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    'give-a-user-a-credential': [
        # Step 2: Sarah Chen's details page, the Credentials tab marked. The
        # no-op step makes this a 1732px shot like the others. (Ali Rahman
        # is not in the demo data, so his details page cannot open.)
        dict(file='02-credentials-tab.webp',
             route='/user-admin/users/u1',
             steps=["(()=>true)()"],
             crop=(88, 80, 1732, 810),
             mark=(318, 78, 446, 122),
             wait=4000),
        # Option A: the Set Pin dialog with a generated Pin.
        dict(file='03-set-pin-dialog.webp',
             route='/user-admin/users/u1',
             steps=[CLICK('button[aria-label="Set Pin"]'),
                    CLICK('button[aria-label="Generate random Pin"]')],
             crop_el='.MuiDialog-paper',
             wait=4000),
        # Option B: the Add new keycard dialog with a scanned UID.
        dict(file='03-add-new-keycard-dialog.webp',
             route='/user-admin/users/u1',
             steps=[CLICK('button[aria-label="Add new card"]'),
                    CLICK('button[aria-label="Scan card"]')],
             crop_el='.MuiDialog-paper',
             wait=4000),
        # Option C: the Upload Photos dialog.
        dict(file='03-upload-photos-dialog.webp',
             route='/user-admin/users/u1',
             steps=[CLICK_TEXT('Upload photo', 'button')],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    # --- find-your-way-around (Getting started). Every shot runs `steps`
    # (a no-op 'true' when there is nothing to click), so all are the
    # 1732px kind; marks were measured in that kind of shot. ---
    'find-your-way-around': [
        # The side menu as it opens: icons only, Expand menu (the logo) marked.
        dict(file='01-side-menu-collapsed.webp',
             route='/user-admin/dashboard',
             steps=['true'],
             crop=(0, 0, 100, 900),
             mark=(22, 21, 66, 61)),
        # The side menu expanded, the collapse arrows marked.
        dict(file='01-side-menu-expanded.webp',
             route='/user-admin/dashboard',
             steps=["(()=>{document.querySelector('img[alt=SentriTec]').click();return true})()"],
             crop=(0, 0, 264, 900),
             mark=(206, 29, 238, 61)),
        # Step 1: pointing at Settings opens the list of its pages; the
        # Settings icon marked. MUI tooltips open on mouseover.
        dict(file='01-settings-flyout.webp',
             route='/user-admin/dashboard',
             steps=["(()=>{document.querySelector('a[href=\"/user-admin/settings\"]').parentElement"
                    ".dispatchEvent(new MouseEvent('mouseover',{bubbles:true}));return true})()"],
             crop=(0, 600, 320, 900),
             mark=(22, 237, 66, 281)),
        # The top bar on the Users page, left to right.
        dict(file='02-top-bar.webp',
             route='/user-admin/users',
             steps=['true'],
             crop=(88, 6, 1732, 78)),
        # The menu under the admin's name: My Profile, email, Logout.
        dict(file='02-profile-menu.webp',
             route='/user-admin/dashboard',
             steps=[CLICK_TEXT('Mei Ling Wong', 'p')],
             crop=(900, 0, 1732, 200)),
        # The Dashboard, whole page.
        dict(file='03-dashboard.webp',
             route='/user-admin/dashboard',
             steps=['true'],
             crop=(88, 76, 1732, 1545),
             viewport=(1750, 1560),
             wait=5000),
    ],
    # --- manage-doors-and-access-levels. Every shot runs `steps`, so all
    # are the 1732px kind. Doors use Finance & Legal Entry (door5) and its
    # controller (ctrl-finance). ---
    'doors-add-a-door': [
        # Step 2: the Controllers tab, Add Entity on the first row marked.
        dict(file='02-add-entity-icon.webp',
             route='/user-admin/access?tab=controllers',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(911, 149, 949, 187)),
    ],
    'doors-edit-a-door': [
        # Step 3: the Door Details card, Edit door marked.
        dict(file='03-edit-door-icon.webp',
             route='/user-admin/doors/door5',
             steps=['true'],
             crop=(88, 90, 1732, 560),
             mark=(1555, 85, 1589, 119)),
        # Step 4: the Edit door dialog for Finance & Legal Entry.
        dict(file='04-edit-door-dialog.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK('button[aria-label="Edit door"]')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=4000),
        # Change the door's installer setup, step 3: the Edit Door wizard
        # at Installer setup, opened from the controller's Ports & Entities.
        dict(file='03-installer-setup-step.webp',
             route='/user-admin/access/controllers/ctrl-finance',
             steps=["(()=>{const e=[...document.querySelectorAll('[role=button]')].find(x=>"
                    "x.textContent.includes('Finance & Legal Entry'));"
                    "if(!e)throw new Error('door not found');e.click();return true})()",
                    CLICK_TEXT('Next', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1300), wait=4000),
    ],
    'doors-find-a-door': [
        # Step 3: Finance typed in Search doors…; the Filter icon marked.
        dict(file='03-filter-icon.webp',
             route='/user-admin/access',
             steps=["(()=>{const i=document.querySelector('input[placeholder^=\"Search doors\"]');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Finance');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 136, 1732, 560),
             mark=(901, 86, 945, 130), wait=4000),
    ],
    'doors-delete-a-door': [
        # Step 2: the Door Details card, Delete door marked.
        dict(file='02-delete-door-icon.webp',
             route='/user-admin/doors/door5',
             steps=['true'],
             crop=(88, 90, 1732, 560),
             mark=(1585, 85, 1619, 119)),
    ],
    'doors-override-a-doors-schedule': [
        # Steps 3-4: the Override Door Schedule dialog.
        dict(file='02-override-door-schedule.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK_TEXT('Override', 'button')],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'doors-change-an-access-levels-doors-or-user-groups': [
        # Option A step 3: Edit door, the Assign Access Level card.
        dict(file='03-assign-access-level.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK('button[aria-label="Edit door"]')],
             crop_el='.MuiDialog-paper', mark=(795, 57, 1179, 583),
             viewport=(1750, 1200), wait=4000),
    ],
    'doors-add-an-aux-input-or-output': [
        # Option A step 2: Add AUX Input at Settings, a name entered.
        dict(file='03-add-aux-input-dialog.webp',
             route='/user-admin/access?tab=controllers',
             steps=["(()=>{document.querySelector('[aria-label=\"Add Entity\"] button').click();return true})()",
                    CLICK_TEXT('AUX input', '.MuiDialog-paper p,.MuiDialog-paper span,.MuiDialog-paper div'),
                    DOORS_FILL('Name', 'Lobby panic button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=4000),
    ],
    'doors-activate-and-release-a-lockdown': [
        # Step 2: the panel beside the list, Activate marked.
        dict(file='02-activate-button.webp',
             route='/user-admin/access?tab=lockdowns',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(1502, 89, 1615, 133)),
    ],
    'doors-set-a-doors-schedule-and-exceptions': [
        # Step 3: the Schedule tab, Edit schedule marked.
        dict(file='03-edit-schedule-icon.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK_TEXT('Schedule', 'button[role=tab]')],
             crop=(88, 90, 1732, 640),
             mark=(263, 83, 295, 115)),
    ],
    'doors-set-a-doors-access-methods': [
        # Step 2: the door page header, Access methods marked.
        dict(file='02-access-methods-icon.webp',
             route='/user-admin/doors/door5',
             steps=['true'],
             crop=(88, 90, 1732, 400),
             mark=(1596, 12, 1632, 48)),
    ],
    'doors-unlock-one-door': [
        # Step 3: the panel beside the door list, Remote unlock marked.
        dict(file='03-remote-unlock-icon.webp',
             route='/user-admin/access',
             steps=['true'],
             crop=(88, 136, 1732, 800),
             mark=(1567, 93, 1611, 137)),
    ],
    'doors-unlock-every-door': [
        # Step 2: the Doors tab toolbar, Unlock all doors marked.
        dict(file='02-unlock-all-doors-icon.webp',
             route='/user-admin/access',
             steps=['true'],
             crop=(88, 136, 1732, 500),
             mark=(857, 86, 901, 130)),
    ],
    'doors-create-an-access-level': [
        # Step 6: New Access Level, Mon-Fri 9 AM-6 PM dragged, one door
        # checked through the door search.
        dict(file='06-new-access-level.webp',
             route='/user-admin/access?tab=levels',
             steps=[CLICK_TEXT('New Level', 'button'),
                    DOORS_FILL('Name', 'Finance Office Hours'),
                    *DOORS_DRAG(1, 9, 5, 18),
                    CLICK_TEXT('Assign Doors', '.MuiDialog-paper p'),
                    "(()=>{const i=document.querySelector('.MuiDialog-paper input[placeholder^=\"Search by site\"]');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Finance');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()",
                    "(()=>{const p=[...document.querySelectorAll('.MuiDialog-paper p')]"
                    ".find(x=>x.textContent.trim()==='Finance & Legal Entry');"
                    "p.parentElement.querySelector('input[type=checkbox]').click();return true})()"],
             crop_el='.MuiDialog-paper', viewport=(1750, 1300), wait=4000),
    ],
    'doors-change-a-controllers-settings': [
        # Step 3: the controller page header, Controller settings marked.
        dict(file='03-controller-settings-icon.webp',
             route='/user-admin/access/controllers/ctrl-finance',
             steps=['true'],
             crop=(88, 84, 1732, 500),
             mark=(1596, 12, 1632, 48)),
    ],
    'doors-create-a-lockdown-scenario': [
        # Step 4: Create Lockdown Scenario with a name and a message.
        dict(file='04-create-lockdown-scenario.webp',
             route='/user-admin/access?tab=lockdowns',
             steps=[CLICK_TEXT('New Lockdown', 'button'),
                    DOORS_FILL('Lockdown Name', 'Finance Floor Lockdown'),
                    DOORS_FILL('Emergency Message', 'Stay in your room and lock the door. Wait for the all-clear.')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=4000),
    ],
    'doors-edit-duplicate-or-delete-a-lockdown-scenario': [
        # Step 2: the panel beside the list, More actions marked.
        dict(file='02-more-actions-icon.webp',
             route='/user-admin/access?tab=lockdowns',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(1466, 92, 1504, 130)),
    ],
    # --- manage-temporary-keys. Every shot runs `steps`, so all are the
    # 1732px kind. The visitor is Andrew Lim, the first demo key. ---
    'tempkeys-issue-a-temporary-key': [
        # Steps 2-6: Add Temp Key filled in for Andrew Lim, Lobby & Reception
        # checked and its doors shown.
        dict(file='06-add-temp-key-dialog.webp',
             route='/user-admin/temporary-keys',
             steps=[CLICK_TEXT('Add Temp Key', 'button'),
                    DOORS_FILL('Guest Name', 'Andrew Lim'),
                    DOORS_FILL('Purpose', 'Supplier meeting'),
                    DOORS_FILL('Email', 'andrew.lim@acmesuppliers.com'),
                    CLICK_TEXT('Lobby & Reception', '.MuiDialog-paper p'),
                    "(()=>{document.querySelector('.MuiDialog-paper button[aria-label=\"Expand doors\"]').click();return true})()"],
             crop_el='.MuiDialog-paper', wait=3000),
    ],
    'tempkeys-share-a-temporary-key': [
        # Step 2: the list, View temporary key on Andrew Lim's row marked.
        dict(file='02-view-temporary-key-icon.webp',
             route='/user-admin/temporary-keys',
             steps=['true'],
             crop=(88, 90, 1732, 520),
             mark=(1559, 182, 1593, 216),
             wait=3000),
    ],
    'tempkeys-find-a-temporary-key': [
        # Step 2: Andrew typed in the box under Name; the box marked.
        dict(file='02-filter-by-name.webp',
             route='/user-admin/temporary-keys',
             steps=["(()=>{const i=document.querySelectorAll('thead input')[1];"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Andrew');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 90, 1732, 400),
             mark=(120, 122, 408, 158),
             wait=3000),
    ],
    'tempkeys-revoke-temporary-keys': [
        # Option A step 1: the list, Revoke on Andrew Lim's row marked.
        dict(file='02-revoke-icon.webp',
             route='/user-admin/temporary-keys',
             steps=['true'],
             crop=(88, 90, 1732, 520),
             mark=(1586, 181, 1619, 214),
             wait=3000),
    ],
    'tempkeys-change-the-temporary-keys-settings': [
        # Step 2: the Temporary Keys settings panel as it opens.
        dict(file='02-settings-panel.webp',
             route='/user-admin/temporary-keys',
             steps=[CLICK('button[aria-label="Temporary Keys settings"]')],
             crop_el='.MuiDrawer-paper', wait=3000),
    ],
    # --- set-up-sentritec-one-for-the-first-time (Getting started). Only
    # the starting control that is hard to find from the words: the Add
    # Entity icon on a device row; 1732px `steps` shot. ---
    'set-up-sentritec-one-for-the-first-time': [
        # Steps 1, 2, 3 and 5: each page with the button that starts the
        # step marked.
        dict(file='01-add-site-button.webp',
             route='/user-admin/sites',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1522, 8, 1636, 52), wait=9000),
        dict(file='02-add-device-button.webp',
             route='/user-admin/devices',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1505, 8, 1636, 52)),
        dict(file='03-add-user-button.webp',
             route='/user-admin/users',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1518, 60, 1636, 104)),
        dict(file='05-new-schedule-button.webp',
             route='/user-admin/schedules',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1487, 60, 1636, 104)),
        dict(file='04-add-entity-icon.webp',
             route='/user-admin/access?tab=controllers',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(911, 149, 949, 187)),
    ],
}

def capture_lock():
    """One capture at a time: the engine always serves on the same ports,
    so two writers capturing together would fight over them."""
    import os
    import time
    lock = HERE / '.capture.lock'
    for _ in range(600):
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            return lock
        except FileExistsError:
            # A lock older than 15 minutes belongs to a run that died.
            if time.time() - lock.stat().st_mtime > 900:
                lock.unlink(missing_ok=True)
                continue
            if _ == 0:
                print('another capture is running; waiting for it to finish')
            time.sleep(2)
    sys.exit('gave up waiting for the capture lock (.capture.lock)')


if __name__ == '__main__':
    engine.UI = HERE / 'ui'
    # The engine matches its argument as a substring ('edit-a-user' would
    # also take 'edit-a-user-group'), so narrow SHOTS to the exact slug here.
    if len(sys.argv) > 1:
        slug = sys.argv[1]
        if slug not in SHOTS:
            sys.exit(f'No shots for "{slug}". Guides with shots: ' + ', '.join(SHOTS))
        engine.SHOTS = {slug: SHOTS[slug]}
        del sys.argv[1:]
    else:
        engine.SHOTS = SHOTS
    lock = capture_lock()
    try:
        engine.main()
    finally:
        lock.unlink(missing_ok=True)
