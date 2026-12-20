---
title: Set Up SSO with Google Workspace
portal: User Admin Portal
section: Account and settings
parent: authentication
order: 3
summary: Connect Sentritec One to Google Workspace with OIDC, so people sign in to Sentritec One and the Sentritec Pass app with their Google work account.
permission: "**Single Sign-On**, under **Settings**"
---

Set up SSO with Google Workspace so people sign in to Sentritec One and the Sentritec Pass app with their Google work account. People with a password can still use it until you [require SSO](require-or-remove-sso.html#require-sso).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.
> - Someone in your IT team must be able to create OAuth clients in a Google Cloud project that your organisation owns.

## In Google Workspace

Your IT team does these steps. Send them this section, or follow it yourself if you manage Google Workspace. The Sentritec Pass app uses Sentritec's own Google sign-in, so there is nothing to set up for it.

1. In **Google Cloud Console**, select or create a project that your organisation owns.
2. Set up the OAuth consent screen as **Internal**, with the scopes `openid`, `email` and `profile`.
3. Go to **APIs & Services › Credentials › Create Credentials › OAuth client ID**, then select **Web application**.
4. Add `https://api.sentritec.io/api/v2/auth/sso/oidc/callback` as an authorised redirect URI.
   Do not add `com.timetec.sentritec://auth/callback`. It is not used with Google.
5. Copy the client's **Client ID**, which ends in `.apps.googleusercontent.com`, and its **Client Secret**.
6. Send the Sentritec One admin the **Client ID** and **Client Secret**.

## In Sentritec One

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on the switch at the top right of the card, beside **Cancel**.
   *The rest of the card is no longer greyed out.*
3. Under **Wire protocol**, click **OIDC**. It is the only protocol that also signs people in to the Sentritec Pass app. A new protocol is saved at once, even if you click **Cancel**, and needs a new login test.
4. In the list beside **OIDC Credentials**, select **Google Workspace**.
5. Enter the values from your IT team in **Client ID** and **Client Secret**.
   They are saved when you run the login test. If you click **Cancel** or leave the page first, they are lost.
6. Under **Email Domains**, click **Add Domain**, further down the card. The login test needs at least one domain.
7. In the **Add Email Domains** dialog:
   1. Enter your Google Workspace email domain, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
8. Click **Run login test**.
   *A new window opens at the Google sign-in page.*
9. In the new window, sign in with your own work account.
   ***Last login test passed** appears, with the time.*
10. Click **Done**.

**Next:** to make everyone on your domains sign in with SSO, see [Require SSO](require-or-remove-sso.html#require-sso).

### Troubleshooting

**Edit does not appear on the card**

- **Cause:** Your admin role does not include **Edit** on **Single Sign-On**, under **Settings**.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **Single Sign-On**.

**The card reads Add at least one email domain below first.**

- **Cause:** No email domain is added yet. Until one is, **Run login test** is greyed out.
- **Solution:** Add your domains, as in steps 6 and 7.

**A red message appears when I click Run login test, such as Client ID is required**

- **Cause:** **Client ID** is empty.
- **Solution:** Enter the **Client ID**, then click **Run login test** again.

**The message SSO test login failed appears** <!-- guide-style: ok -->

- **Cause:** Google refused the sign-in, or a value in Sentritec One does not match it. The new window says why.
- **Solution:** Correct the value in Google Cloud Console or on the card, then click **Run login test** again.

**No new window opens when I click Run login test**

- **Cause:** Your web browser blocked the new window.
- **Solution:** Allow new windows for Sentritec One in your browser, then click **Run login test** again.
