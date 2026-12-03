"""Screenshots for find-your-way-around.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# A Getting started guide: one key, named after the guide; its shots go
# straight into ui/<guide>/.
SHOTS = {
    # --- find-your-way-around (Getting started). Every shot runs `steps`
    # (a no-op 'true' when there is nothing to click), so all are the
    # 1732px kind; marks were measured in that kind of shot. ---
    'find-your-way-around': [
        # The side menu as it opens: icons only, Expand menu (the logo) marked.
        dict(file='01-side-menu-collapsed.webp',
             route='/user-admin/dashboard',
             steps=['true'],
             crop=(0, 0, 100, 900),
             mark=(22, 21, 66, 61)),
        # The side menu expanded, the collapse arrows marked.
        dict(file='01-side-menu-expanded.webp',
             route='/user-admin/dashboard',
             steps=["(()=>{document.querySelector('img[alt=SentriTec]').click();return true})()"],
             crop=(0, 0, 264, 900),
             mark=(206, 29, 238, 61)),
        # Step 1: pointing at Settings opens the list of its pages; the
        # Settings icon marked. MUI tooltips open on mouseover.
        dict(file='01-settings-flyout.webp',
             route='/user-admin/dashboard',
             steps=["(()=>{document.querySelector('a[href=\"/user-admin/settings\"]').parentElement"
                    ".dispatchEvent(new MouseEvent('mouseover',{bubbles:true}));return true})()"],
             crop=(0, 600, 320, 900),
             mark=(22, 237, 66, 281)),
        # The top bar on the Users page, left to right.
        dict(file='02-top-bar.webp',
             route='/user-admin/users',
             steps=['true'],
             crop=(88, 6, 1732, 78)),
        # The menu under the admin's name: My Profile, email, Logout.
        dict(file='02-profile-menu.webp',
             route='/user-admin/dashboard',
             steps=[CLICK_TEXT('Mei Ling Wong', 'p')],
             crop=(900, 0, 1732, 200)),
        # The Dashboard, whole page.
        dict(file='03-dashboard.webp',
             route='/user-admin/dashboard',
             steps=['true'],
             crop=(88, 76, 1732, 1545),
             viewport=(1750, 1560),
             wait=5000),
    ],
}
