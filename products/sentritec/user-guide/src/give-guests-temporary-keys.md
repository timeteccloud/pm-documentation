---
title: Give Guests Temporary Keys
portal: Sentritec Pass
section: Users and credentials
parent: use-the-sentritec-pass-app
order: 5
summary: Give a guest a QR code and PIN that opens selected doors for a set time, send it to them, and revoke it if the visit ends early.
hatnote: An admin issuing keys in Sentritec One? See [Temporary Keys](manage-temporary-keys.html) for the web portal.
checked: live
---

A temporary key allows a guest through your organisation's doors for a set time, without an account of their own. The key icon at the bottom of the screen opens the **Temporary Key** page, which lists the keys you gave:

- **Active** lists the keys that work now or will work later.
- **History** lists the keys that have expired or that were revoked.

## Add a temporary key

Add a key for each guest, for example a friend visiting or a supplier coming to a meeting. Access ends by itself when the key's end time passes. A key cannot be changed once it is added.

> **Important:** Prerequisites:
> - Your organisation must allow you to give temporary keys. Otherwise the **Temporary Key** page shows **Access Denied**.

1. Tap the key icon at the bottom of the screen, then tap **Add Temporary Key**.
2. In the **Add Temporary Key** form:
   1. In **Name**, enter the guest's name, for example `Andrew Lim`.
   2. (Optional) In **Purpose**, enter why they are coming, for example `Supplier meeting`. Left empty, the purpose is `Guest`.
   3. Tap **Access Level**, check each access level whose doors the guest needs, then tap **Done**.
   4. Tap **Valid From**, select the date, then the time the key starts working. Then do the same for **Valid To**. They start at now and 24 hours from now. A key can be valid for up to 180 days.

   ![The Add Temporary Key form filled in for Andrew Lim, a supplier meeting, with Finance & Legal Floor selected](ui/give-guests-temporary-keys/add-a-temporary-key/02-add-temporary-key-form.webp)

3. Tap **Create Key**.

**Next:** send the key to your guest. See [Share a temporary key](#share-a-temporary-key).

### Troubleshooting

**The Temporary Key page shows Access Denied**
- **Cause:** One of these:
  - Your organisation has turned temporary keys off, or you are not in a group that is allowed to give them.
  - The page could not load, for example because your phone lost its connection.
- **Solution:**
  1. Check your phone's connection, then pull the page down to check again.
  2. If **Access Denied** still appears, ask your admin to allow you to give temporary keys.

**The form shows a message in red when I tap Create Key**
- **Cause:** A field is missing or not valid. The message says which, for example:
  - **Please fill in all required fields**: **Name** or **Access Level** is empty. <!-- guide-style: ok -->
  - **"Valid To" must be at least 1 minute after "Valid From"**
  - **A temporary key may not be valid for more than 180 days**
- **Solution:** Correct the field, then tap **Create Key** again.

**Select Access Level shows No access levels available**
- **Cause:** The access levels allowed for temporary keys were all deleted, or your organisation has no access levels.
- **Solution:** Ask your admin which access levels temporary keys can give.

**I need to change a key's times or doors**
- **Cause:** A key cannot be changed once it is added.
- **Solution:**
  1. Revoke the key. See [Revoke a temporary key](#revoke-a-temporary-key).
  2. Add a new key with the right times and access levels.

## Share a temporary key

Share the key so your guest has it before they arrive. The key is a QR code and a PIN: the guest shows the QR code at the reader, or enters the PIN. If your guest is with you, show them the QR code on your screen instead.

1. Tap the key icon at the bottom of the screen, then tap the guest's key.
   *The key opens on its **QR Code** tab, with the QR code, the validity and the PIN.*

   ![A temporary key on its QR Code tab, with the QR code, the validity, the PIN, Share and Revoke Access](ui/give-guests-temporary-keys/share-a-temporary-key/01-temporary-key.webp)

2. Tap **Share**, then select how to send it, for example a messaging app.
   *The message holds the validity, the purpose, the PIN and the QR code as a picture. It is written in English, whatever language Sentritec Pass is set to.*

To copy only the PIN, tap it.

An expired or revoked key shows **Back to List** instead of **Share**, and its QR code is blurred.

## Check when a guest used their key

Check a key's access record to see when your guest came, and at which doors.

1. Tap the key icon at the bottom of the screen, then tap the guest's key.
2. Tap **Access Record**.
   *Each door the guest tried is listed with the time, and **GRANTED** or **DENIED**.*

## Revoke a temporary key

Revoke a key when the visit is cancelled or ends early, or when the QR code or PIN has reached the wrong person. Only a key under **Active** can be revoked.

> **Warning:** Revoking a key cannot be undone. The guest's QR code and PIN stop working at every reader. To give the guest access again, add a new key.

1. Tap the key icon at the bottom of the screen, then tap the guest's key under **Active**.
2. Tap **Revoke Access**, then tap **Revoke** in the dialog.
   *The key moves to **History**.*
