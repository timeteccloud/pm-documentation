"""Screenshots for manage-devices.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    # --- manage-devices. Every shot runs `steps`, so all are the 1732px
    # kind; marks were measured in that kind of shot. ---
    'add-a-device': [
        # Step 4: Add Device, Manual Entry, serial and name filled in.
        dict(file='04-add-device-dialog.webp',
             route='/user-admin/devices',
             steps=[CLICK_TEXT('Add Device', 'button'), DEVICE_FILL],
             crop_el='.MuiDialog-paper',
             wait=3000),
    ],
    'import-devices-from-a-csv-file': [
        # Step 5: the Import CSV tab, the file box marked.
        dict(file='05-import-csv-tab.webp',
             route='/user-admin/devices',
             steps=[CLICK_TEXT('Add Device', 'button'), CLICK_TEXT('Import CSV', 'div')],
             crop_el='.MuiDialog-paper',
             mark=(22, 223, 578, 386),
             wait=3000),
    ],
    'find-a-device': [
        # Step 3: the cards and the list, the filter boxes marked.
        dict(file='03-devices-page.webp',
             route='/user-admin/devices',
             steps=['true'],
             crop=(88, 90, 1732, 720),
             mark=(6, 206, 1630, 254),
             wait=3000),
    ],
    'view-a-devices-details': [
        # Step 2: the details dialog for Reception Reader.
        dict(file='02-device-details.webp',
             route='/user-admin/devices',
             steps=[CLICK_TEXT('Reception Reader', 'p')],
             crop_el='.MuiDialog-paper',
             wait=3000),
    ],
    'view-a-devices-configuration': [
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
    'rename-a-device': [
        # Step 3: Edit device for Reception Reader.
        dict(file='03-edit-device-dialog.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader'), CLICK_TEXT('Edit', 'li span')],
             crop_el='.MuiDialog-paper', wait=3000),
    ],
    'sync-a-device': [
        # Step 3: Sync Device for Reception Reader, Users and Schedules checked.
        dict(file='03-sync-device-dialog.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader'), CLICK_TEXT('Sync Device', 'li span')],
             crop_el='.MuiDialog-paper', wait=3000),
    ],
    'reboot-a-device': [
        # Step 2: Reception Reader's row menu, Reboot marked.
        dict(file='02-row-menu-reboot.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader')],
             crop=(88, 420, 1732, 780),
             mark=(1395, 164, 1615, 206),
             wait=3000),
    ],
    'decommission-a-device': [
        # Step 2: Reception Reader's row menu, Decommission marked.
        dict(file='02-row-menu-decommission.webp',
             route='/user-admin/devices',
             steps=[DEVICE_ROW_MENU('Reception Reader')],
             crop=(88, 420, 1732, 780),
             mark=(1395, 287, 1615, 329),
             wait=3000),
    ],
}
