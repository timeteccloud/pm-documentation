---
title: Single Sign-On (SSO)
portal: User Admin Portal
section: Security
order: 1
summary: Allow people to sign in to Sentritec One with the work account from your identity provider, and find the set-up page for your identity provider.
keywords: Microsoft, Google, Okta, SAML, OIDC, single sign-on, work account, login
permission: "**Single Sign-On**, under **Settings**"
checked: live
---

Single sign-on (SSO) allows people to sign in to Sentritec One with their work account, such as a Microsoft, Okta or Google account. Setting it up takes two people: you, on the **Single Sign-On** tab of **Settings › Authentication**, and your IT team, in the identity provider.

## What each identity provider supports

| Identity provider | SAML 2.0 | OIDC | SSO in the Sentritec Pass app |
| --- | --- | --- | --- |
| Microsoft Entra ID | Yes | Yes | With OIDC only |
| Okta | Yes | Yes | With OIDC only |
| Google Workspace | Yes | Yes | With OIDC only |
| Another SAML provider | Yes | No | No |

Use **OIDC** if your identity provider is Microsoft Entra ID, Okta or Google Workspace. It is the only protocol that also signs people in to the Sentritec Pass app. **SAML 2.0** works in Sentritec One only.

To keep your users up to date from the identity provider as well, see [Set Up SCIM Provisioning](scim-provisioning.html). It works with either protocol.

## Work with your IT team

For OIDC, your IT team registers two redirect addresses in the identity provider:

- **Web address:** `https://api.sentritec.io/api/v2/auth/sso/oidc/callback`
- **App address:** `com.timetec.sentritec://auth/callback`, for the Sentritec Pass app

What to send your IT team, and what to ask them for:

| Set up | Send your IT team | Ask your IT team for |
| --- | --- | --- |
| [Microsoft Entra ID (OIDC)](set-up-sso-with-microsoft-entra-id.html) | The web address, under the **Web** platform, not **Single-page application**. The app address, under **Mobile and desktop applications** | The **Directory (Tenant) ID**, the **Application (Client) ID** and a **Client Secret**. To import staff with Directory Sync, the app also needs the `User.Read.All` permission |
| [Okta (OIDC)](set-up-sso-with-okta.html) | The web address, on a **Web Application**. The app address, on a separate **Native Application** | The Okta domain, the Web Application's **Client ID** and **Client Secret**, and the Native Application's **Client ID** |
| [Google Workspace (OIDC)](set-up-sso-with-google-workspace.html) | The web address, on a **Web application** OAuth client | The **Client ID** and **Client Secret** of that OAuth client |
| [Any provider (SAML 2.0)](set-up-sso-with-saml.html) | **Your Client ID** and **SAML Reply URL (ACS)**, copied from the **Single Sign-On** tab | The metadata XML file |

Only people whom SCIM or Directory Sync added can sign in with SSO. People you add in Sentritec One keep signing in with an email link or a password. See [Set Up SCIM Provisioning](scim-provisioning.html) and [Import users from Microsoft Entra ID](set-up-sso-with-microsoft-entra-id.html#import-users-from-microsoft-entra-id).

**Next:** to see what people do to sign in, see [Sign in with SSO](sign-in-to-sentritec-one.html#sign-in-with-sso).
