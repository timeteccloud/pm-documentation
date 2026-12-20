---
title: Give Credentials to Many Users
portal: User Admin Portal
section: Users and credentials
parent: give-users-credentials
order: 5
summary: Give many people the same kind of credential in one go, from the user list or from a CSV file.
permission: Users
checked: live
---

When many people need the same kind of credential, give it to them in one go, each with their own PIN, card or photo. There are two ways:

- [From the user list](#give-credentials-to-several-users-at-once): select the people, then fill in a row for each.
- [From a CSV file](#import-credentials-from-a-csv-file): fill in a spreadsheet, then import it.

## Give credentials to several users at once

Give several users one kind of credential in one go, for example a PIN for everyone who started this week.

> **Important:** Prerequisites:
> - The people must already be users. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**, then check the box at the start of each person's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the icon of the credential: **Pin**, **Keycard**, **Face Unlock** or **Mobile App**.
3. Click **Enroll**.
   *A dialog opens, for example **Enroll Pin for 3 users**, with a row for each person.*
4. On each person's row, enter what they get. The row of a person who already has a PIN or keycard shows it. Leave a row blank to skip that person.
   - **Pin:** 4 to 8 digits. To have Sentritec One make up a PIN, click the **Generate random pin** icon on the row, or **Generate all** for every row.
   - **Keycard:** the UID printed on the card, in **Card UID**. Clear the row of each person who keeps their current card: a card that is already assigned is refused.
   - **Face Unlock:** click **Choose photo** and select a photo of the person's face. <!-- guide-style: ok -->
   - **Mobile App:** nothing to enter. Each person completes pairing in the Sentritec Pass app.
5. Click **Create**.

### Troubleshooting

**A message says that some users failed**
- **Cause:** Sentritec One refused those rows, for example because a PIN is already in use or a card is already assigned. The message names the first person and the reason:
  - **Key Card enrolled for 2 users, 1 failed: Ali Rahman: This card number is already assigned to a user in this building**
- **Solution:**
  1. Open the person the message names. Their **Credentials** tab shows what they hold now.
  2. Give the person the credential with another PIN or card. See [Set PINs](pins.html) or [Add and Manage Keycards](keycards.html).
  3. Check the **Credentials** tab of each other person you selected, since the message names only the first.

## Take a credential away from several users

Take one kind of credential away from several users in one go, for example the keycards of a team that has left. Their other credentials keep working.

1. Go to **Users › User**, then check the box at the start of each person's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the icon of the credential: **Pin**, **Keycard**, **Face Unlock** or **Mobile App**.
3. Click **Revoke**.

   > **Warning:** Every selected user loses the credential. Each reader that needs it then turns them away.

4. Click **Revoke** in the dialog.

## Import credentials from a CSV file

Import credentials when many users need a PIN, a keycard or a face photo at once, for example right after you import them.

> **Note:** The Sentritec Pass app cannot be imported: turn it on for each user. See [Turn an unlock method on or off](sentritec-pass-app.html#turn-an-unlock-method-on-or-off).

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

**The dialog shows Import needs email visibility**
- **Cause:** Your admin role cannot see email addresses. The import matches people by email, so it cannot run.
- **Solution:** Ask your Full Access Admin to allow your role to see **Email address**.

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
