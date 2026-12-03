"""Screenshots for set-up-sentritec-one-for-the-first-time.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# A Getting started guide: one key, named after the guide; its shots go
# straight into ui/<guide>/.
SHOTS = {
    # --- set-up-sentritec-one-for-the-first-time (Getting started). Only
    # the starting control that is hard to find from the words: the Add
    # Entity icon on a device row; 1732px `steps` shot. ---
    'set-up-sentritec-one-for-the-first-time': [
        # Steps 1, 2, 3 and 5: each page with the button that starts the
        # step marked.
        dict(file='01-add-site-button.webp',
             route='/user-admin/sites',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1522, 8, 1636, 52), wait=9000),
        dict(file='02-add-device-button.webp',
             route='/user-admin/devices',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1505, 8, 1636, 52)),
        dict(file='03-add-user-button.webp',
             route='/user-admin/users',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1518, 60, 1636, 104)),
        dict(file='05-new-schedule-button.webp',
             route='/user-admin/schedules',
             steps=['true'],
             crop=(88, 84, 1732, 600),
             mark=(1487, 60, 1636, 104)),
        dict(file='04-add-entity-icon.webp',
             route='/user-admin/access?tab=controllers',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(911, 149, 949, 187)),
    ],
}
