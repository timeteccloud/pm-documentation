"""Screenshots for manage-sites-buildings-and-floors.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    # --- manage-sites-buildings-and-floors. KL HQ — Menara TechHub is
    # selected when Sites opens; Tower A's Level 8 — HR & People Ops has
    # an emergency exit. Map tiles load from the internet. Every shot runs
    # `steps`, so all are the 1732px kind. ---
    'add-a-site': [
        # Step 2: New Site with a name and a map pin.
        dict(file='03-new-site-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add Site', 'button'),
                    SITES_FILL({'Site Name': 'Penang Office', 'Latitude': '5.2961',
                                'Longitude': '100.2690'})],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'edit-a-site': [
        # Step 2: the site's More actions menu, Edit site marked.
        dict(file='03-edit-site-menu.webp',
             route='/user-admin/sites',
             steps=[CLICK('button[aria-label="More actions"]')],
             crop=(1126, 147, 1723, 346), mark=(260, 60, 444, 104), wait=6000),
    ],
    'add-a-building': [
        # Step 3: Add Building, starting with the site's address.
        dict(file='04-add-building-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add building', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'manage-the-floors-of-a-building': [
        # Step 3: Manage floors for Tower A.
        dict(file='04-manage-floors-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK('button[aria-label="More actions"]'),
                    CLICK_TEXT('Manage floors')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'place-doors-on-a-floor-plan': [
        # Step 5: Manage doors for Level 8, with the emergency exit's pin.
        dict(file='04-manage-doors-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK_TEXT('Manage doors', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'add-an-area': [
        # Step 3: the Configure Area panel for KL HQ.
        dict(file='03-configure-area-panel.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add area', 'button')],
             crop_el='.MuiDrawer-paper', viewport=(1750, 1100), wait=6000),
    ],
    'edit-a-floor': [
        # Step 2: Edit floor for Level 8 — HR & People Ops.
        dict(file='03-edit-floor-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Edit floor')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'see-who-is-inside-an-area': [
        # Step 2: the Lobby Area page on People Inside.
        dict(file='03-area-page.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=['true'],
             crop=(88, 80, 1732, 700), wait=4000),
    ],
    'delete-a-site-building-or-floor': [
        # Step 2: Training Centre's More actions menu, Delete building marked.
        dict(file='03-delete-building-menu.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Penang Branch — Bayan Lepas'), CLICK_TEXT('Training Centre'),
                    CLICK('button[aria-label="More actions"]')],
             crop=(440, 147, 1723, 346), mark=(1090, 134, 1264, 178), wait=6000),
    ],
}
