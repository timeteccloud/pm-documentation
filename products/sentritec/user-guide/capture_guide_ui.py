#!/usr/bin/env python3
"""
Capture the user guide screenshots from the running app.

Same engine as docs/srs/capture_srs_ui.py (headless Chrome over a static
`vite build`, crop, red `mark` box, WebP); only the shot list and the
output folder differ. Shots go to docs/user-guide/ui/<slug>/.

    cd frontend && npx vite build                  # once, or after a UI change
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
CSV_WAIT = "new Promise(r=>setTimeout(()=>r(true),3800))"   # the 3 s import
CSV_USERS_OPEN = [CLICK_TEXT('Import', 'button'), CLICK_TEXT('Import users (CSV)', 'p')]
CSV_CREDS_OPEN = [CLICK_TEXT('Import', 'button'), CLICK_TEXT('Import credentials (CSV)', 'p')]

# One key per task; its shots go in ui/<key>/. A guide covers a module,
# so one guide uses several keys.
SHOTS = {
    # find-a-user, send-an-invitation, edit-a-user, delete-users: every shot
    # runs `steps` (a no-op 'true' when there is nothing to click), so all
    # are the 1732px kind and the mark boxes below are measured in it.
    # The first step of most filters the User list to Adam Yusof (u18,
    # Not invited, Manual) by typing into the box under the User heading.
    'find-a-user': [
        # Step 3: Adam typed under User; the box marked.
        dict(file='03-filter-by-name.webp',
             route='/user-admin/users',
             steps=["(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Adam');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 200, 1732, 440),
             mark=(96, 72, 344, 107)),
        # Step 4: the Status filter open, its box marked.
        dict(file='04-status-filter.webp',
             route='/user-admin/users',
             steps=["(()=>{const c=document.querySelector('thead tr:nth-child(2) th:nth-child(9) [role=combobox]');"
                    "c.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,button:0}));return true})()"],
             crop=(1150, 200, 1732, 470),
             mark=(325, 72, 448, 107)),
        # Step 5 result: Adam Yusof's details page.
        dict(file='05-user-details-page.webp',
             route='/user-admin/users/u18',
             steps=['true'],
             crop=(88, 85, 1732, 840)),
    ],
    'send-an-invitation': [
        # Option A: Adam's row, the Send invitation icon marked.
        dict(file='03-send-invitation-icon.webp',
             route='/user-admin/users',
             steps=["(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Adam');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 200, 1732, 400),
             mark=(1557, 131, 1591, 165)),
        # Option A: the Send invitation? dialog.
        dict(file='03-send-invitation-dialog.webp',
             route='/user-admin/users',
             steps=["(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Adam');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()",
                    CLICK('tbody button[aria-label="Send invitation"]')],
             crop_el='.MuiDialog-paper'),
        # Option A result: Status Pending and the message; Status marked.
        dict(file='03-status-pending.webp',
             route='/user-admin/users',
             steps=["(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Adam');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()",
                    CLICK('tbody button[aria-label="Send invitation"]'),
                    CLICK_TEXT('Send', 'button')],
             crop=(88, 0, 1732, 400),
             mark=(1375, 318, 1522, 379)),
        # Option B: Sarah Chen, Rohan Kumar and Siti Hassan checked; the
        # bar's Send invitation icon marked.
        dict(file='03-bulk-send-invitation.webp',
             route='/user-admin/users',
             steps=["(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                    "b[0].click();b[3].click();b[4].click();return true})()"],
             crop=(88, 200, 1732, 720),
             mark=(1484, 19, 1520, 55)),
    ],
    'edit-a-user': [
        # Option A: the User Details card, the Edit icon marked.
        dict(file='03-edit-icon.webp',
             route='/user-admin/users/u18',
             steps=['true'],
             crop=(88, 90, 400, 690),
             mark=(249, 91, 283, 125)),
        # Option A: the Edit User dialog for Adam Yusof.
        dict(file='03-edit-user-dialog.webp',
             route='/user-admin/users/u18',
             steps=[CLICK('button[aria-label="Edit"]')],
             crop_el='.MuiDialog-paper'),
        # Option B: the Door Access row and switch marked.
        dict(file='03-door-access-switch.webp',
             route='/user-admin/users/u18',
             steps=['true'],
             crop=(88, 90, 400, 690),
             mark=(21, 515, 290, 568)),
        # Option B: the Disable door access? dialog.
        dict(file='03-disable-door-access-dialog.webp',
             route='/user-admin/users/u18',
             steps=["(()=>{document.querySelector('.MuiSwitch-input').click();return true})()"],
             crop_el='.MuiDialog-paper'),
    ],
    'delete-users': [
        # Option A: Adam's row, the Delete user icon marked.
        dict(file='03-delete-user-icon.webp',
             route='/user-admin/users',
             steps=["(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Adam');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 200, 1732, 400),
             mark=(1585, 131, 1619, 165)),
        # Option A: the Delete user? dialog.
        dict(file='03-delete-user-dialog.webp',
             route='/user-admin/users',
             steps=["(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Adam');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()",
                    CLICK('tbody button[aria-label="Delete user"]')],
             crop_el='.MuiDialog-paper'),
        # Option B: three rows checked, the bar's Delete users icon marked.
        dict(file='03-delete-users-icon.webp',
             route='/user-admin/users',
             steps=["(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                    "b[0].click();b[3].click();b[4].click();return true})()"],
             crop=(88, 200, 1732, 720),
             mark=(1541, 19, 1577, 55)),
        # Option B: the Delete 3 users? dialog.
        dict(file='03-delete-users-dialog.webp',
             route='/user-admin/users',
             steps=["(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                    "b[0].click();b[3].click();b[4].click();return true})()",
                    CLICK('button[aria-label="Delete users"]')],
             crop_el='.MuiDialog-paper'),
    ],
    'add-a-user': [
        # Step 1: the side menu (collapsed to icons by default), Users marked.
        dict(file='01-users-in-side-menu.webp',
             route='/user-admin/users',
             crop=(0, 0, 420, 320),
             mark=(18, 208, 70, 260)),
        # Step 3: Import and Add User, Add User marked. A plain shot is
        # 1750px wide (a `steps` shot is narrower), so the button sits at
        # x 1624-1732 here.
        dict(file='03-add-user-button.webp',
             route='/user-admin/users',
             crop=(1380, 130, 1750, 200),
             mark=(242, 10, 364, 62)),
        # Step 3 result: the empty Add User dialog.
        dict(file='03-add-user-dialog.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Add User', 'button')],
             crop_el='.MuiDialog-paper',
             wait=4000),
        # Step 8: Set validity period checked, the box and dates marked.
        dict(file='08-set-validity-period.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Add User', 'button'), ADD_USER_FILL, *ADD_USER_FINANCE,
                    CLICK_TEXT('Set validity period', 'p')],
             crop_el='.MuiDialog-paper',
             mark=(8, 256, 584, 352),
             wait=4000),
        # Step 9: Assign as admin checked and Front Desk Admin selected.
        dict(file='09-assign-as-admin.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Add User', 'button'), ADD_USER_FILL, *ADD_USER_FINANCE,
                    CLICK_TEXT('Assign as admin', 'p'),
                    "(()=>{const c=[...document.querySelectorAll('.MuiDialog-paper [role=combobox]')].pop();"
                    "c.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,button:0}));return true})()",
                    CLICK_TEXT('Front Desk Admin', 'li[role=option]')],
             crop_el='.MuiDialog-paper',
             mark=(8, 298, 584, 394),
             wait=4000),
        # Step 11 result: Ali Rahman at the top of the list, with the
        # "Ali Rahman added" message; his row marked.
        dict(file='11-new-user-in-list.webp',
             route='/user-admin/users',
             steps=[CLICK_TEXT('Add User', 'button'), ADD_USER_FILL, *ADD_USER_FINANCE,
                    CLICK_TEXT('Create', 'button')],
             crop=(88, 0, 1750, 460),
             mark=(3, 311, 1633, 386),
             wait=4000),
    ],
    'create-a-user-group': [
        # Step 2: the Group tab, New Group marked.
        dict(file='02-new-group-button.webp',
             route='/user-admin/users?tab=groups',
             crop=(88, 95, 1745, 520),
             mark=(1500, 46, 1655, 97)),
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
        # Step 3: the Group list, the pencil on the IT row marked.
        dict(file='03-edit-group-icon.webp',
             route='/user-admin/users?tab=groups',
             crop=(88, 95, 1745, 720),
             mark=(1573, 446, 1613, 486)),
        # Step 5: Edit Group for IT, Sarah Chen checked, the move arrow marked.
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
        # Step 5: the confirmation.
        dict(file='05-delete-group-confirm.webp',
             route='/user-admin/users?tab=groups',
             steps=[GROUP_ROW_BUTTON('Project Phoenix', 'More actions'),
                    CLICK_TEXT('Delete group', 'li')],
             crop_el='.MuiDialog-paper',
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
        # Step 3: Step 1 of 3 - Upload, Download template marked.
        dict(file='03-upload-step.webp',
             route='/user-admin/users',
             steps=[*CSV_USERS_OPEN],
             crop_el='.MuiDialog-paper',
             mark=(693, 99, 1059, 141),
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
        # Step 8: the result dialog after Create.
        dict(file='08-import-result.webp',
             route='/user-admin/users',
             steps=[*CSV_USERS_OPEN, CSV_DROP(CSV_USERS, 'new-staff.csv'),
                    CLICK_TEXT('Next', 'button'), CLICK_TEXT('Next', 'button'),
                    CLICK_TEXT('Create', 'button'), CSV_WAIT],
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
        # Step 3: Step 1 of 3 - Upload, Download template marked.
        dict(file='03-upload-step.webp',
             route='/user-admin/users',
             steps=[*CSV_CREDS_OPEN],
             crop_el='.MuiDialog-paper',
             mark=(693, 99, 1059, 141),
             wait=4000),
        # Step 6: Step 2 of 3 - Review, one row that cannot be imported.
        dict(file='06-review-step.webp',
             route='/user-admin/users',
             steps=[*CSV_CREDS_OPEN, CSV_DROP(CSV_CREDS, 'staff-credentials.csv'),
                    CLICK_TEXT('Next', 'button')],
             crop_el='.MuiDialog-paper',
             wait=4000),
        # Step 7: Step 3 of 3 - Import, the outcome.
        dict(file='07-import-outcome.webp',
             route='/user-admin/users',
             steps=[*CSV_CREDS_OPEN, CSV_DROP(CSV_CREDS, 'staff-credentials.csv'),
                    CLICK_TEXT('Next', 'button'), CLICK_TEXT('Create', 'button'), CSV_WAIT],
             crop_el='.MuiDialog-paper',
             wait=4000),
    ],
    'give-a-user-a-credential': [
        # Step 2: Sarah Chen's details page, the Credentials tab marked. The
        # no-op step makes this a 1732px shot like the others.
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
        # Option D: the Mobile App section, both unlock switches marked.
        dict(file='03-mobile-app-switches.webp',
             route='/user-admin/users/u1',
             steps=["(()=>true)()"],
             crop=(400, 540, 1732, 805),
             mark=(1237, 141, 1303, 250),
             wait=4000),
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
