---
title: Upload Face Photos
portal: User Admin Portal
section: Users and credentials
parent: give-users-credentials
order: 3
summary: Let a user get in with their face by uploading a photo of it, and replace or remove the photo.
permission: Users
checked: live
---

With Face Unlock, a person gets in with their face. You upload a photo of their face in Sentritec One, or the person enrols their own face in the Sentritec Pass app.

> **Note:** A face opens only doors whose reader has a camera, such as a **Face Core**. **Access Core** and **Access Core Pro** readers have no camera, so give the people who use those doors a keycard or a PIN.

## Upload a face photo

Upload a face photo when a person gets in with their face and has not enrolled it in the Sentritec Pass app. Their face then opens only the doors their user groups give them access to.

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).
> - The photo must be a JPG or PNG file of up to 10 MB.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the **Face Unlock** row, click **Upload photo**.
   *The Upload Photos dialog opens.*
3. Drag a photo of the person's face onto the dialog, or click **browse** and select the photo.
4. Click **Import**.

### Troubleshooting

**Upload photo is greyed out or does not appear**
- **Cause:** Your admin role does not allow you to change the person's face:
  - Without **Edit** on **Manage Credentials**, under **Users**, **Upload photo** does not appear.
  - Unless your role can change both **Profile photo** and **Access credential (PIN, Keycard, Face)**, under **Privacy & Personal Info**, **Upload photo** is greyed out.
- **Solution:** Ask your Full Access Admin to upload the photo, or to change your role.

## Replace a face photo

Replace the photo when the person's face has changed, or when you have a clearer photo.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the **Face Unlock** row, click the **Replace photo** icon.
   *The Upload Photos dialog opens.*
3. Drag the new photo onto the dialog, or click **browse** and select the photo.
4. Click **Import**.

## Remove a face

Remove the face when the person must no longer get in with it. Their other credentials keep working.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*

   > **Warning:** Once you remove the face, it no longer opens any door, and its reference photo is removed too.

2. On the **Face Unlock** row, click the **Remove face** icon (the bin).
3. Click **Remove**.
