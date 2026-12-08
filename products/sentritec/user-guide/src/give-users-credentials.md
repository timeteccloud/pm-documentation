---
title: Give users credentials
portal: User Admin Portal
section: Managing people
parent: manage-users-and-user-groups
order: 2
summary: Give users the keycards, PINs and other credentials they open doors with.
permission: Users
---

## Give a user a credential

A credential is what a person shows at a door: a **Pin**, a **Keycard**, their face (**Face Unlock**) or their phone (**Mobile App**). Give a user a credential from their details page. A person can hold more than one credential, including more than one keycard.

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. On the **User** tab, click the person's name.
   *The person's details page opens on the **Credentials** tab. The tab shows the number of credentials the person holds, for example **Credentials (0)**.*

   ![Sarah Chen's details page, with the Credentials tab marked and the Pin, Keycard, Face Unlock and Mobile App rows below it](ui/manage-users-and-user-groups/give-a-user-a-credential/02-credentials-tab.webp)

3. Do one of the following:

   ### Option A: Set a PIN
   1. On the **Pin** row, click the **Set Pin** icon (+).
      *The Set Pin dialog opens.*
   2. Enter 4 to 6 digits. To have Sentritec One make up a 6-digit PIN, click the **Generate random Pin** icon instead.

      ![The Set Pin dialog with a 6-digit PIN and the Generate random Pin icon beside it](ui/manage-users-and-user-groups/give-a-user-a-credential/03-set-pin-dialog.webp)

   3. Click **Save**. **Save** is available once you have entered at least 4 digits.
      *The message **Pin saved** appears, and the PIN's digits appear on the **Pin** row.*

   ### Option B: Add a keycard
   1. On the **Keycard** row, click the **Add new card** icon (+).
      *The Add new keycard dialog opens.*
   2. In **Card UID**, enter the UID printed on the card, at least 6 characters. To read the UID from the card instead, click the **Scan card** icon.

      ![The Add new keycard dialog with a card UID in Card UID and the Scan card icon at the right of the field](ui/manage-users-and-user-groups/give-a-user-a-credential/03-add-new-keycard-dialog.webp)

   3. Click **Create**.
      *The message **Card added** appears. The card appears under the **Keycard** row, with its UID and the status Active.*

   ### Option C: Upload a face photo
   1. On the **Face Unlock** row, click **Upload photo**.
      *The Upload Photos dialog opens.*

      ![The Upload Photos dialog: the drop area with browse, and Import from URL with Upload below it](ui/manage-users-and-user-groups/give-a-user-a-credential/03-upload-photos-dialog.webp)

   2. Add a photo of the person's face. The photo must be a PNG, JPG, JPEG or WEBP file of 5 MB or less. Add it in one of two ways:
      - Drag the photo onto the dialog, or click **browse** and select the photo.
      - Enter the photo's web address in **Import from URL**, then click **Upload**.

      *The photo appears below the drop area, with a progress bar.*
   3. When the progress bar reaches 100%, click **Import**.
      *The message **Face photo uploaded** appears, and the photo appears on the **Face Unlock** row.*

   ### Option D: Let the person unlock with the Sentritec Pass app
   1. Under **Mobile App**, turn on **Remote Unlock**, **Bluetooth Unlock** or both.
      - **Remote Unlock** lets the person unlock a door from the Sentritec Pass app.
      - **Bluetooth Unlock** lets the person's phone unlock nearby doors automatically.
   2. If the person does not have the Sentritec Pass app yet, click **Send invitation**.
      *The Send invitation? dialog opens.*
   3. Click **Send**.
      *The message **Invitation sent to** appears, followed by the person's email address. The invitation emails the person a link to download the Sentritec Pass app.*

### Good to know

- A credential opens only the doors that the person's user groups and their access levels allow. A person in no user group opens nothing, whatever credentials they hold.
- While the person has door access but no credential, an **Action needed · Credential gap** banner appears above the credentials.
- The **Active Credentials** icons on the **User Details** card show which credentials the person holds. Point at an icon to see its name.
- The person can enrol their own face in the Sentritec Pass app.
- To give credentials to many users at once, see [Import credentials from a CSV file](#import-credentials-from-a-csv-file).

## Import credentials from a CSV file

Import credentials when many users need a PIN, a keycard or a face photo at the same time, for example after you import the users themselves. Each row of the file names one user and the credentials to give them.

> **Important:** Prerequisites:
> - Every person in the file must already be a user. See [Import users from a CSV file](add-users.html#import-users-from-a-csv-file).
> - Your spreadsheet program must be able to save a file as CSV.

- [credentials_template.csv](files/credentials_template.csv) - The same file as **Download template** in the dialog

1. In the side menu, click **Users**.
   *The Users page opens.*
2. On the **User** tab, click **Import › Import credentials (CSV)**.
   *The Import Credentials dialog opens at Step 1 of 3 — Upload.*

   ![The Import menu open, with Import credentials (CSV) marked](ui/manage-users-and-user-groups/import-credentials-from-a-csv-file/02-import-credentials-menu-item.webp)

3. Click **Download template**.
   *The file credentials_template.csv downloads. It holds the column names and example rows.*
4. In the template, replace the example rows with one row per user, then save the file as CSV.
   Each row names the user by `external_id` or `email`; one of the two is required. Fill in only the columns of the credentials the user gets. One row can give a user more than one credential.

   | Column | Credential | What to enter | Example |
   | --- | --- | --- | --- |
   | `external_id` | — | The user's ID in your HR system or identity provider. If a row has both, `external_id` is used. | `EMP0212` |
   | `email` | — | The user's email address. | `ali.rahman@example.com` |
   | `pin_value` | Pin | 4 to 6 digits. | `482917` |
   | `card_type` | Keycard | One of `mifare-classic`, `mifare-desfire-felica`, `nfc-felica` or `felica`. | `mifare-desfire-felica` |
   | `card_uid` | Keycard | The UID printed on the card, at least 6 characters. Required with `card_type`. | `04A3-B2C1-7F2A` |
   | `face_id` | Face Unlock | The web address of a photo of the user's face, starting with `http://` or `https://`. | `https://example.com/faces/ali.jpg` |

5. Drag the file onto **Drop CSV file here**, or click **Browse files** and select the file.
   *The file's name and size appear in place of the drop area, and **Next** becomes available.*
6. Click **Next**.
   *Step 2 of 3 — Review appears. If every row can be imported, a green banner counts the credentials to import. If some rows cannot be imported, a yellow banner counts them, and the table lists each of those rows with its **Reason**.*
   When some rows cannot be imported, click **Show all rows** to see every row and the credentials it gives.

   ![Step 2 of 3 — Review, with one row that will not be imported because its PIN has 2 digits](ui/manage-users-and-user-groups/import-credentials-from-a-csv-file/06-review-step.webp)

7. Click **Create**.
   *A **Hold tight** message appears for a few seconds. Then Step 3 of 3 — Import shows the result: **Import completed successfully**, or the number of errors with the counts **Imported** and **Skipped**. A message gives the number of credentials added, for example **4 credentials imported**.*
8. Click **Done**.
   *The dialog closes.*

### Troubleshooting

**Some rows were skipped**
- **Cause:** Each skipped row has a problem, listed under **What went wrong** with the number of rows it affects. For example **No user found matching email or external_id**, **pin_value must be 4–6 digits**, **card_uid is too short** or **Duplicate card_uid in file**.
- **Solution:**
  1. Before you click **Done**, click **Download CSV**.
     *The file credentials_import_errors.csv downloads. It holds only the skipped rows. The values to fix are blank, and the `_errors` column gives each reason.*
  2. Fill in the blank values and save the file.
  3. Import the corrected file, starting again from step 2. The `_errors` column is ignored.

**Next stays greyed out after I add the file**
- **Cause:** The file has no data rows, or is not a CSV file. A red message under the drop area gives the reason.
- **Solution:** Add at least one row, save the file as CSV, click the delete icon beside the file name and add the file again.

### Good to know

- Every imported credential works at once. To stop one, deactivate or remove it on the user's details page.
- A row that gives a keycard adds the card to the user's keycards. It does not replace a card the user already holds.
- A row that gives a PIN replaces the user's PIN, if they have one.
- The **Mobile App** cannot be imported. Turn on **Remote Unlock** or **Bluetooth Unlock** on each user's details page.
