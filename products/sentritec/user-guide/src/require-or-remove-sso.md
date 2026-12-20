---
title: Require or Remove
portal: User Admin Portal
section: Security
parent: authentication
order: 5
summary: Make everyone on your email domains sign in with SSO once it works, and remove a domain or the whole SSO configuration when you no longer need it.
permission: "**Single Sign-On**, under **Settings**"
---

## Require SSO

Turn on **Require SSO** when everyone whose email is on your domains must sign in through your identity provider. People on those domains can then sign in only with SSO, in Sentritec One and in the Sentritec Pass app.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.
> - SSO must be turned on and set up, with at least one email domain. See [Single Sign-On (SSO)](authentication.html) for the page for your identity provider.
> - A login test must have passed since the last change to the setup. Until then, **Require SSO** is greyed out, and the text under it says what is missing.

> **Warning:** Everyone on your domains, you included, can then sign in only through your identity provider. If SSO stops working, for example when the client secret or the signing certificate expires, they cannot sign in at all. Keep one Full Access Admin whose email is not on these domains, so someone can still sign in and turn **Require SSO** off.

> **Important:** With **SAML 2.0**, people on your domains can no longer sign in to the Sentritec Pass app. The app does not support SAML, and **Require SSO** turns off their password and email link. Use OIDC if they need the Sentritec Pass app.

> **Important:** Before you turn on **Require SSO**, add everyone on your domains through SCIM or Directory Sync. People added in Sentritec One cannot sign in at all while it is on. The sign-in page shows **Something went wrong. Please try again.** <!-- guide-style: ok -->

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on **Require SSO**.
3. Click **Done**.

> **Note:** Changing the setup turns **Require SSO** off: a new protocol, metadata file or OIDC field, or turning SSO off. Run the login test again, then turn **Require SSO** back on.

To stop requiring SSO, turn off **Require SSO** in step 2. People on your domains who have a password can sign in with it again.

### What changes for people on your domains

While **Require SSO** is on:

- Their password, email link and passkey no longer work.
- **Forgot password?** sends them no reset link.
- People already signed in stay signed in.
- New admins on those domains get no activation email: they sign in with SSO from the start.

Sentritec One keeps their password. If you remove their domain, they can sign in with it again. See [Remove an email domain](#remove-an-email-domain).

## Remove an email domain

Remove a domain your organisation no longer uses. **Require SSO** no longer applies to people on that domain: those with a password can sign in with it again. Removing the last domain turns **Require SSO** off.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Under **Email Domains**, click the **x** on the domain, for example **@example.com**.
3. In the **Remove email domain?** dialog, click **Remove**.

## Delete the SSO configuration

Delete the SSO configuration when your organisation stops using SSO, or changes identity provider and wants to start again. **Your Client ID** stays the same, so setting up again needs only new metadata or OIDC values.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.

> **Warning:** Deleting cannot be undone. It removes the metadata file, the OIDC values, the email domains and **Require SSO**. Nobody can sign in with SSO any more. People whom SSO or SCIM added have no password: they set one with **Forgot password?**. See [Reset your password](sign-in-to-sentritec-one.html#reset-your-password).

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. At the bottom of the card, click **Delete SSO**.
3. In the **Delete SSO configuration?** dialog, click **Delete**.
