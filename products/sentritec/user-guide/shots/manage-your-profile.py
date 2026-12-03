"""Screenshots for manage-your-profile.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# A Getting started guide: one key, named after the guide; its shots go
# straight into ui/<guide>/.
SHOTS = {
    # manage-your-profile: the menu under the admin's name, and the page.
    'manage-your-profile': [
        # Step 1: the menu under the admin's name, My Profile marked.
        dict(file='01-my-profile-menu.webp', route='/user-admin/profile',
             steps=[CLICK_TEXT('Mei Ling Wong', 'p')],
             crop=(900, 0, 1732, 200), mark=(547, 72, 771, 141)),
        # Step 2 result: the My Profile page.
        dict(file='02-my-profile-page.webp', route='/user-admin/profile', steps=['true'],
             crop=(98, 95, 1732, 875)),
        # Change your password, step 6: the Change Password half of the
        # Security card, Update Password marked.
        dict(file='06-update-password.webp', route='/user-admin/profile', steps=['true'],
             crop=(448, 475, 1090, 895), mark=(21, 356, 177, 400)),
    ],
}
