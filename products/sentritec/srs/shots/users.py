"""The users SRS's screenshots. Captured by ../capture_srs_ui.py into ui/users/."""

# Ticks the 2nd and 3rd row checkboxes on the Users list (the 1st is
# ticked by the shot's `click`), so the bulk-actions bar shows.
SELECT_ROWS_2_3 = ("(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                   "b[1].click();b[2].click();return null;})()")

SHOTS = {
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
}
