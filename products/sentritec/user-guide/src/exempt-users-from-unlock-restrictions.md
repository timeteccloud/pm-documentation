---
title: Exempt Users from Unlock Restrictions
portal: User Admin Portal
section: Configuration
parent: how-unlock-methods-work
order: 4
summary: Allow people or user groups to unlock from the Sentritec Pass app wherever they are, whatever the geofence or Wi-Fi check.
permission: "**Mobile Restriction**, under **Settings**"
checked: live
---

An exempt person or user group skips the geofence check, the Wi-Fi check or both, when they unlock a door from the Sentritec Pass app.

> **Note:** After you click **Edit**, each change saves as soon as you make it. Click **Done** to lock the page again.

> **Important:** Prerequisites:
> - To change **Exemptions**, your admin role must also include **Manage Exemptions**. Otherwise **Add Exemption** and each row's checkboxes and icon are greyed out.

## Exempt users or groups

Exempt a person or a user group who must unlock from the Sentritec Pass app wherever they are, such as Management or Security. An exempt person skips the Wi-Fi check, the geofence check or both. A person exempt through their own row or any of their groups is exempt.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Exemptions**, click **Add Exemption**.
3. In the **Add Exemption** dialog:
   1. In **Exempt Type**, select **Individual User** or **User Group**.
   2. In **Select User** or **Select Group**, select the person or group, for example **Facilities**.
   3. **Exempt from WiFi** and **Exempt from GPS** start checked. Uncheck either one if the person must still pass that check.

   ![The Add Exemption dialog with User Group, Facilities, and Exempt from WiFi and Exempt from GPS checked](ui/manage-mobile-restriction/exempt-users-or-groups/03-add-exemption-dialog.webp)

4. Click **Add**.

### Troubleshooting

**The message This user or group is already exempted appears**

- **Cause:** The person or group already has a row under **Exemptions**.
- **Solution:** Change that row instead. See [Change an exemption](#change-an-exemption).

## Change an exemption

Change an exemption when a person or group must pass the Wi-Fi check or the geofence check again, or no longer.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Exemptions**, on the row of the person or group, check or uncheck **Exempt WiFi** or **Exempt GPS**.

## Remove an exemption

Remove an exemption when the person or group must pass every check again.

> **Warning:** The exemption is removed at once, without a dialog. While **Geofencing** or **WiFi Networks** is on, the person or group's members may no longer be able to unlock doors from where they are.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Exemptions**, click the **Remove exemption** icon (the bin) on the row of the person or group, for example **Facilities**.
