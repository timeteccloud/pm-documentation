---
title: Okta
portal: User Admin Portal
section: Security
parent: authentication
order: 2
summary: Connect Sentritec One to Okta with OIDC, so people sign in to Sentritec One and the Sentritec Pass app with their Okta account.
checked: live
permission: "**Single Sign-On**, under **Settings**"
---

Set up SSO with Okta so people sign in to Sentritec One and the Sentritec Pass app with their Okta account. People with a password can still use it until you [require SSO](require-or-remove-sso.html#require-sso).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.
> - Someone in your IT team must be able to create app integrations in the Okta Admin Console.

## In Okta

These steps are done by whoever manages Okta in your organisation. If that is not you, send them this section.

Okta needs two apps for Sentritec One: a **Web Application** for Sentritec One and a **Native Application** for the Sentritec Pass app.

1. In the Okta Admin Console, go to **Applications and Resources › Applications**, then click **Create App Integration**.
2. In the **Create app integration** dialog, select **OIDC - OpenID Connect**, then **Web Application**, and click **Next**.
3. On the **New Web App Integration** page:
   1. In **App integration name**, enter a name, for example `Sentritec One`.
   2. Under **Client definition**, select **Use Okta-generated client ID**.
   3. Under **Sign-in redirect URIs**, replace the example address with `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`.
   4. Under **Controlled access**, select who can sign in with SSO: **Allow everyone in your organization to access**, or **Limit access to selected groups**.
   5. Click **Save**.
   *The **Required: Copy your client secret** dialog opens. The secret appears only once.*
4. Click **Copy to clipboard**, keep the secret somewhere safe, then click **Done**.
5. Under **Client Credentials**, check that **Client authentication** is **Client secret**, then copy the **Client ID**.
6. Go to **Applications and Resources › Applications**, then click **Create App Integration** again.
7. In the **Create app integration** dialog, select **OIDC - OpenID Connect**, then **Native Application**, and click **Next**.
8. On the **New Native App Integration** page:
   1. In **App integration name**, enter a name, for example `Sentritec Pass`.
   2. Under **Client definition**, select **Use Okta-generated client ID**.
   3. Under **Sign-in redirect URIs**, replace the example address with `com.timetec.sentritec://auth/callback`.
   4. Under **Controlled access**, select the same people as for the Web Application.
   5. Click **Save**.
9. Under **Client Credentials**, check that **Client authentication** is **None** and **Require PKCE as additional verification** is checked. Then copy the **Client ID**.
   The Native Application has no client secret.
10. Click your name at the top right of the Admin Console, then copy your Okta domain, for example `yourcompany.okta.com`.
    Do not copy the Admin Console's address, which ends in `-admin.okta.com`. The Okta domain must be the domain of the default Org Authorization Server. Custom authorization servers are not supported.
11. Send the Sentritec One admin the Okta domain, the Web Application's **Client ID** and **Client Secret**, and the Native Application's **Client ID**.

## In Sentritec One

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on the switch at the top right of the card, beside **Cancel**.
   *The rest of the card is no longer greyed out.*
3. Under **Wire protocol**, click **OIDC**. It is the only protocol that also signs people in to the Sentritec Pass app. A new protocol is saved at once, even if you click **Cancel**, and needs a new login test.
4. In the list beside **OIDC Credentials**, select **Okta**.
5. Enter the values from your IT team:
   1. In **Okta domain**, enter the Okta domain.
   2. In **Client ID** and **Client Secret**, enter the Web Application's values. After another identity provider, replace the **Client ID** it left. Enter the secret even though **Client Secret** reads **Leave blank to keep the existing secret**.
   3. In **Client ID (Native app — mobile)**, enter the Native Application's **Client ID**. Without it, people cannot sign in to the Sentritec Pass app with Okta.

   The values are saved when you run the login test. If you click **Cancel** or leave the page first, they are lost.

6. Under **Email Domains**, click **Add Domain**, further down the card. The login test needs at least one domain.
7. In the **Add Email Domains** dialog:
   1. Enter a domain your people's emails use, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
8. Click **Run login test**.
   *A new window opens at the Okta sign-in page.*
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

**A red message appears when I click Run login test, such as Okta domain is required**

- **Cause:** **Okta domain** or **Client ID** is empty.
- **Solution:** Fill in the field the message names, then click **Run login test** again.

**The message SSO test login failed appears** <!-- guide-style: ok -->

- **Cause:** Okta refused the sign-in, or a value in Sentritec One does not match it. The new window says why, for example:
  - **You signed in as a different person than the email address you entered.** The Okta account's email is not the email you sign in to Sentritec One with.
- **Solution:** Correct the value in Okta or on the card, or sign out of Okta and sign in with your own account. Then click **Run login test** again.

**The new window shows 400 Bad Request, about the 'redirect_uri' parameter**

- **Cause:** A sign-in redirect URI is missing or on the wrong Okta app. The web address belongs on the Web Application, and the `com.timetec.sentritec` address on the Native Application.
- **Solution:**
  1. Correct the sign-in redirect URIs in Okta.
  2. Close the new window. The card shows **Running...** until you do.
  3. Click **Run login test**.

**No new window opens when I click Run login test**

- **Cause:** Your web browser blocked the new window.
- **Solution:** Allow new windows for Sentritec One in your browser, then click **Run login test** again.
