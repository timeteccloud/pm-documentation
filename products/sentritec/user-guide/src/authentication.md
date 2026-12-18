---
title: Authentication
portal: User Admin Portal
section: Account and settings
order: 4
summary: Allow people to sign in to Sentritec One through your identity provider with SSO, and allow the identity provider to keep your users up to date with SCIM.
permission: "**Single Sign-On** and **SCIM Provisioning**, under **Settings**"
---

The **Authentication** page connects Sentritec One to your identity provider, such as Microsoft Entra ID, Okta or Google Workspace. It has two tabs:

- **Single Sign-On**: allows people to sign in to Sentritec One with their work account.
- **SCIM Provisioning**: allows your identity provider to add, update and remove users in Sentritec One automatically.

To change the settings on either tab, click **Edit** on that tab. Each change is saved as soon as you make it. Click **Done** when you have finished.

Want to see what people do to sign in with SSO? See [Sign in with SSO](sign-in-to-sentritec-one.html#sign-in-with-sso).

> **Important:** Prerequisites:
> - You need admin access to your identity provider, to register Sentritec One there and copy its settings.
> - Your admin role must include **View** on a tab to see it.

## Single Sign-On

### Set up SSO

Set up SSO so people sign in to Sentritec One with the work account they already use. People with a password can still use it until you [require SSO](#require-sso).

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on the switch at the top right of the card, beside **Cancel**.
   *The rest of the card is no longer greyed out.*
3. Under **Email Domains**, click **Add Domain**.
4. In the **Add Email Domains** dialog:
   1. Enter a domain your people's emails use, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
5. Under **Wire protocol**, click the protocol your identity provider uses, **SAML 2.0** or **OIDC**.
6. Do one of the following:

   #### Option A: SAML 2.0
   1. Under **SAML 2.0 Setup**, click **Copy** beside **Your Client ID**, and enter it in your identity provider. Do the same for **SAML Reply URL (ACS)**.
   2. Click **Upload XML**, then select the metadata XML file from your identity provider.
      *The file's name appears, with **Saved** under it.*

   SAML 2.0 works in Sentritec One only. People sign in to the Sentritec Pass app another way, such as an email link or their password. See [Sign in to Sentritec Pass](sign-in-to-sentritec-pass.html). For SSO in the Sentritec Pass app too, use **OIDC**.

   #### Option B: OIDC
   1. In the list beside **OIDC Credentials**, select your identity provider: **Microsoft Entra ID**, **Okta** or **Google Workspace**.
   2. Enter the fields your identity provider needs. The text under each field says where to find the value in your identity provider.
      - **Microsoft Entra ID:** **Directory (Tenant) ID**, **Application (Client) ID** and **Client Secret**
      - **Okta:** **Okta domain**, **Client ID**, **Client Secret** and **Client ID (Native app — mobile)**
      - **Google Workspace:** **Client ID** and **Client Secret**
   3. Under **Redirect URI**, click **Copy** beside each address, and add it to the allowed redirect URIs in your identity provider. The text under each address says where it goes.

   The OIDC fields are saved when you run the login test, not as you type.

7. Click **Run login test**.
   *A new window opens at your identity provider's sign-in page.*
8. In the new window, sign in with your own work account.
   ***Last login test passed** appears, with the time.*
9. Click **Done**.

**Next:** to make everyone on your domains sign in with SSO, see [Require SSO](#require-sso).

#### Troubleshooting

**Edit does not appear on the card**

- **Cause:** Your admin role does not include **Edit** on **Single Sign-On**, under **Settings**.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **Single Sign-On**.

**The card reads Add at least one email domain below first.**

- **Cause:** No email domain is added yet. Until one is, **Upload XML** does not appear and **Run login test** is greyed out.
- **Solution:** Add your domains first, as in steps 3 and 4.

**A red message appears when I click Run login test, such as Client ID is required**

- **Cause:** A field your identity provider needs is empty.
- **Solution:** Fill in the field the message names, then click **Run login test** again.

**The message SSO test login failed appears** <!-- guide-style: ok -->

- **Cause:** Your identity provider refused the sign-in, or a value in Sentritec One does not match it. The new window says why.
- **Solution:** Correct the value in your identity provider or on the card, then click **Run login test** again.

**No new window opens when I click Run login test**

- **Cause:** Your web browser blocked the new window.
- **Solution:** Allow new windows for Sentritec One in your browser, then click **Run login test** again.

### Require SSO

Turn on **Require SSO** when everyone whose email is on your domains must sign in through your identity provider. They can no longer sign in with a password or an email link. New admins on those domains get no activation email: they sign in with SSO from the start.

> **Important:** Prerequisites:
> - SSO must be turned on and set up, with at least one email domain, and the last login test must have passed. See [Set up SSO](#set-up-sso). Until then, **Require SSO** is greyed out, and the text under it says what is missing.

> **Warning:** Admins on your domains, you included, can then sign in only through your identity provider.

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Turn on **Require SSO**.
3. Click **Done**.

> **Note:** Changing the setup turns **Require SSO** off: a new protocol, metadata file or OIDC field, or turning SSO off. Run the login test again, then turn **Require SSO** back on.

### Remove an email domain

Remove a domain your organisation no longer uses. **Require SSO** no longer applies to people on that domain: those with a password can sign in with it again. Removing the last domain turns **Require SSO** off.

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. Under **Email Domains**, click the **x** on the domain, for example **@example.com**.
3. In the **Remove email domain?** dialog, click **Remove**.

### Import users from Microsoft Entra ID

Import staff from Microsoft Entra ID when you add them as users, rather than one at a time. The **Directory Sync** card appears only when **OIDC** uses **Microsoft Entra ID**.

> **Important:** Prerequisites:
> - SSO must be turned on, with a **Client Secret** saved. Your app in Microsoft Entra ID also needs the `User.Read.All` permission.
> - Your admin role must include **View** on **Users** and **Import from CSV**, under **Users**.

1. Go to **Settings › Authentication**, then click **Sync from Microsoft** on the **Directory Sync** card.
   *The Sync from Microsoft Azure AD dialog opens. **New in Azure AD** lists the staff who are not users yet.*
2. Under **New in Azure AD**, check each person to import, for example **Ali Rahman**. To find someone, enter part of their name or email in **Search by name or email…**. To check everyone, click **Select all**.
3. Click **Import Selected**, for example **Import 3 Selected**.
   *A message says how many people were imported, and how many failed.*

**Next:** put the new users in their user groups. See [Add users to a group](manage-user-groups.html#add-users-to-a-group).

### Delete users who left

The **Sync from Microsoft Azure AD** dialog also lists, under **Left Company — Delete User**, users whose Microsoft Entra ID account is disabled or removed. Delete them when they have left your organisation.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Users**, under **Users**.

> **Warning:** **Delete** removes the user at once, without a dialog. They can no longer open any door. A deleted user cannot be restored.

1. Go to **Settings › Authentication**, then click **Sync from Microsoft** on the **Directory Sync** card.
2. Under **Left Company — Delete User**, click **Delete** on the person's row.

### Delete the SSO configuration

Delete the SSO configuration when your organisation stops using SSO, or changes identity provider and wants to start again. **Your Client ID** stays the same, so setting up again needs only new metadata or OIDC values.

> **Warning:** Deleting cannot be undone. It removes the metadata file, the OIDC values, the email domains and **Require SSO**. Nobody can sign in with SSO any more. People whom SSO or SCIM added have no password: they set one with **Forgot password?**. See [Reset your password](sign-in-to-sentritec-one.html#reset-your-password).

1. Go to **Settings › Authentication**, then click **Edit** on the **Single Sign-On (SSO) Configuration** card.
2. At the bottom of the card, click **Delete SSO**.
3. In the **Delete SSO configuration?** dialog, click **Delete**.

## SCIM Provisioning

### Connect your identity provider

Connect SCIM so your identity provider adds, changes and removes your users in Sentritec One. Once it is connected, change people in your identity provider, not in Sentritec One.

> **Important:** Prerequisites:
> - Your admin role must include **Refresh SCIM Token**, under **Settings**. Otherwise **Generate Token** is greyed out.
> - To accept only people on your own domains, add them first. See [Limit SCIM to your email domains](#limit-scim-to-your-email-domains).

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. Under **SCIM endpoint URL**, click **Copy**, and paste the address into your identity provider. **Where to configure this in your IdP** names the place for Microsoft Entra ID and Okta. <!-- guide-style: ok -->
3. Under **Refresh SCIM token**, click **Generate Token**.
   *The token appears under the button.*
4. Click **Copy** beside the token, and paste it into your identity provider as the bearer token.
5. Click **Done**.
   ***Sync status** reads **Initial sync pending** until your identity provider sends its first users.*

> **Important:** The token is shown only once, and Sentritec One does not keep it. If you lose it, see [Refresh the SCIM token](#refresh-the-scim-token).

**Next:** give the teams from your identity provider their door access. See [Add SCIM groups](manage-user-groups.html#add-scim-groups).

#### Troubleshooting

**Edit does not appear on the card**

- **Cause:** Your admin role includes neither **Edit** on **SCIM Provisioning** nor **Refresh SCIM Token**, under **Settings**.
- **Solution:** Ask your Full Access Admin to give your role the permission you need.

### Limit SCIM to your email domains

Add your email domains to allow SCIM to add only people whose email is on them. With no domain, SCIM adds people on every domain.

In your identity provider, assign only people on these domains to the Sentritec One app. SCIM refuses everyone else, and many refusals can make your identity provider stop syncing.

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. Under **Email Domains**, click **Add Domain**.
3. In the **Add Email Domains** dialog:
   1. Enter a domain, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
4. Click **Done**.

To remove a domain, click the **x** on it, then click **Remove** in the **Remove email domain?** dialog. SCIM then refuses new people on that domain. The people it already added stay.

### Refresh the SCIM token

Refresh the token when it may have been seen by someone else, or when you have lost it.

> **Important:** Prerequisites:
> - Your admin role must include **Refresh SCIM Token**, under **Settings**. Otherwise **Refresh** is greyed out.

> **Warning:** The old token stops working at once. Your identity provider cannot sync until you paste the new token into it.

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. Under **Refresh SCIM token**, click **Refresh**.
3. In the **Refresh SCIM token?** dialog, click **Refresh**.
   *The new token appears under the button. It is shown only once.*
4. Click **Copy** beside the token, and paste it into your identity provider in place of the old one.
5. Click **Done**.

### Check that SCIM is syncing

Check the tab after you connect your identity provider, or when people are missing from Sentritec One.

1. Go to **Settings › Authentication › SCIM Provisioning**.
2. Under **Sync status**, read when your identity provider last synced, and how many **Users provisioned**, **Groups synced** and **Errors** there are.
3. On the **Recent Activity** card, read each change your identity provider made. A change that failed has a red triangle, with the reason under it.

#### Troubleshooting

**A person is missing, and Recent Activity shows a failed change for them**

- **Cause:** The person's email is not on one of the SCIM email domains.
- **Solution:** Add the domain, or remove the person from the Sentritec One app in your identity provider. See [Limit SCIM to your email domains](#limit-scim-to-your-email-domains).

### Delete the SCIM configuration

Delete the SCIM configuration to stop your identity provider changing your users. The **SCIM endpoint URL** stays the same, so connecting again needs only a new token. <!-- guide-style: ok -->

> **Warning:** Deleting cannot be undone. The token stops working and your identity provider stops sending changes. The SCIM email domains are removed. People SCIM added stay as users, but no longer change with your identity provider.

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. At the bottom of the card, click **Delete SCIM**.
3. In the **Delete SCIM configuration?** dialog, click **Delete**.
