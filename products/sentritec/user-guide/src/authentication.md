---
title: Single sign-on (SSO)
portal: User Admin Portal
section: Account and settings
order: 4
summary: Allow people to sign in to Sentritec One with the work account from your identity provider, and find the set-up page for your identity provider.
permission: "**Single Sign-On**, under **Settings**"
---

Single sign-on (SSO) allows people to sign in to Sentritec One with the work account they already use. The account comes from your identity provider, such as Microsoft Entra ID, Okta or Google Workspace. You set it up on the **Single Sign-On** tab of **Settings › Authentication**. The page's other tab has its own guide: [SCIM provisioning](scim-provisioning.html).

To change the settings on the tab, click **Edit**. Each change is saved as soon as you make it. Click **Done** when you have finished.

Setting up SSO takes two people: you in Sentritec One, and your IT team in the identity provider. Each page below says what to send your IT team and what to ask them for.

Want to see what people do to sign in with SSO? See [Sign in with SSO](sign-in-to-sentritec-one.html#sign-in-with-sso).

## What each identity provider supports

| Identity provider | SAML 2.0 | OIDC | SSO in the Sentritec Pass app |
| --- | --- | --- | --- |
| Microsoft Entra ID | Yes | Yes | With OIDC only |
| Okta | Yes | Yes | With OIDC only |
| Google Workspace | Yes | Yes | With OIDC only |
| Another SAML provider | Yes | No | No |

Use **OIDC** if your identity provider is Microsoft Entra ID, Okta or Google Workspace. It is the only protocol that also signs people in to the Sentritec Pass app. **SAML 2.0** works in Sentritec One only.

To keep your users up to date from the identity provider as well, see [SCIM provisioning](scim-provisioning.html). It works with either protocol.

## Work with your IT team

What to send your IT team, and what to ask them for, for each way of setting up SSO:

| Set up | Send your IT team | Ask your IT team for |
| --- | --- | --- |
| [Microsoft Entra ID (OIDC)](set-up-sso-with-microsoft-entra-id.html) | `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`, under the **Web** platform, not **Single-page application**. `com.timetec.sentritec://auth/callback`, under **Mobile and desktop applications** | The **Directory (Tenant) ID**, the **Application (Client) ID** and a **Client Secret**. To import staff with Directory Sync, the app also needs the `User.Read.All` permission |
| [Okta (OIDC)](set-up-sso-with-okta.html) | `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`, on a **Web Application**. `com.timetec.sentritec://auth/callback`, on a separate **Native Application** | The Okta domain, the Web Application's **Client ID** and **Client Secret**, and the Native Application's **Client ID** |
| [Google Workspace (OIDC)](set-up-sso-with-google-workspace.html) | `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`, on a **Web application** OAuth client | The **Client ID** and **Client Secret** of that OAuth client |
| [Any provider (SAML 2.0)](set-up-sso-with-saml.html) | **Your Client ID** and **SAML Reply URL (ACS)**, copied from the **Single Sign-On** tab | The metadata XML file |
