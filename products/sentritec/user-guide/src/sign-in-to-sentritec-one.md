---
title: Sign In to Sentritec One
portal: User Admin Portal
section: Getting started
order: 1
summary: Activate your admin account, sign in to Sentritec One with an email link, your password or your organisation's SSO, reset a forgotten password and sign out.
checked: live
---

There are three ways to sign in to Sentritec One:

- [Email link](#sign-in-with-an-email-link)
- [Password](#sign-in-with-password)
- [SSO](#sign-in-with-sso)

After you enter your email, the **How would you like to sign in?** page shows only the ways your account can use.

> **Note:** If you came from a link, such as a report download in a scheduled report email, the link's page opens, not the **Dashboard**.

> **Important:** Prerequisites:
> - You must have a Sentritec One admin account. If you do not have one, ask your Full Access Admin to add you, then [activate it](#activate-your-admin-account).
> - To sign in with a link or reset your password, you must be able to open your work email inbox.

## Activate your admin account

When your Full Access Admin adds you as an admin, Sentritec One emails you an invitation. Activate your account from it before you sign in for the first time. The link in the email stops working after 48 hours, and it works only once.

1. In your inbox, open the email **You're invited to join Sentritec One**.
2. In the email, click **Activate Now**.
   *The **Activate your account** page opens. It shows the organisation you are joining and your email.*

   ![The Activate your account page, before a password is entered](ui/sign-in-to-sentritec-one/02-activate-your-account.webp)
3. Do one of the following:
   - To sign in with a password later, enter it in **New password** and **Confirm password**, then click **Set password & continue**. Each rule under **Password must contain** turns green when the password meets it. A password that breaks a rule is refused.
   - To sign in with an email link or SSO instead, click **Skip for now**. You can set a password later from your profile.

   *The **Dashboard** opens.*

#### Troubleshooting

**The page says Link no longer valid**
- **Cause:** The link is more than 48 hours old, it was already used, or a newer invitation replaced it.
- **Solution:** Ask your Full Access Admin to send the invitation again, then use the link in the newest email.

## Sign in with an email link

Use this way when you do not want to type a password. Sentritec One emails you a link that signs you in. The link stops working after 15 minutes, and it works only once.

1. Open Sentritec One in your web browser.
   *The **Get started** page opens.*
2. In **Email Address**, enter your work email.
3. Click **Continue**.
   *The **How would you like to sign in?** page opens. If a link is your account's only way to sign in, the email goes out straight away. The **Check your inbox** page opens instead.*
4. Click **Email me a sign-in link**.
   *The **Check your inbox** page opens.*
5. In your inbox, open the email **Sentritec One — Your sign-in link**.
6. In the email, click **Sign In**.
   *Sentritec One opens in your browser, signs you in and shows the **Dashboard**.*

#### Troubleshooting

**Continue stays greyed out**
- **Cause:** What you entered in **Email Address** is not a full email address.
- **Solution:** Enter your whole email, with the @ and the part after it.

**The email has not arrived**
- **Cause:** The email is still on its way, or it went to your spam folder.
- **Solution:**
  1. Check your spam folder.
  2. On the **Check your inbox** page, wait until the button stops counting down (**Resend in 30s**), then click **Resend link**.

**The link in the email does not sign me in**
- **Cause:** The link is more than 15 minutes old, or it was already used. The **Check your inbox** page says why in a red box.
- **Solution:** Click **Resend link** on that page, then use the link in the new email.

**I entered the wrong email**
- **Cause:** The link goes to the email you entered on the **Get started** page.
- **Solution:** On the **Check your inbox** page, click **Sign in another way**. The **Get started** page opens, with your email still in **Email Address** to correct.

**A page asks me to download Sentritec Pass**
- **Cause:** You are a user but not an admin, so you sign in to the Sentritec Pass app, not Sentritec One.
- **Solution:** Use the Sentritec Pass app. If you need Sentritec One, ask your Full Access Admin to add you as an admin.

## Sign in with password

Use this way when you have set a Sentritec One password. **Use my password** appears only on accounts that have one.

1. Open Sentritec One in your web browser.
   *The **Get started** page opens.*
2. In **Email Address**, enter your work email.
3. Click **Continue**.
   *The **How would you like to sign in?** page opens.*
4. Click **Use my password**.
   *The **Welcome back** page opens.*
5. In **Password**, enter your password. To see what you typed, click the eye icon at the right end of the field.
6. (Optional) Check **Keep me signed in on this device**. Unchecked, Sentritec One signs you out after 14 days. Checked, you stay signed in for up to one year while you keep using it.
7. Click **Sign in**.
   *The **Dashboard** opens.*

#### Troubleshooting

**Use my password is not on the page**
- **Cause:** You have not set a password yet. You signed in before with a link or with SSO.
- **Solution:** Sign in with an email link, then set a password. See [Set a password](manage-your-profile.html#set-a-password).

**The page shows Invalid email or password.**
- **Cause:** The password is wrong, or the account cannot sign in this way.
- **Solution:** Check the password and try again, or click **Sign in another way** and sign in with an email link.

**The page shows You can try again in, with a countdown**
- **Cause:** Five wrong passwords within 15 minutes lock password sign-in for 15 minutes. Each new lock within 30 days of the last one lasts twice as long. **Password** stays greyed out until the countdown ends.
- **Solution:** Wait for the countdown to end. To end the lock now, click **Sign in another way** and sign in with an email link, or [reset your password](#reset-your-password).

**I have forgotten my password**
- **Cause:** You need a new password to sign in this way.
- **Solution:** Reset your password. See [Reset your password](#reset-your-password). You can also [sign in with an email link](#sign-in-with-an-email-link) instead.

## Sign in with SSO

Use this way when your organisation has set up SSO and added you through SCIM or Directory Sync. People added in Sentritec One get no **Continue with** button. The button names your organisation's sign-in service, for example **Continue with Microsoft**, **Continue with Google** or **Continue with Okta**.

1. Open Sentritec One in your web browser.
   *The **Get started** page opens.*
2. In **Email Address**, enter your work email.
3. Click **Continue**.
   *The **How would you like to sign in?** page opens. If your organisation requires SSO, the **Taking you to your organization's sign-in** page appears instead and opens your organisation's sign-in page.*
4. Click the **Continue with** button.
   *Your organisation's sign-in page opens.*
5. Sign in on your organisation's sign-in page.
   *The **Dashboard** opens.*

> **Note:** If more than one of your organisations uses SSO, there is one **Continue with** button for each, with the organisation's name after it. Click the one for the organisation you want to open.

#### Troubleshooting

**The Sign-in failed page opens**
- **Cause:** The message under **Sign-in failed** says why:
  - **You signed in as a different person than the email address you entered.**: your organisation's sign-in page used another account.
  - **Your email address was not found in this organization.**: your organisation has not added you.
  - **Single sign-on is not set up for this email address.**: SSO is not set up for your email.
  - **Your account has been deactivated.**: your account is turned off.
  - **Your organization’s account is not active.**: your organisation's account is turned off.
  - **This account is not authorized to access the web portal.**: you are a user but not an admin.
- **Solution:** Do what fits the message:
  - For a different person: sign out of that account on your organisation's sign-in page. Then click **Back to login** and sign in again.
  - For a user who is not an admin: sign in to the Sentritec Pass app instead.
  - For any other message: ask your Full Access Admin or your IT team.

## Select an organisation

Some people are admins in more than one organisation, with the same email. After you sign in, Sentritec One asks which one to open. The page does not appear if you belong to one organisation only.

1. Sign in with an [email link](#sign-in-with-an-email-link) or your [password](#sign-in-with-password).
   *The **Choose an account** page opens. Each card shows an organisation, your name in it and your role.* <!-- guide-style: ok -->
2. Click the card of the organisation you want to open.
   *The **Dashboard** of that organisation opens.*

To change organisation once signed in, click the **Switch profile** icon at the top right, then the organisation in the **Switch Profile** dialog. The icon appears only if you hold more than one organisation or role.

## Reset your password

Reset your password when you cannot remember it. Sentritec One emails you a link to set a new one. The link stops working after 15 minutes, and it works only once.

> **Important:** A reset signs you out of Sentritec One and Sentritec Pass on every device. It also removes your Sentritec Pass passkey.

1. Open Sentritec One in your web browser.
   *The **Get started** page opens.*
2. In **Email Address**, enter your work email.
3. Click **Continue**, then click **Use my password**.
   *The **Welcome back** page opens.*
4. Click **Forgot password?**.
   *The **Reset your password** page opens.*
5. In **Email address**, enter your work email.
6. Click **Send reset link**.
   *Any reset link you asked for earlier stops working.*
7. In your inbox, open the email **Sentritec Suite — Password Reset Request**, then click **Reset Password**.
   *The **Set new password** page opens.*
8. In **New password**, enter your new password. Under **Password must contain**, each rule turns green when the password meets it:
   - 8 to 128 characters
   - An uppercase letter
   - A lowercase letter
   - A number
   - A special character
9. In **Confirm password**, enter the new password again.
10. Click **Reset password**.
11. Click **Go to Sentritec One**.
    *Sentritec One signs you in and shows the **Dashboard**.*

**Next:** if you used a passkey in Sentritec Pass, set it up again. See [Set up a passkey](sentritec-pass-profile-and-settings.html#set-up-a-passkey).

#### Troubleshooting

**The page shows that the reset link is not valid**
- **Cause:** The page shows one of these:
  - **This reset link is no longer valid. Please request a new one.**: the link is more than 15 minutes old, it was already used, or a newer link replaced it. <!-- guide-style: ok -->
  - **Invalid reset link. Please request a new one from the login page.**: the page opened without the full link, for example when only part of it was copied. <!-- guide-style: ok -->
- **Solution:** Click **Back to login**, then follow these steps again to get a new link.

**The reset email has not arrived**
- **Cause:** The email is still on its way, or it went to your spam folder.
- **Solution:**
  1. Check your spam folder.
  2. If the email is not there, click **try again** on the **Reset your password** page and send a new link.

**The page shows Passwords do not match**
- **Cause:** **Confirm password** is not the same as **New password**.
- **Solution:** Enter the same password in both fields, then click **Reset password** again.

**The page shows Password does not meet all the requirements listed below.**
- **Cause:** The new password breaks at least one rule under **Password must contain**.
- **Solution:** Change the password until every rule is green, then click **Reset password** again.

## Sign out

Sign out when you finish, especially on a shared computer.

1. At the top right of any page, click your name, then click **Logout**.
   *You are signed out, and the **Get started** page opens.*
