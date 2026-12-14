"""Screenshots for manage-users-and-user-groups.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
# The guides describe the live web portal (sentritec-web). This shot is still
# captured from the prototype, whose Assign to group dialog matches the live one.
# The other shots were dropped because the prototype screens differ from the
# live portal; capture them again from the live test environment once it is set up.
SHOTS = {
    'add-users-to-a-group': [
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
}
