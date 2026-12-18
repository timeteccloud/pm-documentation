---
title: Give users credentials
portal: User Admin Portal
section: Managing people
parent: manage-users-and-user-groups
order: 2
summary: Give users the keycards, PINs and other credentials they access doors with, and change or take them away.
permission: Users
---

## Give a user a credential

A credential is what a person shows at a door: a **Pin**, a **Keycard**, their face (**Face Unlock**) or their phone (**Mobile App**). A person can hold more than one, and a credential opens only the doors their user groups allow. To give credentials to many users at once, see [Give credentials to several users at once](#give-credentials-to-several-users-at-once) or [Import credentials from a CSV file](#import-credentials-from-a-csv-file).

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).

> **Note:** While a person has access to doors but no credential, their **Credentials** tab shows **ACTION NEEDED · CREDENTIAL GAP**. Every reader turns them away until they get a credential.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab, with a row for each kind of credential.*

   ![The Credentials tab with a PIN set and one active keycard, and the Face Unlock and Mobile App rows](ui/give-users-credentials/give-a-user-a-credential/01-credentials-tab.webp)

2. Do one of the following:

   ### Option A: Set a PIN
   1. On the **Pin** row, click the **Set Pin** icon (+).
      *The Set Pin dialog opens.*
   2. Enter 4 to 6 digits. To have Sentritec One make up a PIN, click the **Generate random Pin** icon instead.
   3. Click **Save**.

   ### Option B: Add a keycard
   1. On the **Keycard** row, click the **Add new card** icon (+).
      *The Add new keycard dialog opens.*
   2. In **Card UID**, enter the UID printed on the card.
   3. Click **Create**.

   A person can hold up to 4 active keycards.

   ### Option C: Upload a face photo
   The person can also enrol their own face in the Sentritec Pass app.
   1. On the **Face Unlock** row, click **Upload photo**.
      *The Upload Photos dialog opens.*
   2. Drag a photo of the person's face onto the dialog, or click **browse** and select the photo. The photo must be a JPG or PNG file of up to 10 MB.
   3. Click **Import**.

   ### Option D: Let the person unlock with the Sentritec Pass app
   1. Under **Mobile App**, turn on **Remote Unlock**, **Bluetooth Unlock** or both.
      - **Remote Unlock** lets the person unlock a door from the Sentritec Pass app, while they are inside the building's geofence.
      - **Bluetooth Unlock** lets the person's phone unlock nearby doors automatically.

      A switch that is greyed out is turned off for your whole organisation. See [Turn an unlock method on or off](manage-mobile-restriction.html#turn-an-unlock-method-on-or-off).
   2. If the person does not have the Sentritec Pass app yet, click **Send invitation** under **Mobile App**, then click **Send invitation** in the dialog.
      *The person is emailed a link to download the Sentritec Pass app.*

### Troubleshooting

**The message This card ID is already assigned to another user in this tenant appears**
- **Cause:** Another user already holds a keycard with this UID.
- **Solution:** Check the UID printed on the card. If the card now belongs to this person, remove it from the other user first. See [Change or remove a user's credential](#change-or-remove-a-user-s-credential).

**The Add new card icon is greyed out**
- **Cause:** The person already holds 4 active keycards.
- **Solution:** Deactivate or remove a keycard the person no longer uses, then add the new one.

**The Credentials tab reads You do not have permission to view Mobile App (Remote Unlock, Bluetooth Unlock).**
- **Cause:** Your admin role cannot see **Mobile App (Remote Unlock, Bluetooth Unlock)**, under **Privacy & Personal Info**. The **Mobile App** row does not appear.
- **Solution:** Ask your Full Access Admin to turn on the Sentritec Pass app for the person, or to change your role.

## Change or remove a user's credential

Change a credential when a person forgets their PIN or gets a new photo. Take one away when a keycard is lost, or when the person must no longer open doors with it. Their other credentials keep working.

> **Important:** Prerequisites:
> - The person must already hold the credential. See [Give a user a credential](#give-a-user-a-credential).

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. Do one of the following:

   ### Option A: Change or remove a PIN
   - To change the PIN, click the **Edit Pin** icon (the pencil) on the **Pin** row, enter the new digits, then click **Save**.
   - To remove the PIN, click the **Remove Pin** icon (the bin) on the **Pin** row, then click **Remove**.

   ### Option B: Deactivate, reactivate or remove a keycard
   1. On the card's tile under **Keycard**, click the **More actions** icon (the three dots).
   2. Click **Deactivate**, **Reactivate** or **Remove**, then click the same word again in the dialog.
      *The card's status changes to Deactivated or Active. A removed card leaves the list.*

   > **Warning:** **Remove** deletes the keycard for good. To stop a lost card for now, click **Deactivate** instead.

   ### Option C: Replace or remove a face photo
   - To replace the photo, click the **Replace photo** icon on the **Face Unlock** row, add the new photo, then click **Import**.
   - To remove the face, click the **Remove face** icon (the bin) on the **Face Unlock** row, then click **Remove**. The reference photo is removed too.

   ### Option D: Take away the Sentritec Pass app
   1. On the **Mobile App** row, click **Revoke access**.
   2. Click **Revoke access** in the dialog.
      *The person is signed out of the Sentritec Pass app, and **Remote Unlock** and **Bluetooth Unlock** turn off. Their keycard, PIN and face still open doors.*

   To give the app back, invite the person again, then turn the switches back on.

## Give credentials to several users at once

Give or take away one kind of credential for several users in one go, for example a PIN for everyone who started this week. Each user gets their own PIN, card or photo.

> **Important:** Prerequisites:
> - The people must already be users. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**, then check the box at the start of each person's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the icon of the credential: **Pin**, **Keycard**, **Face Unlock** or **Mobile App**.
3. Do one of the following:

   ### Option A: Give the credential
   1. Click **Enroll**.
      *A dialog opens, for example **Enroll Pin for 3 users**, with a row for each person.*
   2. On each person's row, enter what they get. Leave a row blank to skip that person.
      - **Pin:** 4 to 8 digits. To have Sentritec One make up a PIN, click the **Generate random pin** icon on the row, or **Generate all** for every row.
      - **Keycard:** the UID printed on the card, in **Card UID**.
      - **Face Unlock:** click **Choose photo** and select a photo of the person's face. <!-- guide-style: ok -->
      - **Mobile App:** nothing to enter. Each person completes pairing in the Sentritec Pass app.
   3. Click **Create**.

   ### Option B: Take the credential away
   1. Click **Revoke**.
   2. Click **Revoke** in the dialog.

## Import credentials from a CSV file

Import credentials when many users need a PIN, a keycard or a face photo at once, for example right after you import them. Each row of the file names one user and the credentials to give them. The Sentritec Pass app cannot be imported: turn it on for each user, as in [Option D](#option-d-let-the-person-unlock-with-the-sentritec-pass-app).

> **Important:** Prerequisites:
> - Every person in the file must already be a user. See [Import users from a CSV file](add-users.html#import-users-from-a-csv-file).
> - Your spreadsheet program must be able to save a file as CSV.

- [credentials_template.csv](files/credentials_template.csv) - The column names, with example rows

1. Go to **Users › User**, then click **Import › Import credentials (CSV)**.
   *The Import Credentials dialog opens at Step 1 of 3 — Upload.*
2. Click **Download template**.
   *The file credentials_template.csv downloads, with one row for each of your users. Each row already holds the user's name, external ID and email.*
3. In the template, fill in the credentials each user gets, then save the file as CSV.
   Each row names the user by `external_id` or `email`; one of the two is required. If a row has both, `external_id` is used. Fill in only the columns of the credentials the user gets. The `name` column is ignored.

   | Column | Credential | What to enter | Example |
   | --- | --- | --- | --- |
   | `external_id` | — | The user's ID in your HR system or identity provider. | `EMP0212` |
   | `email` | — | The user's email address. | `ali.rahman@example.com` |
   | `pin_value` | Pin | 4 to 6 digits. | `482917` |
   | `card_type` | Keycard | One of `mifare-classic`, `mifare-desfire-felica`, `nfc-felica`, `nfc` or `felica`. | `mifare-desfire-felica` |
   | `card_uid` | Keycard | The UID printed on the card, at least 6 characters. Required with `card_type`. | `04A3B2C1-7F2A` |
   | `face_id` | Face Unlock | The web address of a photo of the user's face, starting with `http://` or `https://`. | `https://example.com/faces/ali.jpg` |

4. Drag the file onto **Drop CSV file here**, or click **Browse files** and select the file.
5. Click **Next**.
   *Step 2 of 3 — Review Rows appears. If some rows cannot be imported, a message says how many, and each problem is listed with the rows it affects.*
6. Click the **Import** button. It shows the number of credentials, for example **Import 12 credentials**.
   *Step 3 of 3 — Import shows how many credentials were imported and skipped.*
7. Click **Done**.

### Troubleshooting

**Some rows were skipped**
- **Cause:** Each skipped row has a problem, listed under **What went wrong**, for example:
  - **No user found matching email or external_id**
  - **pin_value must be 4–6 digits**
  - **card_uid is too short**
  - **Duplicate card_uid in file**
- **Solution:**
  1. Before you click **Done**, click **Download CSV**.
     *The file credentials_import_errors.csv downloads. It lists each skipped row by its row number, with the reason in the **Error** column.*
  2. In your original file, correct those rows, and delete the rows that were imported.
  3. Import the corrected file, starting again from step 1.

**Next stays greyed out after I add the file**
- **Cause:** The file cannot be used. A message under the file gives the reason, for example:
  - **This file has no data rows to import.**
  - **None of the columns in this file match the expected template — check the header row.**
  - **The file must be under 10 MB.**
- **Solution:**
  1. Correct the file and save it as CSV.
  2. Click the **Remove file** icon beside the file name, then add the file again.

**Import credentials (CSV) is greyed out**
- **Cause:** Your admin role cannot change **Access credential (PIN, Keycard, Face)**.
- **Solution:** Ask your Full Access Admin to import the credentials, or to change your role.

**Import credentials (CSV) does not appear**
- **Cause:** Your admin role does not include **Edit** on **Manage Credentials**, under **Users**. If the **Import** button does not appear either, the role does not include **Import from CSV**.
- **Solution:** Ask your Full Access Admin to import the credentials, or to change your role.
