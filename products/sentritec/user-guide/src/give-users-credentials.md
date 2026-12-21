---
title: Credentials
portal: User Admin Portal
section: Users and credentials
order: 2
summary: Compare the four kinds of credential, then open the page for the one you need.
keywords: keycard, card, PIN, face, phone, access method, badge
permission: Users
checked: live
---

A credential is what a person shows at a door to get in. A person can hold more than one kind.

## Kinds of credential

Each credential opens only the doors the person's user groups give them access to.

| Credential | What the person uses at the door | Who sets it up | Limits |
| --- | --- | --- | --- |
| [Pin](pins.html) | A code typed at the keypad | You, in Sentritec One | One PIN per person, 4 to 6 digits |
| [Keycard](keycards.html) | A registered card held to the reader | You, in Sentritec One | Up to 4 active keycards per person |
| [Upload Face Photos](face-unlock.html) | Their face | You upload a photo, or the person enrols their own face in the Sentritec Pass app | One photo per person, JPG or PNG, up to 10 MB. Works only at readers with a camera, such as a **Face Core** |
| [Mobile App](sentritec-pass-app.html) | Their phone, with the Sentritec Pass app | You turn on **Remote Unlock** or **Bluetooth Unlock** and send the invitation. The person signs in to the app | Your organisation can limit **Remote Unlock** to the building's geofence or Wi-Fi. Each unlock method must be turned on for your organisation |

To give many people the same kind of credential, see [Give Credentials to Many Users](give-credentials-to-many-users.html).

## The Credentials tab

Each user's credentials are on the **Credentials** tab of their details page. To open the tab, go to **Users › User**, then click the person's name.

![The Credentials tab with a PIN set and one active keycard, and the Face Unlock and Mobile App rows](ui/give-users-credentials/give-a-user-a-credential/01-credentials-tab.webp)

> **Note:** While a person has access to doors but no credential, their **Credentials** tab shows **ACTION NEEDED · CREDENTIAL GAP**. Every reader turns them away until they get a credential.
