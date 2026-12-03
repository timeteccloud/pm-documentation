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
        # Email link, step 3 result: How would you like to sign in?,
        # Send me a link marked.
        dict(file='03-how-would-you-like-to-sign-in.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button')],
             crop=(1080, 200, 1520, 700), mark=(35, 209, 403, 261)),
        # Email link, step 4 result: Check your inbox.
        dict(file='04-check-your-inbox.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Send me a link', 'button')],
             crop=(1080, 240, 1520, 680)),
        # Password, step 4 result: Enter your password.
        dict(file='04-enter-your-password.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Password', 'button')],
             crop=(1080, 200, 1520, 700)),
        # Google or Microsoft, step 2: Get started, both buttons marked.
        dict(file='02-google-and-microsoft.webp', route='/login', steps=['true'],
             crop=(1080, 200, 1520, 700), mark=(35, 365, 403, 417)),
        # Reset, step 5: Enter your password, Forgot Password? marked.
        dict(file='05-forgot-password-link.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Password', 'button')],
             crop=(1080, 200, 1520, 700), mark=(155, 334, 283, 363)),
        # Reset, step 6: Reset your password, Send reset link marked.
        dict(file='06-reset-your-password.webp', route='/login',
             steps=[SIGNIN_EMAIL, CLICK_TEXT('Continue', 'button'),
                    CLICK_TEXT('Password', 'button'), CLICK_TEXT('Forgot Password?')],
             crop=(1080, 200, 1520, 700), mark=(35, 314, 403, 366)),
        # Sign out, step 2: the menu under the admin's name, Logout marked.
        dict(file='02-logout-menu.webp', route='/user-admin/dashboard',
             steps=[CLICK_TEXT('Mei Ling Wong', 'p')],
             crop=(900, 0, 1732, 200), mark=(546, 144, 772, 187)),
    ],
}
