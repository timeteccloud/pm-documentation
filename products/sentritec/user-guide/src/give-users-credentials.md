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

A credential is what a person shows at a door: a **Pin**, a **Keycard**, their face (**Face Unlock**) or their phone (**Mobile App**). A person can hold more than one, and a credential opens only the doors their user groups allow. To give credentials to many users at once, see [Import credentials from a CSV file](#import-credentials-from-a-csv-file).

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*

   ![Sarah Chen's details page, with the Credentials tab marked and the Pin, Keycard, Face Unlock and Mobile App rows below it](ui/manage-users-and-user-groups/give-a-user-a-credential/02-credentials-tab.webp)

2. Do one of the following:

   ### Option A: Set a PIN
   1. On the **Pin** row, click the **Set Pin** icon (+).
   2. Enter 4 to 6 digits. To have Sentritec One make up a 6-digit PIN, click the **Generate random Pin** icon instead.

      ![The Set Pin dialog with a 6-digit PIN and the Generate random Pin icon beside it](ui/manage-users-and-user-groups/give-a-user-a-credential/03-set-pin-dialog.webp)

   3. Click **Save**.
      *The PIN's digits appear on the **Pin** row.*

   ### Option B: Add a keycard
   1. On the **Keycard** row, click the **Add new card** icon (+).
      *The Add new keycard dialog opens.*
   2. In **Card UID**, enter the UID printed on the card, at least 6 characters. To read the UID from the card instead, click the **Scan card** icon.

      ![The Add new keycard dialog with a card UID in Card UID and the Scan card icon at the right of the field](ui/manage-users-and-user-groups/give-a-user-a-credential/03-add-new-keycard-dialog.webp)

   3. Click **Create**.
      *The card appears under the **Keycard** row, with the status Active.*

   ### Option C: Upload a face photo
   The person can also enrol their own face in the Sentritec Pass app.
   1. On the **Face Unlock** row, click **Upload photo**.
      *The Upload Photos dialog opens.*

      ![The Upload Photos dialog: the drop area with browse, and Import from URL with Upload below it](ui/manage-users-and-user-groups/give-a-user-a-credential/03-upload-photos-dialog.webp)

   2. Add a photo of the person's face, as a PNG, JPG, JPEG or WEBP file of 5 MB or less, in one of two ways:
      - Drag the photo onto the dialog, or click **browse** and select the photo.
      - Enter the photo's web address in **Import from URL**, then click **Upload**.
   3. When the progress bar reaches 100%, click **Import**.
      *The photo appears on the **Face Unlock** row.*

   ### Option D: Let the person unlock with the Sentritec Pass app
   1. Under **Mobile App**, turn on **Remote Unlock**, **Bluetooth Unlock** or both.
      - **Remote Unlock** lets the person unlock a door from the Sentritec Pass app.
      - **Bluetooth Unlock** lets the person's phone unlock nearby doors automatically.
   2. If the person does not have the Sentritec Pass app yet, click **Send invitation**, then click **Send**.
      *The person is emailed a link to download the Sentritec Pass app.*

## Import credentials from a CSV file

Import credentials when many users need a PIN, a keycard or a face photo at once, for example right after you import them. Each row of the file names one user and the credentials to give them. The Sentritec Pass app cannot be imported: turn it on for each user, as in [Option D](#option-d-let-the-person-unlock-with-the-sentritec-pass-app).

> **Important:** Prerequisites:
> - Every person in the file must already be a user. See [Import users from a CSV file](add-users.html#import-users-from-a-csv-file).
> - Your spreadsheet program must be able to save a file as CSV.

- [credentials_template.csv](files/credentials_template.csv) - The same file as **Download template** in the dialog

1. Go to **Users › User**, then click **Import › Import credentials (CSV)**.
   *The Import Credentials dialog opens at Step 1 of 3 — Upload.*

   ![The Import menu open, with Import credentials (CSV) marked](ui/manage-users-and-user-groups/import-credentials-from-a-csv-file/02-import-credentials-menu-item.webp)

2. Click **Download template**.
   *The file credentials_template.csv downloads, with the column names and example rows.*
3. In the template, replace the example rows with one row per user, then save the file as CSV.
   Each row names the user by `external_id` or `email`; one of the two is required. Fill in only the columns of the credentials the user gets.

   | Column | Credential | What to enter | Example |
   | --- | --- | --- | --- |
   | `external_id` | — | The user's ID in your HR system or identity provider. If a row has both, `external_id` is used. | `EMP0212` |
   | `email` | — | The user's email address. | `ali.rahman@example.com` |
   | `pin_value` | Pin | 4 to 6 digits. Replaces the user's PIN, if they have one. | `482917` |
   | `card_type` | Keycard | One of `mifare-classic`, `mifare-desfire-felica`, `nfc-felica` or `felica`. | `mifare-desfire-felica` |
   | `card_uid` | Keycard | The UID printed on the card, at least 6 characters. Required with `card_type`. The card is added; the user's other cards stay. | `04A3-B2C1-7F2A` |
   | `face_id` | Face Unlock | The web address of a photo of the user's face, starting with `http://` or `https://`. | `https://example.com/faces/ali.jpg` |

4. Drag the file onto **Drop CSV file here**, or click **Browse files** and select the file.
   *The file's name and size appear in place of the drop area, and **Next** becomes available.*
5. Click **Next**.
   *Step 2 of 3 — Review appears. It lists any rows that cannot be imported, each with its **Reason**.*

   ![Step 2 of 3 — Review, with one row that will not be imported because its PIN has 2 digits](ui/manage-users-and-user-groups/import-credentials-from-a-csv-file/06-review-step.webp)

6. Click **Create**.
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
     *The file credentials_import_errors.csv downloads. It holds only the skipped rows. The values to fix are blank, and the `_errors` column gives each reason.*
  2. Fill in the blank values and save the file.
  3. Import the corrected file, starting again from step 1. The `_errors` column is ignored.

**Next stays greyed out after I add the file**
- **Cause:** The file has no data rows, or is not a CSV file. A red message under the drop area gives the reason.
- **Solution:**
  1. Add at least one row and save the file as CSV.
  2. Click the delete icon beside the file name, then add the file again.
