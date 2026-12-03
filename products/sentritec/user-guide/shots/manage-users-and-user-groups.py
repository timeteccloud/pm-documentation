"""Screenshots for manage-users-and-user-groups.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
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
                    SELECT_ROWS_2_3],
             crop=(88, 200, 1732, 560),
             mark=(1401, 16, 1441, 56),
             wait=4000),
        # Option A step 3: the Assign to group dialog, IT and Executive checked.
        dict(file='03-assign-to-group-dialog.webp',
             route='/user-admin/users',
             steps=[CLICK('tbody tr:first-child input[type=checkbox]'),
                    SELECT_ROWS_2_3,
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
}
