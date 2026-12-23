---
title: Set Up SCIM Provisioning
portal: User Admin Portal
section: Security
order: 2
summary: Connect your identity provider with SCIM, so it adds, changes and turns off your users in Sentritec One and sends its groups.
permission: "**SCIM Provisioning**, under **Settings**"
checked: live
---

SCIM allows your identity provider to add users to Sentritec One, keep their names and emails up to date, and send its groups. It works with Microsoft Entra ID, Okta and other SCIM 2.0 identity providers, whichever SSO protocol you use, but not with Google Workspace.

## Connect your identity provider

Connect SCIM so your identity provider adds, changes and removes users in Sentritec One. Send your IT team two values from Sentritec One, and they paste them into the identity provider.

> **Important:** Prerequisites:
> - Your admin role must include **Refresh SCIM Token**, under **Settings**. Otherwise **Generate Token** is greyed out.
> - To accept only people on your own domains, add them first. See [Limit SCIM to your email domains](#limit-scim-to-your-email-domains).

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. Under **SCIM endpoint URL**, click **Copy**, and send the address to your IT team. <!-- guide-style: ok -->
3. Under **Refresh SCIM token**, click **Generate Token**.
   *The token appears under the button. **Sync status** reads **Initial sync pending** until your identity provider sends its first users.*
4. Click **Copy** beside the token, and send it to your IT team.
5. Click **Done**.

> **Important:** The token is shown only once, and Sentritec One does not keep it. If you lose it, see [Refresh the SCIM token](#refresh-the-scim-token).

Where your IT team pastes the two values:

| Identity provider | Where | The address | The token |
| --- | --- | --- | --- |
| Microsoft Entra ID | **Enterprise Applications ›** the app **› Provisioning**, with the mode set to **Automatic** | **Tenant URL** | **Secret Token** |
| Okta | A **SCIM 2.0 Test App (Header Auth)**, added from **Applications › Browse App Catalog**. Then its **Provisioning** tab, **Configure API Integration** | **Base URL** | **API Token**, entered as `Bearer`, a space, then the token |
| Other SCIM 2.0 identity providers | The SCIM settings | The base URL | The bearer token |

> **Note:** In Microsoft Entra ID, use a separate non-gallery Enterprise Application for SCIM. The app used for OIDC sign-in can show automatic provisioning as not supported.

> **Note:** In Okta, SCIM needs its own app: the **Web Application** used for OIDC sign-in can have no **Provisioning** tab. In the SCIM app, set **Application username format** to **Email**. Under **Provisioning › To App**, turn on **Create Users**, **Update User Attributes** and **Deactivate Users**. Then assign people to the app, and push their groups from its **Push Groups** tab.

**Next:** give the teams from your identity provider their door access. See [Add SCIM groups](manage-user-groups.html#add-scim-groups).

### Troubleshooting

**Edit does not appear on the card**

- **Cause:** Your admin role includes neither **Edit** on **SCIM Provisioning** nor **Refresh SCIM Token**, under **Settings**.
- **Solution:** Ask a Full Access Admin to give your role the permission you need.

**Okta shows Error authenticating: Unauthorized. Errors reported by remote server: Invalid or missing SCIM bearer token**

- **Cause:** **API Token** in Okta is missing `Bearer` in front of the token, or holds an older token. Each new token stops the one before it working.
- **Solution:**
  1. In Okta, in **API Token**, enter `Bearer`, a space, then the newest token.
  2. Click **Test API Credentials**.
  3. If the test still fails, refresh the token and enter the new one. See [Refresh the SCIM token](#refresh-the-scim-token).

## Limit SCIM to your email domains

Add your email domains to allow SCIM to add only people whose email is on them. With no domain, SCIM adds people on every domain. These domains are separate from the SSO **Email Domains**, and **Require SSO** uses only the SSO ones.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **SCIM Provisioning**, under **Settings**.

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. Under **Email Domains**, click **Add Domain**.
3. In the **Add Email Domains** dialog:
   1. Enter a domain, for example `example.com`, then click **Add**. Do the same for each domain.
   2. Click the button at the bottom right, for example **Add 1 domain**.
4. Click **Done**.

> **Important:** In your identity provider, assign only people on these domains to the Sentritec One app. SCIM refuses everyone else, and many refusals can make your identity provider stop syncing.

To remove a domain, click the **x** on it, then click **Remove** in the **Remove email domain?** dialog. SCIM then refuses new people on that domain. The people it already added stay.

## Refresh the SCIM token

Refresh the token when it may have been seen by someone else, or when you have lost it.

> **Important:** Prerequisites:
> - Your admin role must include **Refresh SCIM Token**, under **Settings**. Otherwise **Refresh** is greyed out.

> **Warning:** The old token stops working at once. Your identity provider cannot sync until your IT team pastes the new token into it.

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. Under **Refresh SCIM token**, click **Refresh**.
3. In the **Refresh SCIM token?** dialog, click **Refresh**.
   *The new token appears under the button. It is shown only once.*
4. Click **Copy** beside the token, and send it to your IT team to paste in place of the old one.
5. Click **Done**.

## Check that SCIM is syncing

Check the tab after you connect your identity provider, or when people are missing from Sentritec One.

1. Go to **Settings › Authentication › SCIM Provisioning**.
2. Under **Sync status**, read when your identity provider last synced, and how many **Users provisioned**, **Groups synced** and **Errors** there are.
3. On the **Recent Activity** card, read each change your identity provider made. A change that failed has a red triangle, with the reason under it.

### Troubleshooting

**A person is missing, and Recent Activity shows a failed change for them**

- **Cause:** The person's email is not on one of the SCIM email domains.
- **Solution:** Add the domain, or ask your IT team to remove the person from the Sentritec One app in your identity provider. See [Limit SCIM to your email domains](#limit-scim-to-your-email-domains).

## When someone leaves

A user whose **Source** is SCIM is managed by your identity provider. Change or remove them there, not in Sentritec One.

When your IT team removes or deactivates a person in the identity provider, Sentritec One keeps the user but turns their account off at once. They are signed out of Sentritec One and the Sentritec Pass app, and can no longer open doors. If the IT team reactivates them, their account is turned back on.

## Delete the SCIM configuration

Delete the SCIM configuration to stop your identity provider changing your users. The **SCIM endpoint URL** stays the same, so connecting again needs only a new token. <!-- guide-style: ok -->

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **SCIM Provisioning**, under **Settings**.
> - Ask your IT team to turn off provisioning in the identity provider first.

> **Warning:** Deleting cannot be undone. The token stops working and your identity provider stops sending changes. The SCIM email domains are removed. People SCIM added stay as users, but no longer change with your identity provider.

1. Go to **Settings › Authentication › SCIM Provisioning**, then click **Edit**.
2. At the bottom of the card, click **Delete SCIM**.
3. In the **Delete SCIM configuration?** dialog, click **Delete**.
