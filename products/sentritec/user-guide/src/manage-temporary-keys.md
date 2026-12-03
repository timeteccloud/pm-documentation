---
title: Manage temporary keys
portal: User Admin Portal
section: Doors and access
order: 3
summary: Give a visitor a QR code and PIN that opens selected doors for a set time, share it with them, and revoke it if the visit ends early.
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

## Before you begin

You need:

- **Full Access Admin**, or a role that includes permission on **Temporary Keys**. If you are not sure, ask your Full Access Admin.
- at least one access level, because a key uses the doors of existing access levels. See [Create an access level](manage-doors-and-access-levels.html#create-an-access-level).
- doors with **Access Core Pro** or **Face Core** readers. Temporary keys work only on these readers, because they read QR codes and PINs.

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Issue keys

### Issue a temporary key

Issue a key for each visitor, for example a supplier coming to a meeting. Access ends by itself when the key's end time passes.

1. Click **Temporary Keys › Add Temp Key**.
   *The Add Temp Key dialog opens. **Valid From** is one hour from now, and **Valid To** is one day after that.*
2. In **Guest Name**, enter the visitor's name, for example `Andrew Lim`.
3. (Optional) In **Purpose**, enter the reason for the visit, for example `Supplier meeting`.
4. (Optional) In **Email**, enter the visitor's email address, for example `andrew.lim@acmesuppliers.com`. When you share the key, the email is addressed to it.
5. In **Valid From** and **Valid To**, enter the date and time the key starts and ends working.
6. Under **Assign Access Level**, check each access level whose doors the visitor needs, for example **Lobby & Reception**.
   *The number of levels checked appears beside **Assign Access Level**, for example **1 selected**.*
   To see a level's doors, click the arrow before its name. The doors appear under **Grants access to**. To find a level, enter its name in **Search by name**.

   ![The Add Temp Key dialog filled in for Andrew Lim, with Lobby & Reception checked and its doors listed](ui/manage-temporary-keys/issue-a-temporary-key/06-add-temp-key-dialog.webp)

7. Click **Create**.
   *The dialog closes and the message **Temporary key sent to Andrew Lim** appears. The key appears at the top of the list, with your name under **Host**.*

Sentritec One does not email the visitor. To give the visitor the key, see [Share a temporary key](#share-a-temporary-key).

**Guest Name**, **Valid From**, **Valid To** and at least one access level are required. If **Guest Name** is empty, it is outlined in red. If no level is checked, the **Assign Access Level** panel is outlined in red. If **Valid From** is not before **Valid To**, both are outlined in red. In each case the key is not created.

#### Good to know

- You are recorded as the key's host. The host is shown on the key, so reception knows who the visitor is seeing.
- A key cannot be changed once it is created. To change the times or the access levels, revoke the key and issue a new one. See [Revoke temporary keys](#revoke-temporary-keys).
- While the list is empty, the page shows **No temporary keys yet**, with **Issue a key** to open the same dialog. If your organisation has no access level yet, the page shows **Go to Access Levels** in its place.

### Share a temporary key

Share the key so the visitor has the PIN before they arrive. The same dialog shows the QR code, for a visitor at the front desk.

1. Click **Temporary Keys**.
   *The list of keys appears.*
2. On the key's row, click the **View temporary key** icon (the QR code), at the right end of the row.
   *The Temporary Key dialog opens. It shows the visitor's name and email, the QR code, the PIN, and the key's **Validity**, **Access Level**, **Host** and **Purpose**.*

   ![The list of temporary keys, with the View temporary key icon on Andrew Lim's row marked](ui/manage-temporary-keys/share-a-temporary-key/02-view-temporary-key-icon.webp)

3. Click **Share**.
   *Your email program opens a new email with the subject **Temporary access key for Andrew Lim**, addressed to the key's email. The email holds the PIN, the validity, the access levels and the host's name. The dialog closes.*
4. Check the email and send it from your email program.

#### Good to know

- The email holds the PIN but not the QR code. To give the visitor the QR code, show them the Temporary Key dialog.
- If the key has no email, the new email has no address. Enter the visitor's address before you send it.
- To copy the PIN, click the **Copy PIN** icon beside it. The message **PIN copied to clipboard** appears.

## Look after keys

### Find a temporary key

Find a key to check its status or share it again. The list shows 10 keys to a page.

1. Click **Temporary Keys**.
   *The list of keys appears.*
2. In the box under the **Name** column heading, enter part of the visitor's name, for example `Andrew`.
   *The list shows only the keys whose visitor name or purpose contains what you entered.*

   ![The list of temporary keys, with Andrew entered in the box under Name and the box marked](ui/manage-temporary-keys/find-a-temporary-key/02-filter-by-name.webp)

3. (Optional) To narrow the list further, use the boxes under the other column headings:
   - **Access Level**: enter part of an access level's name.
   - **Status**: check each status to show, for example **Active**. **All** shows every status.
   - **Host**: enter part of the host's name.

   *The list shows only the keys that match every filter you set.*

Each row shows:

- **Name**: the visitor's name, with the purpose under it
- **Access Level**: the first access level. If the key has more, a number such as **+1** follows it; point at the number to see their names.
- **Validity**: the start and end, for example **26 Nov 2026 (07:00 AM - 10:00 PM)** for a key that starts and ends on the same day
- **Status** and **Host**

#### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no key matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the visitor's name again.

#### Good to know

- To sort the list, click a column heading. Click it again to reverse the order, and a third time to stop sorting. The **Reset sorting** icon, beside **Clear filters**, puts the list back in its first order.
- To save keys to a CSV file that Excel opens, check the box at the start of each key's row. In the bar above the list, click the download icon. Its tooltip reads, for example, **Export 2 rows to Excel**.

### Revoke temporary keys

Revoke a key when the visit is cancelled or ends early, or when the QR code or PIN has reached the wrong person. Revoke one key or several at once.

> **Warning:** Revoking a key cannot be undone. The visitor's QR code and PIN stop working at every reader straight away. To give the visitor access again, issue a new key.

1. Click **Temporary Keys**.
   *The list of keys appears.*
2. Do one of the following:

   #### Option A: Revoke one key
   1. On the key's row, click the **Revoke** icon (the red circular arrow), at the right end of the row.
      *The Revoke guest key? dialog opens and names the visitor.*

      ![The list of temporary keys, with the Revoke icon on Andrew Lim's row marked](ui/manage-temporary-keys/revoke-temporary-keys/02-revoke-icon.webp)

   2. Click **Revoke**.
      *The message **Temporary key for Andrew Lim revoked** appears. The key's **Status** changes to Revoked, and the **Revoke** icon leaves its row.*

   #### Option B: Revoke several keys at once
   1. Check the box at the start of each key's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the revoke icon (the circular arrow). Its tooltip reads, for example, **Revoke 2 keys**.
      *The Revoke 2 temporary keys? dialog opens, with the number of rows you selected.*
   3. Click **Revoke**.
      *The message **2 temporary keys revoked** appears. Each key's **Status** changes to Revoked.*

A revoked key stays in the list. Its **View temporary key** icon still opens its details.

## Set the rules for temporary keys

### Change the Temporary Keys settings

The settings decide whether temporary keys are in use in your organisation, who can issue them and which access levels they can give.

1. Click **Temporary Keys**.
   *The list of keys appears.*
2. Click the **Temporary Keys settings** icon (the sliders), beside **Add Temp Key**.
   *The Temporary Keys settings panel opens on the right. A note at the top says that temporary keys only work on **Access Core Pro** and **Face Core** readers.*

   ![The Temporary Keys settings panel, with Enable feature on and nothing checked under Allowed groups or Allowed access levels](ui/manage-temporary-keys/change-the-temporary-keys-settings/02-settings-panel.webp)

3. Change the settings as needed. To check groups or access levels, click the list under the setting.

   | Setting | What it sets |
   | --- | --- |
   | **Enable feature** | Turn on to use temporary keys. It is on at first. Turned off, the panel reads **No one can issue or use temporary keys until you re-enable.** |
   | **Allowed groups** | Check the user groups whose members can issue temporary keys. |
   | **Allowed access levels** | Check the access levels a temporary key can give. |

   *Each group or access level you check appears under its list.*
   To take a group or an access level out, click the **x** on its name under the list. While **Enable feature** is off, **Allowed groups** and **Allowed access levels** are greyed out.
4. Click **Save changes**.
   *The message **Temporary Keys settings saved** appears.*

#### Good to know

- **Save changes** and **Discard** are greyed out until you change something. **Discard** puts back the saved settings.
