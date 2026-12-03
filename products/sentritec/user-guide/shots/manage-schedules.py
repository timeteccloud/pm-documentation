"""Screenshots for manage-schedules.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    # --- manage-schedules. Every shot runs `steps`, so all are the 1732px
    # kind; dialogs are cropped to the dialog. ---
    'create-a-door-schedule': [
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
    'create-a-door-exception': [
        # Steps 4-5: New Door Exception, three custom dates, one row each.
        dict(file='04-new-door-exception.webp',
             route='/user-admin/schedules?tab=exceptions',
             steps=[CLICK_TEXT('New Exception', 'button'),
                    SCHED_FILL('Exception name', 'Office Renovation'),
                    SCHED_DAY(15), SCHED_DAY(17)],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'create-an-access-exception': [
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
    'import-a-holiday-calendar': [
        # Steps 3-6: New Holiday Calendar for Malaysia, Penang, 2027.
        dict(file='03-new-holiday-calendar.webp',
             route='/user-admin/schedules?tab=holidays',
             steps=[CLICK_TEXT('Import Calendar', 'button'),
                    SCHED_FILL('Calendar name', 'Penang Office')],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    # Row-icon shots: the list, the icon on the first row marked.
    'edit-a-door-schedule': [
        dict(file='02-edit-schedule-icon.webp', route='/user-admin/schedules',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1561, 242, 1593, 274)),
    ],
    'delete-a-door-schedule': [
        dict(file='02-delete-schedule-icon.webp', route='/user-admin/schedules',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1587, 242, 1619, 274)),
    ],
    'edit-a-door-exception': [
        dict(file='02-edit-exception-icon.webp', route='/user-admin/schedules?tab=exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1561, 242, 1593, 274)),
    ],
    'delete-a-door-exception': [
        dict(file='02-delete-exception-icon.webp', route='/user-admin/schedules?tab=exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1587, 242, 1619, 274)),
    ],
    'edit-an-access-exception': [
        dict(file='02-edit-access-exception-icon.webp', route='/user-admin/schedules?tab=access-exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1561, 242, 1593, 274)),
    ],
    'delete-an-access-exception': [
        dict(file='02-delete-access-exception-icon.webp', route='/user-admin/schedules?tab=access-exceptions',
             steps=['true'], crop=(88, 90, 1732, 560), mark=(1587, 242, 1619, 274)),
    ],
    'add-a-holiday': [
        # Steps 4-8: Add Holiday with a name entered.
        dict(file='05-add-holiday-dialog.webp', route='/user-admin/schedules?tab=holidays',
             steps=[CLICK_TEXT('Add Holiday', 'button'), SCHED_FILL('Name', 'Company Day')],
             crop_el='.MuiDialog-paper', wait=4000),
    ],
    'turn-a-holiday-off-or-on': [
        dict(file='03-status-switch.webp', route='/user-admin/schedules?tab=holidays',
             steps=['true'], crop=(88, 90, 1732, 640), mark=(1144, 304, 1210, 350)),
    ],
    'edit-a-holiday': [
        dict(file='03-edit-holiday-icon.webp', route='/user-admin/schedules?tab=holidays',
             steps=['true'], crop=(88, 90, 1732, 640), mark=(1561, 311, 1593, 343)),
    ],
    'delete-a-holiday': [
        dict(file='03-delete-holiday-icon.webp', route='/user-admin/schedules?tab=holidays',
             steps=['true'], crop=(88, 90, 1732, 640), mark=(1587, 311, 1619, 343)),
    ],
}
