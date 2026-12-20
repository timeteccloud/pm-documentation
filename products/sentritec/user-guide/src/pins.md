---
title: Set PINs
portal: User Admin Portal
section: Users and credentials
parent: give-users-credentials
order: 1
summary: Give a user a code to type at a door's keypad, and change or remove it.
permission: Users
checked: live
---

A PIN is a code of 4 to 6 digits that a person types at a door's keypad. Each person has one PIN.

> **Note:** An **Access Core** reader has no keypad, so a PIN does not open its doors.

## Set a PIN

Set a PIN when a person gets in at doors with a keypad. The PIN opens only the doors their user groups give them access to.

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the **Pin** row, click the **Set Pin** icon (+).
   *The Set Pin dialog opens.*
3. Enter 4 to 6 digits that no one else in your organisation uses, including guests' temporary keys. To have Sentritec One make up a PIN, click the **Generate random Pin** icon instead.
4. Click **Save**.

### Troubleshooting

**Save stays greyed out**
- **Cause:** The PIN has fewer than 4 digits.
- **Solution:** Enter 4 to 6 digits, or click the **Generate random Pin** icon.

**The message This PIN is already in use appears**
- **Cause:** Another user or a guest's temporary key already has this PIN.
- **Solution:** Enter other digits, or click the **Generate random Pin** icon.

**The Set Pin icon is greyed out or does not appear**
- **Cause:** Your admin role does not allow you to change credentials:
  - Without **Edit** on **Manage Credentials**, under **Users**, the icon does not appear.
  - Without permission to change **Access credential (PIN, Keycard, Face)**, under **Privacy & Personal Info**, the icon is greyed out.
- **Solution:** Ask your Full Access Admin to set the PIN, or to change your role.

## Change a PIN

Change a PIN when a person forgets it, or when someone else has learned it. The old PIN stops opening doors.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the **Pin** row, click the **Edit Pin** icon (the pencil).
   *The Set Pin dialog opens.*
3. Enter the new digits, or click the **Generate random Pin** icon.
4. Click **Save**.

## Remove a PIN

Remove a PIN when the person must no longer get in with a code. Their other credentials keep working, and you can set a new PIN later.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*

   > **Warning:** Once you remove the PIN, it no longer opens any door.

2. On the **Pin** row, click the **Remove Pin** icon (the bin).
3. Click **Remove**.
