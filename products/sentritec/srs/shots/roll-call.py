"""The roll-call SRS's screenshots. Captured by ../capture_srs_ui.py into ui/roll-call/."""

from capture import CLICK_TEXT, CLICK  # noqa: F401  the shared engine's helpers

SHOTS = {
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
