"""Screenshots for sign-in-to-sentritec-one.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# A Getting started guide: one key, named after the guide; its shots go
# straight into ui/<guide>/.
SHOTS = {
    # sign-in-to-sentritec-one: the sign-in pages fill the right half of
    # the window, so the shot is cropped to that half.
    'sign-in-to-sentritec-one': [
        # Step 2: Get started, Email Address marked.
        dict(file='02-get-started.webp', route='/login', steps=[SIGNIN_EMAIL],
             crop=(1080, 200, 1520, 700), mark=(35, 153, 403, 205)),
    ],
}
