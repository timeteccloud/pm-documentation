---
title: Set Temporary Key Rules
portal: User Admin Portal
section: Access control
parent: manage-temporary-keys
order: 1
summary: Turn temporary keys on or off, and set who can issue them and which access levels a key can give.
permission: "**Manage Settings**, under **Temporary Keys**"
checked: live
---

The Temporary Keys settings decide whether temporary keys are in use in your organisation, who can issue them and which access levels they can give.

## Change the Temporary Keys settings

Turn temporary keys on before anyone issues a key: for a new organisation they start off. Change the settings again when your rules for guests change.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Manage Settings**, under **Temporary Keys**. With **View** only, the panel opens greyed out. Without **View**, the settings icon does not appear.
> - Your admin role must also include **View** on **User Groups**, under **Users**, and **View** on **Access Levels**, under **Doors / Access Levels**. Otherwise a list shows **No options available.** and does not show what is saved.

1. Go to **Temporary Keys**, then click the **Temporary Keys settings** icon (the sliders), beside **Add Temp Key**.

   ![The Temporary Keys settings panel, with Enable feature on, every group allowed to issue keys, and Finance & Legal Floor and HR & People Ops Floor allowed](ui/set-temporary-key-rules/change-the-temporary-keys-settings/02-settings-panel.webp)

2. In the **Temporary Keys settings** panel:
   1. Turn on **Enable feature** to allow temporary keys. To stop everyone from issuing them, turn it off. Keys already issued keep working until they end; to stop one, [revoke it](manage-temporary-keys.html#revoke-temporary-keys). While it is off, the Sentritec Pass app shows **Access Denied** on its **Temporary Key** page.
   2. Click the list under **Allowed groups**, then check the user groups whose members can issue temporary keys. With none checked, anyone can issue them.
   3. Click the list under **Allowed access levels**, then check the access levels a temporary key can give. With none checked, a key can give any access level.

   To take a group or an access level out, click the **x** on its name under the list.
3. Click **Save changes**. To put back the saved settings instead, click **Discard**.
