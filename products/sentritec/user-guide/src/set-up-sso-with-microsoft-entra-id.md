---
title: Microsoft Entra ID
portal: User Admin Portal
section: Security
parent: authentication
order: 1
summary: Connect Sentritec One to Microsoft Entra ID with OIDC, so people sign in with their Microsoft work account, then import your staff from it.
checked: live
permission: "**Single Sign-On**, under **Settings**"
---

Set up SSO with Microsoft Entra ID so people sign in to Sentritec One and the Sentritec Pass app with their Microsoft work account. People with a password can still use it until you [require SSO](require-or-remove-sso.html#require-sso).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Single Sign-On**, under **Settings**.
> - Someone in your IT team must be able to register apps in Microsoft Entra ID, such as a Global Administrator.

## In Microsoft Entra ID

Your IT team does these steps. Send them this section, or follow it yourself if you manage Microsoft Entra ID.

1. At **portal.azure.com**, go to **App registrations**, then click **New registration**.
2. Enter a name, for example `Sentritec One SSO`, select **Single tenant**, then click **Register**.
3. On the app's overview page, copy the **Application (client) ID** and the **Directory (tenant) ID**.
4. Click **Authentication**, then **Add a platform › Web**.
5. Enter `https://api.sentritec.io/api/v2/auth/sso/oidc/callback` as the redirect URI, then click **Configure**.
   It must be under **Web**, not **Single-page application**. Under **Single-page application**, sign-in starts and then fails at the last step.
6. Click **Add a platform › Mobile and desktop applications**.
7. In the custom redirect URIs box, enter `com.timetec.sentritec://auth/callback`, then click **Configure** and **Save**.
   Leave implicit grant flows turned off. The Sentritec Pass app signs in with PKCE.
8. Click **Certificates & secrets › New client secret**, enter a description and an expiry, then click **Add**.
9. Copy the new secret's **Value**. Microsoft Entra ID shows it only once.
10. (Optional) To import staff into Sentritec One, click **API permissions › Add a permission › Microsoft Graph › Application permissions**. Add **User.Read.All**, then grant admin consent.
11. Send the Sentritec One admin the **Directory (tenant) ID**, the **Application (client) ID** and the secret's **Value**.

## In Sentritec One

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on the switch at the top right of the card, beside **Cancel**.
   *The rest of the card is no longer greyed out.*
3. Under **Wire protocol**, click **OIDC**. It is the only protocol that also signs people in to the Sentritec Pass app. A new protocol is saved at once, even if you click **Cancel**, and needs a new login test.
4. In the list beside **OIDC Credentials**, select **Microsoft Entra ID**.
5. Enter the values from your IT team in **Directory (Tenant) ID**, **Application (Client) ID** and **Client Secret**.
   They are saved when you run the login test. If you click **Cancel** or leave the page first, they are lost.
6. Under **Email Domains**, click **Add Domain**, further down the card. The login test needs at least one domain.
7. In the **Add Email Domains** dialog:
   1. Enter a domain your people's emails use, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
8. Click **Run login test**.
   *A new window opens at the Microsoft sign-in page.*
9. In the new window, sign in with your own work account.
   ***Last login test passed** appears, with the time.*
10. Click **Done**.

**Next:** bring your staff in from Microsoft Entra ID. See [Import users from Microsoft Entra ID](#import-users-from-microsoft-entra-id).

### Troubleshooting

**Edit does not appear on the card**

- **Cause:** Your admin role does not include **Edit** on **Single Sign-On**, under **Settings**.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **Single Sign-On**.

**The card reads Add at least one email domain below first.**

- **Cause:** No email domain is added yet. Until one is, **Run login test** is greyed out.
- **Solution:** Add your domains, as in steps 6 and 7.

**A red message appears when I click Run login test, such as Client ID is required**

- **Cause:** **Directory (Tenant) ID** or **Application (Client) ID** is empty.
- **Solution:** Fill in the field the message names, then click **Run login test** again.

**The message SSO test login failed appears** <!-- guide-style: ok -->

- **Cause:** Microsoft Entra ID refused the sign-in, or a value in Sentritec One does not match it. The new window says why. A common cause is the web redirect URI added under **Single-page application** instead of **Web**.
- **Solution:** Correct the value in Microsoft Entra ID or on the card, then click **Run login test** again.

**No new window opens when I click Run login test**

- **Cause:** Your web browser blocked the new window.
- **Solution:** Allow new windows for Sentritec One in your browser, then click **Run login test** again.

## Import users from Microsoft Entra ID

Import staff from Microsoft Entra ID when you add them as users, rather than one at a time. The **Directory Sync** card appears only when **OIDC** uses **Microsoft Entra ID**.

> **Important:** Prerequisites:
> - SSO must be turned on, with a **Client Secret** saved. Your app in Microsoft Entra ID also needs the `User.Read.All` permission. See [In Microsoft Entra ID](#in-microsoft-entra-id), step 10.
> - Your admin role must include **View** on **Users** and **Import from CSV**, under **Users**.

1. Go to **Settings › Authentication**, then click **Sync from Microsoft** on the **Directory Sync** card.
   *The Sync from Microsoft Azure AD dialog opens. **New in Azure AD** lists the staff on your SSO **Email Domains** who cannot sign in to Sentritec One or Sentritec Pass yet. To bring in people who already sign in, use SCIM.*
2. Under **New in Azure AD**, check each person to import, for example **Ali Rahman**. To find someone, enter part of their name or email in **Search by name or email…**. To check everyone, click **Select all**.
3. Click **Import Selected**, for example **Import 3 Selected**.
   *A message says how many people were imported, and how many failed.*

**Next:** put the new users in their user groups. See [Add users to a group](manage-user-groups.html#add-users-to-a-group).

### Troubleshooting

**The dialog reads Could not connect to Azure AD**

- **Cause:** The message under it says why:
  - **Entra directory sync needs …**: the value it names is empty on the **Single Sign-On (SSO) Configuration** card.
  - **Failed to obtain Microsoft access token**: Microsoft Entra ID refused a value on the card, such as an expired **Client Secret**.
  - **Graph API error**: your app in Microsoft Entra ID does not have the `User.Read.All` permission with admin consent.
- **Solution:** Do one of the following, then click **Sync from Microsoft** again:
  - Enter or correct the value on the card, then click **Run login test** to save it. See [In Sentritec One](#in-sentritec-one).
  - Ask your IT team to add the permission. See [In Microsoft Entra ID](#in-microsoft-entra-id), step 10.

## Delete users who left

The **Sync from Microsoft Azure AD** dialog also lists, under **Left Company — Delete User**, users whose Microsoft Entra ID account is disabled or removed. Delete them when they have left your organisation.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Users**, under **Users**.

> **Warning:** **Delete** removes the user at once, without a dialog. They can no longer open any door. A deleted user cannot be restored.

1. Go to **Settings › Authentication**, then click **Sync from Microsoft** on the **Directory Sync** card.
2. Under **Left Company — Delete User**, click **Delete** on the person's row.
