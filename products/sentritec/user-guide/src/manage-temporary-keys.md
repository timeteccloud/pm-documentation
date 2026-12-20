---
title: Give Guests Temporary Keys
portal: User Admin Portal
section: Access control
order: 3
summary: Give a guest a QR code and PIN that opens selected doors for a set time, share it with them, and revoke it if the visit ends early.
permission: Temporary Keys
hatnote: Giving a guest a key from your phone? See [Give Guests Temporary Keys](give-guests-temporary-keys.html) in the Sentritec Pass app.
checked: live
---

A temporary key gives a guest access to doors for a set time, without being added as a user. Users can also issue, share and revoke their own keys in the Sentritec Pass app (see [Give Guests Temporary Keys](give-guests-temporary-keys.html)).

> **Important:** Prerequisites:
> - At least one access level must exist. A key gives access to the doors of the access levels you give it. See [Create an access level and its schedule](manage-access-levels.html#create-an-access-level-and-its-schedule).

## Issue keys

### Issue a temporary key

Issue a key for each guest, for example a supplier coming to a meeting. You are recorded as the key's host, and access ends by itself when the key's end time passes. Sentritec One does not email the key to the guest until you share it.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Temporary Keys**. Otherwise **Add Temp Key** does not appear.
> - Temporary keys must be turned on, and you must be in one of the allowed groups, if any are set. Otherwise **Add Temp Key** is greyed out. See [Change the Temporary Keys settings](#change-the-temporary-keys-settings).
> - The guest's doors must have **Access Core Pro** or **Face Core** readers. Temporary keys work only on those, with the QR code or the PIN.

1. Go to **Temporary Keys**, then click **Add Temp Key**.
2. In the **Add Temp Key** dialog:
   1. Enter the **Guest Name** and, if you like, the **Purpose**, for example `Andrew Lim` and `Supplier meeting`.
   2. (Optional) In **Email**, enter the guest's email address, for example `andrew.lim@example.com`. You need it to share the key by email.
   3. In **Valid From** and **Valid To**, enter the date and time the key starts and ends working. They start at now and 24 hours from now. A key can be valid for up to 180 days.
   4. Under **Assign Access Level**, check each access level whose doors the guest needs, for example **Finance & Legal Floor**. To see a level's doors, click the arrow before its name. The list shows only the access levels allowed for temporary keys.

   ![The Add Temp Key dialog filled in for Andrew Lim, a supplier meeting, with Finance & Legal Floor checked](ui/manage-temporary-keys/issue-a-temporary-key/06-add-temp-key-dialog.webp)

3. Click **Create**.
   *The Temporary Key dialog opens with the key's QR code and PIN, so you can show it to a guest who is with you.*

The key works at any time between **Valid From** and **Valid To**, whatever the access level's schedule. It does not open doors during a lockdown.

To issue a key from the Sentritec Pass app, see [Add a temporary key](give-guests-temporary-keys.html#add-a-temporary-key).

**Next:** give the guest the key. See [Share a temporary key](#share-a-temporary-key).

#### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why:
  - **Name is required**
  - **At least one access level is required**
  - **Valid From cannot be a past date**
  - **Valid To must be after Valid From**
  - **A temporary key may not be valid for more than 180 days**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**Sentritec Pass shows Access Denied on the Temporary Key page**
- **Cause:** Temporary keys are turned off, or you are not in a group that is allowed to issue them.
- **Solution:** Ask an admin to add one of your groups to **Allowed groups**. See [Change the Temporary Keys settings](#change-the-temporary-keys-settings).

**I need to change a key's times or access levels**
- **Cause:** A key cannot be changed once it is created.
- **Solution:**
  1. Revoke the key. See [Revoke temporary keys](#revoke-temporary-keys).
  2. Issue a new key with the right times and access levels.

### Share a temporary key

Share the key so the guest has it before they arrive. The key is a QR code and a PIN: the guest shows the QR code at the reader, or enters the PIN. For a guest at the front desk, show them the QR code instead.

1. Go to **Temporary Keys**, then click the **View temporary key** icon (the QR code) at the right end of the key's row.
   *The Temporary Key dialog opens, with the key's QR code and PIN. To copy the PIN, click the **Copy PIN** icon.*

   ![The list of temporary keys, with the View temporary key icon on Andrew Lim's row marked](ui/manage-temporary-keys/share-a-temporary-key/02-view-temporary-key-icon.webp)

   ![The Temporary Key dialog for Andrew Lim, with its QR code, PIN, validity and the Share button](ui/manage-temporary-keys/share-a-temporary-key/03-temporary-key-pass.webp)

2. Click **Share**.
   *Sentritec One emails the guest at the key's email address, with the QR code, the PIN, the validity and the doors. The message **Invitation sent to** and the email address appears briefly at the top of the page.*

**Share** is greyed out for a key with no email, and for an expired or revoked key. Point at it to see why. If your admin role does not include **Share / Resend Key**, **Share** does not appear.

To share a key from the Sentritec Pass app, see [Share a temporary key](give-guests-temporary-keys.html#share-a-temporary-key).

## Key statuses

Each key has one of these statuses:

| Status | What it means |
| --- | --- |
| **Upcoming** | The start time has not come yet. The key opens no door until then. |
| **Active** | The key is between its start and end times. It gives access to the doors of its access levels. |
| **Expired** | The end time has passed. The key opens no door. |
| **Revoked** | Someone stopped the key. It opens no door, even inside its times. |

Expired and revoked keys stay in the list, so you can see who had access and when.

## Manage keys

### Find a temporary key

Find a key to check its status or share it again.

1. Go to **Temporary Keys**.
2. In the box under the **Name** column heading, enter part of the guest's name, for example `Andrew`.
   *The list shows only the keys whose guest name, purpose or email contains what you entered.*
3. (Optional) To narrow the list further, use the boxes under the other column headings:
   - **Access Level**: select an access level. A row shows its first level; point at a number such as **+1** to see the others.
   - **Validity**: select a date range.
   - **Status**: select a status, for example **Active**.
   - **Host**: enter part of the host's name.
4. (Optional) To save keys to a CSV file that Excel opens, check the box at the start of each key's row. Then click the export icon in the bar above the list.

#### Troubleshooting

**The list shows No guests match the current filter.**
- **Cause:** A filter from an earlier search is still set, or no key matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the guest's name again.

### Revoke temporary keys

Revoke a key when the visit is cancelled or ends early, or when the QR code or PIN has reached the wrong person. Only an **Active** or **Upcoming** key can be revoked.

> **Important:** Prerequisites:
> - To revoke a key in Sentritec One, your admin role must include **Revoke Key**, under **Temporary Keys**. Otherwise the **Revoke** icon does not appear.

> **Warning:** Revoking a key cannot be undone. The guest's QR code and PIN stop working at every reader straight away. To give the guest access again, issue a new key.

1. Do one of the following:

   #### Option A: Revoke one key in Sentritec One
   1. Go to **Temporary Keys**, then on the key's row, click the **Revoke** icon (the red circular arrow), at the right end of the row.

      ![The list of temporary keys, with the Revoke icon on Andrew Lim's row marked](ui/manage-temporary-keys/revoke-temporary-keys/02-revoke-icon.webp)

   2. In the **Revoke temporary key?** dialog, click **Revoke**.
      *The key's **Status** changes to Revoked.*

   #### Option B: Revoke several keys at once in Sentritec One
   1. Go to **Temporary Keys**, then check the box at the start of each key's row.
      *A bar appears above the list.*
   2. In the bar, click the revoke icon (the circular arrow).
   3. In the dialog, click **Revoke**.
      *Each key's **Status** changes to Revoked.*

To revoke a key from the Sentritec Pass app, see [Revoke a temporary key](give-guests-temporary-keys.html#revoke-a-temporary-key).

## Set the rules for temporary keys

### Change the Temporary Keys settings

The settings decide whether temporary keys are in use in your organisation, who can issue them and which access levels they can give.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Manage Settings**, under **Temporary Keys**. With **View** only, the panel opens greyed out. Without **View**, the settings icon does not appear.

1. Go to **Temporary Keys**, then click the **Temporary Keys settings** icon (the sliders), beside **Add Temp Key**.

   ![The Temporary Keys settings panel, with Enable feature on, every group allowed to issue keys, and Finance & Legal Floor and HR & People Ops Floor allowed](ui/manage-temporary-keys/change-the-temporary-keys-settings/02-settings-panel.webp)

2. In the **Temporary Keys settings** panel:
   1. (Optional) To stop everyone from issuing temporary keys, turn off **Enable feature**. Keys already issued keep working until they end; to stop one, revoke it. Meanwhile the Sentritec Pass app shows **Access Denied** on its **Temporary Key** page.
   2. Click the list under **Allowed groups**, then check the user groups whose members can issue temporary keys. With none checked, anyone can issue them.
   3. Click the list under **Allowed access levels**, then check the access levels a temporary key can give. With none checked, a key can give any access level.

   To take a group or an access level out, click the **x** on its name under the list.
3. Click **Save changes**. To put back the saved settings instead, click **Discard**.
