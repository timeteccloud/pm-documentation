---
title: Manage temporary keys
portal: User Admin Portal
section: Doors and access
order: 3
summary: Give a visitor a QR code and PIN that opens selected doors for a set time, share it with them, and revoke it if the visit ends early.
permission: Temporary Keys
---

A temporary key lets a visitor open doors without being added as a user. The key is a QR code and a PIN. The visitor shows the QR code at the reader, or enters the PIN. The key opens the doors of the access levels you give it, and only between its start and end times.

This guide covers every task on the Temporary Keys page. To open the page, click **Temporary Keys** in the side menu. The page lists every key, with its visitor, access levels, validity, status and host.

Each key has one of four statuses. Sentritec One sets the status from the key's times:

| Status | What it means |
| --- | --- |
| **Upcoming** | The start time has not come yet. The key opens no door until then. |
| **Active** | The key is between its start and end times. It opens the doors of its access levels. |
| **Expired** | The end time has passed. The key opens no door. |
| **Revoked** | An admin stopped the key. It opens no door, even inside its times. |

Expired and revoked keys stay in the list, so you can see who had access and when.

> **Important:** Prerequisites:
> - At least one access level must exist. A key opens the doors of the access levels you give it. See [Create an access level](manage-access-levels.html#create-an-access-level).
> - The doors must have **Access Core Pro** or **Face Core** readers. Only these readers read QR codes and PINs.

## Issue keys

### Issue a temporary key

Issue a key for each visitor, for example a supplier coming to a meeting. You are recorded as the key's host, and access ends by itself when the key's end time passes. Sentritec One does not email the key to the visitor.

1. Go to **Temporary Keys**, then click **Add Temp Key**.
2. In the **Add Temp Key** dialog:
   1. Enter the **Guest Name** and, if you like, the **Purpose**, for example `Andrew Lim` and `Supplier meeting`.
   2. (Optional) In **Email**, enter the visitor's email address, for example `andrew.lim@acmesuppliers.com`. When you share the key, the email is addressed to it.
   3. In **Valid From** and **Valid To**, enter the date and time the key starts and ends working.
   4. Under **Assign Access Level**, check each access level whose doors the visitor needs, for example **Lobby & Reception**. To see a level's doors, click the arrow before its name.

   ![The Add Temp Key dialog filled in for Andrew Lim, with Lobby & Reception checked and its doors listed](ui/manage-temporary-keys/issue-a-temporary-key/06-add-temp-key-dialog.webp)

3. Click **Create**.
   *The key appears at the top of the list, with your name under **Host**.*

**Next:** give the visitor the key. See [Share a temporary key](#share-a-temporary-key).

#### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid:
  - **Guest Name** is empty.
  - No access level is checked under **Assign Access Level**.
  - **Valid From** is not before **Valid To**.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**I need to change a key's times or access levels**
- **Cause:** A key cannot be changed once it is created.
- **Solution:**
  1. Revoke the key. See [Revoke temporary keys](#revoke-temporary-keys).
  2. Issue a new key with the right times and access levels.

### Share a temporary key

Share the key so the visitor has the PIN before they arrive. The email holds the PIN but not the QR code. For a visitor at the front desk, show them the QR code in the same dialog instead.

1. Go to **Temporary Keys**, then click the **View temporary key** icon (the QR code) at the right end of the key's row.
   *The Temporary Key dialog opens, with the key's QR code and PIN.*

   ![The list of temporary keys, with the View temporary key icon on Andrew Lim's row marked](ui/manage-temporary-keys/share-a-temporary-key/02-view-temporary-key-icon.webp)

2. Click **Share**.
   *Your email program opens a new email to the key's email, with the PIN, the validity, the access levels and the host's name.*
3. Check the email and send it from your email program. If the key has no email, enter the visitor's address first.

## Look after keys

### Find a temporary key

Find a key to check its status or share it again. The list shows 10 keys to a page.

1. Go to **Temporary Keys**.
2. In the box under the **Name** column heading, enter part of the visitor's name, for example `Andrew`.
   *The list shows only the keys whose visitor name or purpose contains what you entered.*
3. (Optional) To narrow the list further, use the boxes under the other column headings:
   - **Access Level**: enter part of an access level's name. A row shows its first level; point at a number such as **+1** to see the others.
   - **Status**: check each status to show, for example **Active**. **All** shows every status.
   - **Host**: enter part of the host's name.
4. (Optional) To save keys to a CSV file that Excel opens, check the box at the start of each key's row. Then click the download icon in the bar above the list.

#### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no key matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the visitor's name again.

### Revoke temporary keys

Revoke a key when the visit is cancelled or ends early, or when the QR code or PIN has reached the wrong person. You can revoke one key or several at once.

> **Warning:** Revoking a key cannot be undone. The visitor's QR code and PIN stop working at every reader straight away. To give the visitor access again, issue a new key.

1. Go to **Temporary Keys**.
2. Do one of the following:

   #### Option A: Revoke one key
   1. On the key's row, click the **Revoke** icon (the red circular arrow), at the right end of the row.

      ![The list of temporary keys, with the Revoke icon on Andrew Lim's row marked](ui/manage-temporary-keys/revoke-temporary-keys/02-revoke-icon.webp)

   2. In the **Revoke guest key?** dialog, click **Revoke**.
      *The key's **Status** changes to Revoked.*

   #### Option B: Revoke several keys at once
   1. Check the box at the start of each key's row.
      *A bar appears above the list.*
   2. In the bar, click the revoke icon (the circular arrow). Its tooltip reads, for example, **Revoke 2 keys**.
   3. In the dialog, click **Revoke**.
      *Each key's **Status** changes to Revoked.*

## Set the rules for temporary keys

### Change the Temporary Keys settings

The settings decide whether temporary keys are in use in your organisation, who can issue them and which access levels they can give.

1. Go to **Temporary Keys**, then click the **Temporary Keys settings** icon (the sliders), beside **Add Temp Key**.

   ![The Temporary Keys settings panel, with Enable feature on and nothing checked under Allowed groups or Allowed access levels](ui/manage-temporary-keys/change-the-temporary-keys-settings/02-settings-panel.webp)

2. In the **Temporary Keys settings** panel:
   1. (Optional) To stop everyone from issuing or using temporary keys, turn off **Enable feature**.
   2. Click the list under **Allowed groups**, then check the user groups whose members can issue temporary keys.
   3. Click the list under **Allowed access levels**, then check the access levels a temporary key can give.

   To take a group or an access level out, click the **x** on its name under the list.
3. Click **Save changes**.
