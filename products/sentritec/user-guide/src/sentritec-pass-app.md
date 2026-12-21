---
title: Give Sentritec Pass App Access
portal: User Admin Portal
section: Users and credentials
parent: give-users-credentials
order: 4
summary: Let a user unlock doors with their phone, invite them to the Sentritec Pass app, and take the app away.
keywords: mobile, phone unlock, mobile key, bluetooth, app access
permission: Users
checked: live
---

With the Sentritec Pass app, a person unlocks doors with their phone. There are two ways to unlock with the app:

- **Remote Unlock**: the person unlocks a door from the app, from wherever they are, unless your organisation limits it to the building's geofence or Wi-Fi.
- **Bluetooth Unlock**: the person's phone unlocks nearby doors automatically.

## Turn an unlock method on or off

Turn on an unlock method when a person gets in with their phone. Turn it off when they must stop. Their keycard, PIN and face keep working either way.

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).
> - The person must have an email address. Without one, turning on a method shows **This user has no mobile login account**.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. Under **Mobile App**, turn **Remote Unlock**, **Bluetooth Unlock** or both on or off.

   A greyed-out switch gives the reason under its name. Either the method is turned off for your whole organisation, or your role cannot change it. To turn a method on for your organisation, see [Turn an unlock method on or off](how-unlock-methods-work.html#turn-an-unlock-method-on-or-off).

**Next:** if the person does not have the Sentritec Pass app yet, see [Invite a user to the app](#invite-a-user-to-the-app).

### Troubleshooting

**The Credentials tab reads You do not have permission to view Mobile App (Remote Unlock, Bluetooth Unlock).**
- **Cause:** Your admin role cannot see **Mobile App (Remote Unlock, Bluetooth Unlock)**, under **Privacy & Personal Info**. The **Mobile App** row does not appear.
- **Solution:** Ask your Full Access Admin to turn on the Sentritec Pass app for the person, or to change your role.

## Invite a user to the app

Send an invitation when the person does not have the Sentritec Pass app yet. The person is emailed a link to download the app.

> **Important:** Prerequisites:
> - The person's profile must have an email address. Without one, **Send invitation** does not appear.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. Under **Mobile App**, click **Send invitation**.
3. Click **Send invitation** in the dialog.

### Troubleshooting

**Send invitation is greyed out**
- **Cause:** The line beside **Send invitation** gives the reason:
  - **Already using the app — this account does not need another invitation.**
  - **You do not have permission to change Mobile App (Remote Unlock, Bluetooth Unlock).**
- **Solution:** A person who already uses the app needs no invitation. For the permission, ask your Full Access Admin to send the invitation, or to change your role.

## Revoke app access

Revoke app access when the person must no longer unlock doors with their phone, for example when the phone is lost. Their keycard, PIN and face still open doors, and their access to Sentritec One does not change.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the **Mobile App** row, click **Revoke access**.

   > **Warning:** The person is signed out of the Sentritec Pass app at once, and their phone stops opening doors.

3. Click **Revoke access** in the dialog.
   *The person is signed out of the Sentritec Pass app, and **Remote Unlock** and **Bluetooth Unlock** turn off.*

To give the app back, [invite the person again](#invite-a-user-to-the-app), then [turn the unlock methods back on](#turn-an-unlock-method-on-or-off).

### Troubleshooting

**Revoke access does not appear**
- **Cause:** The person has no app access to take away: they have not been invited, or their access was revoked. **Revoke access** also does not appear when your admin role does not include **Manage App Access**, under **Users**.
- **Solution:** If your role is the cause, ask your Full Access Admin to revoke the access, or to change your role.
