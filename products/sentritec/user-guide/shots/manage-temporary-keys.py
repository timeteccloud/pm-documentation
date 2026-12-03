"""Screenshots for manage-temporary-keys.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    # --- manage-temporary-keys. Every shot runs `steps`, so all are the
    # 1732px kind. The visitor is Andrew Lim, the first demo key. ---
    'issue-a-temporary-key': [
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
    'share-a-temporary-key': [
        # Step 2: the list, View temporary key on Andrew Lim's row marked.
        dict(file='02-view-temporary-key-icon.webp',
             route='/user-admin/temporary-keys',
             steps=['true'],
             crop=(88, 90, 1732, 520),
             mark=(1559, 182, 1593, 216),
             wait=3000),
    ],
    'find-a-temporary-key': [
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
    'revoke-temporary-keys': [
        # Option A step 1: the list, Revoke on Andrew Lim's row marked.
        dict(file='02-revoke-icon.webp',
             route='/user-admin/temporary-keys',
             steps=['true'],
             crop=(88, 90, 1732, 520),
             mark=(1586, 181, 1619, 214),
             wait=3000),
    ],
    'change-the-temporary-keys-settings': [
        # Step 2: the Temporary Keys settings panel as it opens.
        dict(file='02-settings-panel.webp',
             route='/user-admin/temporary-keys',
             steps=[CLICK('button[aria-label="Temporary Keys settings"]')],
             crop_el='.MuiDrawer-paper', wait=3000),
    ],
}
