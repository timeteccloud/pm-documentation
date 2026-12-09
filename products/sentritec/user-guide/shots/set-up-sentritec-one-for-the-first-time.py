"""Screenshots for set-up-sentritec-one-for-the-first-time.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# A Getting started guide: one key, named after the guide; its shots go
# straight into ui/<guide>/.
SHOTS = {
    # --- set-up-sentritec-one-for-the-first-time (Getting started). Only
    # the starting control that is hard to find from the words: the Add
    # Entity icon on a device row; 1732px `steps` shot. ---
    'set-up-sentritec-one-for-the-first-time': [
        # Step 4, step 1: the Controllers tab, Add Entity icon marked.
        dict(file='04-add-entity-icon.webp',
             route='/user-admin/access?tab=controllers',
             steps=['true'],
             crop=(88, 136, 1732, 700),
             mark=(911, 149, 949, 187)),
    ],
}
