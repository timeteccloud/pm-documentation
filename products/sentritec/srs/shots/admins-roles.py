"""The admins-roles SRS's screenshots. Captured by ../capture_srs_ui.py into ui/admins-roles/."""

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
}
