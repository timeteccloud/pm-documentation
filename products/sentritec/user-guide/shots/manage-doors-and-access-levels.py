"""Screenshots for manage-doors-and-access-levels.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    # --- manage-doors-and-access-levels. Every shot runs `steps`, so all
    # are the 1732px kind. Doors use Finance & Legal Entry (door5) and its
    # controller (ctrl-finance). ---
    'add-a-door': [
        # Step 2: the Controllers tab, Add Entity on the first row marked.
        dict(file='02-add-entity-icon.webp',
             route='/user-admin/access?tab=controllers',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(911, 149, 949, 187)),
    ],
    'edit-a-door': [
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
    'find-a-door': [
        # Step 3: Finance typed in Search doors…; the Filter icon marked.
        dict(file='03-filter-icon.webp',
             route='/user-admin/access',
             steps=["(()=>{const i=document.querySelector('input[placeholder^=\"Search doors\"]');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Finance');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 136, 1732, 560),
             mark=(901, 86, 945, 130), wait=4000),
    ],
    'delete-a-door': [
        # Step 2: the Door Details card, Delete door marked.
        dict(file='02-delete-door-icon.webp',
             route='/user-admin/doors/door5',
             steps=['true'],
             crop=(88, 90, 1732, 560),
             mark=(1585, 85, 1619, 119)),
    ],
    'override-a-doors-schedule': [
        # Steps 3-4: the Override Door Schedule dialog.
        dict(file='02-override-door-schedule.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK_TEXT('Override', 'button')],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'change-an-access-levels-doors-or-user-groups': [
        # Option A step 3: Edit door, the Assign Access Level card.
        dict(file='03-assign-access-level.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK('button[aria-label="Edit door"]')],
             crop_el='.MuiDialog-paper', mark=(795, 57, 1179, 583),
             viewport=(1750, 1200), wait=4000),
    ],
    'add-an-aux-input-or-output': [
        # Option A step 2: Add AUX Input at Settings, a name entered.
        dict(file='03-add-aux-input-dialog.webp',
             route='/user-admin/access?tab=controllers',
             steps=["(()=>{document.querySelector('[aria-label=\"Add Entity\"] button').click();return true})()",
                    CLICK_TEXT('AUX input', '.MuiDialog-paper p,.MuiDialog-paper span,.MuiDialog-paper div'),
                    DOORS_FILL('Name', 'Lobby panic button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=4000),
    ],
    'activate-and-release-a-lockdown': [
        # Step 2: the panel beside the list, Activate marked.
        dict(file='02-activate-button.webp',
             route='/user-admin/access?tab=lockdowns',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(1502, 89, 1615, 133)),
    ],
    'set-a-doors-schedule-and-exceptions': [
        # Step 3: the Schedule tab, Edit schedule marked.
        dict(file='03-edit-schedule-icon.webp',
             route='/user-admin/doors/door5',
             steps=[CLICK_TEXT('Schedule', 'button[role=tab]')],
             crop=(88, 90, 1732, 640),
             mark=(263, 83, 295, 115)),
    ],
    'set-a-doors-access-methods': [
        # Step 2: the door page header, Access methods marked.
        dict(file='02-access-methods-icon.webp',
             route='/user-admin/doors/door5',
             steps=['true'],
             crop=(88, 90, 1732, 400),
             mark=(1596, 12, 1632, 48)),
    ],
    'unlock-one-door': [
        # Step 3: the panel beside the door list, Remote unlock marked.
        dict(file='03-remote-unlock-icon.webp',
             route='/user-admin/access',
             steps=['true'],
             crop=(88, 136, 1732, 800),
             mark=(1567, 93, 1611, 137)),
    ],
    'unlock-every-door': [
        # Step 2: the Doors tab toolbar, Unlock all doors marked.
        dict(file='02-unlock-all-doors-icon.webp',
             route='/user-admin/access',
             steps=['true'],
             crop=(88, 136, 1732, 500),
             mark=(857, 86, 901, 130)),
    ],
    'create-an-access-level': [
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
    'change-a-controllers-settings': [
        # Step 3: the controller page header, Controller settings marked.
        dict(file='03-controller-settings-icon.webp',
             route='/user-admin/access/controllers/ctrl-finance',
             steps=['true'],
             crop=(88, 84, 1732, 500),
             mark=(1596, 12, 1632, 48)),
    ],
    'create-a-lockdown-scenario': [
        # Step 4: Create Lockdown Scenario with a name and a message.
        dict(file='04-create-lockdown-scenario.webp',
             route='/user-admin/access?tab=lockdowns',
             steps=[CLICK_TEXT('New Lockdown', 'button'),
                    DOORS_FILL('Lockdown Name', 'Finance Floor Lockdown'),
                    DOORS_FILL('Emergency Message', 'Stay in your room and lock the door. Wait for the all-clear.')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=4000),
    ],
    'edit-duplicate-or-delete-a-lockdown-scenario': [
        # Step 2: the panel beside the list, More actions marked.
        dict(file='02-more-actions-icon.webp',
             route='/user-admin/access?tab=lockdowns',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(1466, 92, 1504, 130)),
    ],
}
