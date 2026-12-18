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
- **SCIM Provisioning**: allows the identity provider to add, update and remove users in Sentritec One automatically.

To change the settings on either tab, click **Edit** on that tab. Each change is saved as soon as you make it. Click **Done** when you have finished.

Setting up SSO or SCIM takes two people: you in Sentritec One, and your IT team in the identity provider. Each page below says what to send your IT team and what to ask them for.

Want to see what people do to sign in with SSO? See [Sign in with SSO](sign-in-to-sentritec-one.html#sign-in-with-sso).

## What each identity provider supports

| Identity provider | SAML 2.0 | OIDC | SSO in the Sentritec Pass app | SCIM |
| --- | --- | --- | --- | --- |
| Microsoft Entra ID | Yes | Yes | With OIDC only | Yes |
| Okta | Yes | Yes | With OIDC only | Yes |
| Google Workspace | Yes | Yes | With OIDC only | No |
| Another SAML provider | Yes | No | No | If it supports SCIM 2.0 |

Use **OIDC** if your identity provider is Microsoft Entra ID, Okta or Google Workspace. It is the only protocol that also signs people in to the Sentritec Pass app. **SAML 2.0** works in Sentritec One only.

SCIM works with either protocol. It is set up separately from SSO.

## Work with your IT team

What to send your IT team, and what to ask them for, for each way of setting up SSO:

| Set up | Send your IT team | Ask your IT team for |
| --- | --- | --- |
| [Microsoft Entra ID (OIDC)](set-up-sso-with-microsoft-entra-id.html) | `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`, under the **Web** platform, not **Single-page application**. `com.timetec.sentritec://auth/callback`, under **Mobile and desktop applications** | The **Directory (Tenant) ID**, the **Application (Client) ID** and a **Client Secret**. To import staff with Directory Sync, the app also needs the `User.Read.All` permission |
| [Okta (OIDC)](set-up-sso-with-okta.html) | `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`, on a **Web Application**. `com.timetec.sentritec://auth/callback`, on a separate **Native Application** | The Okta domain, the Web Application's **Client ID** and **Client Secret**, and the Native Application's **Client ID** |
| [Google Workspace (OIDC)](set-up-sso-with-google-workspace.html) | `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`, on a **Web application** OAuth client | The **Client ID** and **Client Secret** of that OAuth client |
| [Any provider (SAML 2.0)](set-up-sso-with-saml.html) | **Your Client ID** and **SAML Reply URL (ACS)**, copied from the **Single Sign-On** tab | The metadata XML file |
| [SCIM](scim-provisioning.html#connect-your-identity-provider) | The **SCIM endpoint URL** and a token, copied from the **SCIM Provisioning** tab | Nothing. Your IT team turns on provisioning in the identity provider | <!-- guide-style: ok -->
