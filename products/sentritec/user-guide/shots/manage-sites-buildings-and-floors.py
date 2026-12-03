"""Screenshots for manage-sites-buildings-and-floors.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    # --- manage-sites-buildings-and-floors. KL HQ — Menara TechHub is
    # selected when Sites opens; Tower A's Level 8 — HR & People Ops has
    # an emergency exit. Map tiles load from the internet. Every shot runs
    # `steps`, so all are the 1732px kind. ---
    'add-a-site': [
        # Steps 3-6: New Site with a name and a map pin.
        dict(file='03-new-site-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add Site', 'button'),
                    SITES_FILL({'Site Name': 'Penang Office', 'Latitude': '5.2961',
                                'Longitude': '100.2690'})],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'edit-a-site': [
        # Step 3: the site's More actions menu, Edit site marked.
        dict(file='03-edit-site-menu.webp',
             route='/user-admin/sites',
             steps=[CLICK('button[aria-label="More actions"]')],
             crop=(1126, 147, 1723, 346), mark=(260, 60, 444, 104), wait=6000),
    ],
    'add-a-building': [
        # Steps 4-8: Add Building, starting with the site's address.
        dict(file='04-add-building-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add building', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'add-a-wi-fi-network-to-a-building': [
        # Step 3: Tower A's Details panel, Add beside the Wi-Fi allow-list.
        dict(file='03-wi-fi-allow-list.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A')],
             crop=(1320, 310, 1715, 780), mark=(304, 156, 372, 194), wait=6000),
    ],
    'manage-the-floors-of-a-building': [
        # Step 4: Manage floors for Tower A.
        dict(file='04-manage-floors-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK('button[aria-label="More actions"]'),
                    CLICK_TEXT('Manage floors')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'place-doors-on-a-floor-plan': [
        # Step 4: Manage doors for Level 8, with the emergency exit's pin.
        dict(file='04-manage-doors-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK_TEXT('Manage doors', 'button')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'add-an-area': [
        # Steps 3-9: the Configure Area panel for KL HQ.
        dict(file='03-configure-area-panel.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Add area', 'button')],
             crop_el='.MuiDrawer-paper', viewport=(1750, 1100), wait=6000),
    ],
    'find-a-site-building-or-floor': [
        # Step 2: the site list searched for Level 8, the search box marked.
        dict(file='02-search-site-list.webp',
             route='/user-admin/sites',
             steps=["(()=>{const i=document.querySelector('input[placeholder^=\"Search sites, buildings\"]');"
                    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Level 8');"
                    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()"],
             crop=(88, 80, 1732, 480), mark=(12, 79, 316, 114), wait=6000),
    ],
    'edit-a-building': [
        # Step 3: Edit Building for Tower A.
        dict(file='03-edit-building-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK('button[aria-label="More actions"]'),
                    CLICK_TEXT('Edit building')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1500), wait=9000),
    ],
    'edit-a-floor': [
        # Step 3: Edit floor for Level 8 — HR & People Ops.
        dict(file='03-edit-floor-dialog.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Tower A'), CLICK_TEXT('Level 8 — HR & People Ops'),
                    CLICK('button[aria-label="More actions"]'), CLICK_TEXT('Edit floor')],
             crop_el='.MuiDialog-paper', viewport=(1750, 1200), wait=6000),
    ],
    'see-who-is-inside-an-area': [
        # Step 3: the Lobby Area page on People Inside.
        dict(file='03-area-page.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=['true'],
             crop=(88, 80, 1732, 700), wait=4000),
    ],
    'edit-an-area': [
        # Step 3: Configure Area for Lobby Area, filled in.
        dict(file='03-configure-area-panel.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=[CLICK_TEXT('Edit', 'button')],
             crop_el='.MuiDrawer-paper', viewport=(1750, 1100), wait=4000),
    ],
    'delete-an-area': [
        # Step 3: the Lobby Area page header, Delete marked.
        dict(file='03-delete-button.webp',
             route='/user-admin/sites/s1/areas/area-lobby',
             steps=['true'],
             crop=(88, 80, 1732, 300), mark=(1540, 58, 1626, 98), wait=4000),
    ],
    'delete-a-site-building-or-floor': [
        # Step 3: Training Centre's More actions menu, Delete building marked.
        dict(file='03-delete-building-menu.webp',
             route='/user-admin/sites',
             steps=[CLICK_TEXT('Penang Branch — Bayan Lepas'), CLICK_TEXT('Training Centre'),
                    CLICK('button[aria-label="More actions"]')],
             crop=(440, 147, 1723, 346), mark=(1090, 134, 1264, 178), wait=6000),
    ],
}
