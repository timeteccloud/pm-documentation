---
title: Other Providers (SAML)
portal: User Admin Portal
section: Security
parent: authentication
order: 4
summary: Connect Sentritec One to any SAML 2.0 identity provider, so people sign in to Sentritec One with their work account.
permission: "**Single Sign-On**, under **Settings**"
hatnote: Want SSO in the Sentritec Pass app too? Use OIDC with [SSO with Microsoft Entra ID](set-up-sso-with-microsoft-entra-id.html), [SSO with Okta](set-up-sso-with-okta.html) or [SSO with Google Workspace](set-up-sso-with-google-workspace.html).
---

Set up SSO with SAML 2.0 when your identity provider is not Microsoft Entra ID, Okta or Google Workspace, or the IT team prefers SAML. People with a password can still use it until you [require SSO](require-or-remove-sso.html#require-sso).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.
> - Someone in your IT team must be able to add an app to your identity provider.

## In Sentritec One

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on the switch at the top right of the card, beside **Cancel**.
   *The rest of the card is no longer greyed out.*
3. Under **Email Domains**, click **Add Domain**. The metadata upload and the login test need at least one domain.
4. In the **Add Email Domains** dialog:
   1. Enter a domain your people's emails use, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
5. Under **Wire protocol**, click **SAML 2.0**. A new protocol is saved at once, even if you click **Cancel**, and needs a new login test.
6. Under **SAML 2.0 Setup**, click **Copy** beside **Your Client ID**, and send it to your IT team. Do the same for **SAML Reply URL (ACS)**.
7. Click **Done**.

## In your identity provider

These steps are done by whoever manages your identity provider. If that is not you, send them this section, with the two values from Sentritec One. The names below are the ones Microsoft Entra ID uses; other identity providers use similar names.

1. Create an app for Sentritec One. In Microsoft Entra ID, go to **Enterprise applications › New application › Create your own application**.
   Then select **Integrate any other application you don't find in the gallery**.
2. Assign the people who will sign in with SSO to the app. Only assigned people can sign in.
3. In the app's SAML settings, enter **Your Client ID** as the identifier (Entity ID), and **SAML Reply URL (ACS)** as the reply URL. In Microsoft Entra ID, they are under **Single sign-on › SAML › Basic SAML Configuration**.
4. Set the Name ID to the person's email address. In Microsoft Entra ID, set **Unique User Identifier (Name ID)** to `user.mail`, under **Attributes & Claims**.
5. Download the federation metadata XML file. In Microsoft Entra ID, it is **Federation Metadata XML**, under **SAML Certificates**.
6. Send the Sentritec One admin the metadata XML file, and the date its signing certificate expires.

## Back in Sentritec One

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Under **SAML 2.0 Setup**, click **Upload XML**, then select the metadata XML file from your IT team.
   *The file's name appears, with **Saved** under it.*
3. Click **Run login test**.
   *A new window opens at your identity provider's sign-in page.*
4. In the new window, sign in with your own work account.
   ***Last login test passed** appears, with the time. The file shows **Verified**.*
5. Click **Done**.

> **Important:** When the signing certificate expires, SSO stops working without warning. Before that date, ask your IT team for a new metadata file, click **Reupload** beside the file, then run the login test again.

> **Note:** SAML 2.0 works in Sentritec One only. People sign in to the Sentritec Pass app another way, such as an email link or their password. See [Sign In to Sentritec Pass](sign-in-to-sentritec-pass.html).

**Next:** to make everyone on your domains sign in with SSO, see [Require SSO](require-or-remove-sso.html#require-sso).

### Troubleshooting

**Edit does not appear on the card**

- **Cause:** Your admin role does not include **Edit** on **Single Sign-On**, under **Settings**.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **Single Sign-On**.

**The card reads Add at least one email domain below first.**

- **Cause:** No email domain is added yet. Until one is, **Upload XML** does not appear and **Run login test** is greyed out.
- **Solution:** Add your domains first. See [In Sentritec One](#in-sentritec-one), steps 3 and 4.

**The message SSO test login failed appears** <!-- guide-style: ok -->

- **Cause:** Your identity provider refused the sign-in, or a value in it does not match Sentritec One. The new window says why.
- **Solution:** Ask your IT team to check **Your Client ID**, **SAML Reply URL (ACS)** and the Name ID in the identity provider. Then click **Run login test** again.

**No new window opens when I click Run login test**

- **Cause:** Your web browser blocked the new window.
- **Solution:** Allow new windows for Sentritec One in your browser, then click **Run login test** again.
