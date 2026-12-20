---
title: Set Up SSO with Okta
portal: User Admin Portal
section: Account and settings
parent: authentication
order: 2
summary: Connect Sentritec One to Okta with OIDC, so people sign in to Sentritec One and the Sentritec Pass app with their Okta account.
permission: "**Single Sign-On**, under **Settings**"
---

Set up SSO with Okta so people sign in to Sentritec One and the Sentritec Pass app with their Okta account. People with a password can still use it until you [require SSO](require-or-remove-sso.html#require-sso).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.
> - Someone in your IT team must be able to create app integrations in the Okta Admin Console.

## In Okta

Your IT team does these steps. Send them this section, or follow it yourself if you manage Okta.

Okta needs two apps for Sentritec One: a **Web Application** for Sentritec One and a **Native Application** for the Sentritec Pass app.

1. In the Okta Admin Console, go to **Applications**, then click **Create App Integration**.
2. Select **OIDC - OpenID Connect**, then **Web Application**.
3. Add `https://api.sentritec.io/api/v2/auth/sso/oidc/callback` as the sign-in redirect URI.
4. Leave **Client authentication** as **Client secret**.
5. Assign the people who will sign in with SSO, then save.
6. Copy the Web Application's **Client ID** and **Client Secret**.
7. Click **Create App Integration** again, then select **OIDC - OpenID Connect** and **Native Application**.
8. Add `com.timetec.sentritec://auth/callback` as the sign-in redirect URI.
9. Set **Client authentication** to **None**, and turn on **Require PKCE as additional verification**.
   The Native Application is a public client and has no client secret.
10. Assign the same people, then save.
11. Copy the Native Application's **Client ID**.
12. Under **Settings › Account**, copy your Okta domain, for example `yourcompany.okta.com`.
    It must be the domain of the default Org Authorization Server. Custom authorization servers are not supported.
13. Send the Sentritec One admin the Okta domain, the Web Application's **Client ID** and **Client Secret**, and the Native Application's **Client ID**.

## In Sentritec One

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on the switch at the top right of the card, beside **Cancel**.
   *The rest of the card is no longer greyed out.*
3. Under **Wire protocol**, click **OIDC**. It is the only protocol that also signs people in to the Sentritec Pass app. A new protocol is saved at once, even if you click **Cancel**, and needs a new login test.
4. In the list beside **OIDC Credentials**, select **Okta**.
5. Enter the values from your IT team:
   1. In **Okta domain**, enter the Okta domain.
   2. In **Client ID** and **Client Secret**, enter the Web Application's values.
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

- **Cause:** Okta refused the sign-in, or a value in Sentritec One does not match it. The new window says why. A `redirect_uri` error means a redirect URI is on the wrong app. The web address belongs on the Web Application, and the `com.timetec.sentritec` address on the Native Application.
- **Solution:** Correct the value in Okta or on the card, then click **Run login test** again.

**No new window opens when I click Run login test**

- **Cause:** Your web browser blocked the new window.
- **Solution:** Allow new windows for Sentritec One in your browser, then click **Run login test** again.
