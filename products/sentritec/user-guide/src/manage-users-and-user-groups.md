---
title: Manage users and user groups
portal: User Admin Portal
section: Managing people
order: 1
summary: Add people to Sentritec One, give them credentials, keep their details up to date and organise them into user groups.
---

Everyone who opens your doors is a user. Users get door access through user groups. Each group has access levels, and its members can open the doors those access levels cover.

This guide covers every task on the Users page, in the order you usually need them. To open the page, click **Users** in the side menu. The page has two tabs: **User** for people and **Group** for user groups.

## Before you begin

- You need an admin role that includes permission on **Users**. If you are not sure, ask your Full Access Admin.

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Add users

### Add a user

Add a user when a new person needs to get through your doors. In the same dialog you can also:

- put the person in their user groups
- limit their access to a set period
- make them an admin
- email their invitation

> **Important:** Before you begin:
> - To add the person to a user group, the group must already exist. See [Create a user group](#create-a-user-group).

1. In the side menu, click **Users**.
   *The Users page opens.*

   ![The side menu, with the Users icon marked](ui/manage-users-and-user-groups/add-a-user/01-users-in-side-menu.webp)

2. Click the **User** tab.
   *The list of users appears.*
3. Click **Add User**, at the top right of the list.
   *The Add User dialog opens.*
4. In **First Name**, enter the person's first name, for example `Ali`.
5. In **Last Name**, enter the person's last name, for example `Rahman`.
6. In **Email**, enter the person's email address, for example `ali.rahman@example.com`.
   **First Name**, **Last Name** and **Email** are required. A required field left empty is outlined in red when you click **Create**.
7. (Optional) In **User Groups**, select each group the person belongs to, for example **Finance**.
   *Each group you select appears in the field. You can select more than one.*
8. (Optional) To give the person access for a set period only, check **Set validity period**.
   *The **Start date** and **End date** fields appear. **Start date** shows today's date.*
   1. In **End date**, enter the last day the person has access. **End date** is required once the box is checked.
   2. (Optional) To start access on a later day, enter that day in **Start date**. **Start date** cannot be changed after the user is created.

   ![The Add User dialog filled in for Ali Rahman in Finance, with Set validity period checked and the Start date and End date fields marked](ui/manage-users-and-user-groups/add-a-user/08-set-validity-period.webp)

9. (Optional) To let the person sign in to Sentritec One as an admin, check **Assign as admin**.
   *The **Role** field appears.*
   1. In **Role**, select the admin role the person holds, for example **Front Desk Admin**. **Role** is required once the box is checked.
10. (Optional) To email the person their invitation now, check **Send invitation mailer now**.
    The box is unchecked by default. Leave it unchecked to send the invitation later.
11. Click **Create**.
    *The dialog closes and the message **Ali Rahman added** appears. Ali appears at the top of the list, with **Door Access** Enabled, **App Access** Disabled and **Status** Not invited.*

The message and **Status** depend on the boxes you checked:

| You checked | The message reads | Status |
| --- | --- | --- |
| No box | **Ali Rahman added** | Not invited |
| **Send invitation mailer now** | **Ali Rahman added — invitation sent** | Pending |
| **Assign as admin** | **Ali Rahman added as Front Desk Admin and notified by email, in the Sentritec Pass app and in Sentritec One** | Not invited |

The admin notice tells the person about their admin role. It is not the Sentritec Pass invitation, so **Status** stays Not invited until you send the invitation.

#### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: a required field is empty, the email address is not valid, **End date** is empty or before **Start date**, or **Role** is empty.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**I can't see Assign as admin**
- **Cause:** Your admin role does not allow **Settings › Admins & Roles**, so the **Assign as admin** box is hidden.
- **Solution:** Ask your Full Access Admin to make the person an admin.

#### Good to know

- A new user cannot open any door yet. They first need a credential, such as a PIN or a keycard, and membership of a user group that has an access level.
- **Full Access Admin** is listed in **Role** only when you are a Full Access Admin yourself.
- A user whose Status is Not invited can be invited later. See [Send an invitation](#send-an-invitation).
- Once the person signs in to the Sentritec Pass app, their Status changes from Pending to Active.

### Import users from a CSV file

Import users when you have many people to add at once. Each row of the file becomes one user. In the same import you can also:

- put the users in their user groups
- give them a start and end date
- email their invitations

> **Important:** Before you begin:
> - Every user group named in the file must already exist. See [Create a user group](#create-a-user-group).
> - You need a spreadsheet program that can save a file as CSV.

- [users_template.csv](files/users_template.csv) - The same file as **Download template** in the dialog

1. In the side menu, click **Users**.
   *The Users page opens.*
2. On the **User** tab, click **Import › Import users (CSV)**.
   *The Import Users dialog opens at Step 1 of 3 — Upload.*

   ![The Import menu open, with Import users (CSV) marked](ui/manage-users-and-user-groups/import-users-from-a-csv-file/02-import-users-menu-item.webp)

3. Click **Download template**.
   *The file users_template.csv downloads. It holds the column names and three example rows.*
4. In the template, replace the example rows with one row per person, then save the file as CSV.
   `first_name`, `last_name` and `email` are required in every row. The columns are:

   | Column | What to enter | Example |
   | --- | --- | --- |
   | `first_name` | The person's first name. Required. | `Ali` |
   | `last_name` | The person's last name. Required. | `Rahman` |
   | `email` | The person's email address. Required. | `ali.rahman@example.com` |
   | `external_id` | The person's ID in your HR system or identity provider. | `EMP-2001` |
   | `groups` | User group names, separated by a semicolon. | `All Employees;Finance` |
   | `start_date` | The first day of access, written DD-MM-YYYY. | `01-12-2026` |
   | `end_date` | The last day of access, written DD-MM-YYYY. | `31-05-2027` |

5. Drag the file onto **Drop CSV file here**, or click **Browse files** and select the file.
   *The file's name and size appear in place of the drop area, and **Next** becomes available.*
6. Click **Next**.
   *Step 2 of 3 — Configure appears.*
   1. (Optional) To update people who are already users, turn on **Overwrite existing users**. It is off by default. New users are created either way.
   2. Under **Send invitation mailer**, select who receives the invitation email. **Send to new users only** is selected by default.

   | Option | Who receives the invitation |
   | --- | --- |
   | **Send to all users in the CSV** | Every person in the file, new or existing |
   | **Send to new users only** | Only the people the import creates |
   | **Don't send invitations** | Nobody. You can invite each person later from the User list. |

   ![Step 2 of 3 — Configure, with the Overwrite existing users switch marked](ui/manage-users-and-user-groups/import-users-from-a-csv-file/06-configure-step.webp)

7. Click **Next**.
   *Step 3 of 3 — Review appears. If every row can be imported, a green banner counts the users to import. If some rows cannot be imported, a yellow banner counts them, and the table lists each of those rows with its **Reason**.*
   When some rows cannot be imported, click **Show all rows** to see every row. A row that updates an existing user shows **Update** in its **Status** column.

   ![Step 3 of 3 — Review, with two rows that will not be imported and their reasons](ui/manage-users-and-user-groups/import-users-from-a-csv-file/07-review-step.webp)

8. Click **Create**.
   *The dialog closes and an Importing message appears for a few seconds. Then the **Import complete** dialog shows how many users were imported, updated and not imported, and whether the invitation emails were sent. The new users appear in the User list.*

> **Warning:** With **Overwrite existing users** turned on, a row's `start_date` and `end_date` replace the dates of the user it matches. An earlier `end_date` shortens that person's access.

#### Troubleshooting

**Next stays greyed out after I add the file**
- **Cause:** The file cannot be used. A red message under the drop area gives the reason: **Missing required columns**, **No data rows found in file.** or **Could not read the file. Make sure it is a valid CSV.**
- **Solution:**
  1. Correct the file: keep the column names from the template, add at least one row and save the file as CSV.
  2. Click the delete icon beside the file name, then add the corrected file.

**Some rows were not imported**
- **Cause:** Each of those rows has a problem the Review step names in **Reason**, for example **Unknown group: Finanse**, **Duplicate email in file** or **start_date must be DD-MM-YYYY**. A row for a person who is already a user shows **Email already exists** when **Overwrite existing users** is off.
- **Solution:**
  1. In the **Import complete** dialog, click **Download CSV**.
     *The file users_import_errors.csv downloads. It holds only the rows that were not imported. The values to fix are blank, and the `_errors` column gives each reason.*
  2. Fill in the blank values and save the file.
  3. Import the corrected file, starting again from step 2.

#### Good to know

- Every new user has **Door Access** Enabled. The import never makes anyone an admin. To make a person an admin, edit their details after the import.
- A user who receives the invitation has the Status Pending. A user who does not has the Status Not invited, and can be invited later from their row in the list.
- Overwriting adds the file's user groups to the person's groups. It never removes the person from a group they are already in.
- Overwriting does not change a user's credentials.
- The import adds no PIN, keycard or face. To give credentials to many users at once, see [Import credentials from a CSV file](#import-credentials-from-a-csv-file).

## Give users credentials

### Give a user a credential

A credential is what a person shows at a door: a **Pin**, a **Keycard**, their face (**Face Unlock**) or their phone (**Mobile App**). Give a user a credential from their details page. A person can hold more than one credential, including more than one keycard.

> **Important:** Before you begin:
> - The person must already be a user. See [Add a user](#add-a-user).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. On the **User** tab, click the person's name.
   *The person's details page opens on the **Credentials** tab. The tab shows the number of credentials the person holds, for example **Credentials (0)**.*

   ![Sarah Chen's details page, with the Credentials tab marked and the Pin, Keycard, Face Unlock and Mobile App rows below it](ui/manage-users-and-user-groups/give-a-user-a-credential/02-credentials-tab.webp)

3. Do one of the following:

   #### Option A: Set a PIN
   1. On the **Pin** row, click the **Set Pin** icon (+).
      *The Set Pin dialog opens.*
   2. Enter 4 to 6 digits. To have Sentritec One make up a 6-digit PIN, click the **Generate random Pin** icon instead.

      ![The Set Pin dialog with a 6-digit PIN and the Generate random Pin icon beside it](ui/manage-users-and-user-groups/give-a-user-a-credential/03-set-pin-dialog.webp)

   3. Click **Save**. **Save** is available once you have entered at least 4 digits.
      *The message **Pin saved** appears, and the PIN's digits appear on the **Pin** row.*

   #### Option B: Add a keycard
   1. On the **Keycard** row, click the **Add new card** icon (+).
      *The Add new keycard dialog opens.*
   2. In **Card UID**, enter the UID printed on the card, at least 6 characters. To read the UID from the card instead, click the **Scan card** icon.

      ![The Add new keycard dialog with a card UID in Card UID and the Scan card icon at the right of the field](ui/manage-users-and-user-groups/give-a-user-a-credential/03-add-new-keycard-dialog.webp)

   3. Click **Create**.
      *The message **Card added** appears. The card appears under the **Keycard** row, with its UID and the status Active.*

   #### Option C: Upload a face photo
   1. On the **Face Unlock** row, click **Upload photo**.
      *The Upload Photos dialog opens.*

      ![The Upload Photos dialog: the drop area with browse, and Import from URL with Upload below it](ui/manage-users-and-user-groups/give-a-user-a-credential/03-upload-photos-dialog.webp)

   2. Add a photo of the person's face. The photo must be a PNG, JPG, JPEG or WEBP file of 5 MB or less. Add it in one of two ways:
      - Drag the photo onto the dialog, or click **browse** and select the photo.
      - Enter the photo's web address in **Import from URL**, then click **Upload**.

      *The photo appears below the drop area, with a progress bar.*
   3. When the progress bar reaches 100%, click **Import**.
      *The message **Face photo uploaded** appears, and the photo appears on the **Face Unlock** row.*

   #### Option D: Let the person unlock with the Sentritec Pass app
   1. Under **Mobile App**, turn on **Remote Unlock**, **Bluetooth Unlock** or both.
      - **Remote Unlock** lets the person unlock a door from the Sentritec Pass app.
      - **Bluetooth Unlock** lets the person's phone unlock nearby doors automatically.
   2. If the person does not have the Sentritec Pass app yet, click **Send invitation**.
      *The Send invitation? dialog opens.*
   3. Click **Send**.
      *The message **Invitation sent to** appears, followed by the person's email address. The invitation emails the person a link to download the Sentritec Pass app.*

#### Good to know

- A credential opens only the doors that the person's user groups and their access levels allow. A person in no user group opens nothing, whatever credentials they hold.
- While the person has door access but no credential, an **Action needed · Credential gap** banner appears above the credentials.
- The **Active Credentials** icons on the **User Details** card show which credentials the person holds. Point at an icon to see its name.
- The person can enrol their own face in the Sentritec Pass app.
- To give credentials to many users at once, see [Import credentials from a CSV file](#import-credentials-from-a-csv-file).

### Import credentials from a CSV file

Import credentials when many users need a PIN, a keycard or a face photo at the same time, for example after you import the users themselves. Each row of the file names one user and the credentials to give them.

> **Important:** Before you begin:
> - Every person in the file must already be a user. See [Import users from a CSV file](#import-users-from-a-csv-file).
> - You need a spreadsheet program that can save a file as CSV.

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

#### Troubleshooting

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

#### Good to know

- Every imported credential works at once. To stop one, deactivate or remove it on the user's details page.
- A row that gives a keycard adds the card to the user's keycards. It does not replace a card the user already holds.
- A row that gives a PIN replaces the user's PIN, if they have one.
- The **Mobile App** cannot be imported. Turn on **Remote Unlock** or **Bluetooth Unlock** on each user's details page.

## Look after users

### Find a user

Find a user when you need to check or change one person's access. The User list filters by name, email, role, status and more, and each name opens that person's details page.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
   *The list of users appears, 10 to a page.*
3. In the box under the **User** column heading, enter part of the person's name or email, for example `Ali`.
   *The list shows only the users whose name or email contains what you entered.*

   ![Ali entered in the box under the User heading, with Ali Rahman the only row left](ui/manage-users-and-user-groups/find-a-user/03-filter-by-name.webp)

4. (Optional) To narrow the list further, click the box under another column heading and check each value to show, for example **Not invited** under **Status**.
   *The list shows only the rows that match every filter you set. You can check more than one value in a box.*

   | Column | Values you can check |
   | --- | --- |
   | **Role** | Admin, Normal User |
   | **Source** | SCIM, Manual |
   | **Credentials** | Has credential gap, No gaps |
   | **Door Access** | Enabled, Disabled |
   | **App Access** | Enabled, Disabled |
   | **Status** | Not invited, Pending, Active, Inactive |

5. Click the person's name.
   *The person's details page opens on the **Credentials** tab. The **User Details** card on the left shows their email, role, the date they joined, their user groups and the **Door Access** switch.*

#### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no user matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the person's name again.

#### Good to know

- To sort the list, click a column heading. Click it again to reverse the order, and a third time to stop sorting.
- The **Reset sorting** icon, beside **Clear filters**, puts the list back in its first order.
- To return to the list from a details page, click the back arrow beside the person's name.

### Send an invitation

The invitation email lets a person download the Sentritec Pass app and sign in with their email address. Send it to one person or to several people at once.

> **Important:** Before you begin:
> - The person must already be in the User list. See [Add a user](#add-a-user).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
   *The list of users appears.*
3. Do one of the following:

   #### Option A: Invite one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
      *The list shows only the users whose name or email matches.*
   2. On the person's row, click the **Send invitation** icon, at the right end of the row.
      *The Send invitation? dialog opens and shows the email address the invitation goes to.*

      ![Ali Rahman's row, with the Send invitation icon marked](ui/manage-users-and-user-groups/send-an-invitation/03-send-invitation-icon.webp)

   3. Click **Send**.
      *The message **Invitation sent to Ali Rahman** appears. Ali's **Status** changes from Not invited to Pending: he has the invitation but has not signed in to the Sentritec Pass app yet.*

   #### Option B: Invite several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Send invitation** icon.
      *The Send 3 invitations? dialog opens, with the number of rows you selected.*

      ![Ali Rahman, Sarah Chen and Rohan Kumar checked, with the Send invitation icon marked in the bar above the list](ui/manage-users-and-user-groups/send-an-invitation/03-bulk-send-invitation-icon.webp)

   3. Click **Send**.
      *The message **3 invitations sent** appears. Each person whose Status was Not invited changes to Pending.*

   #### Option C: Invite one person from their details page
   1. Click the person's name.
      *The person's details page opens on the **Credentials** tab.*
   2. In the **Mobile App** section, click **Send invitation**.
      *The Send invitation? dialog opens.*

      ![Adam Yusof's details page, with Send invitation marked in the Mobile App section](ui/manage-users-and-user-groups/send-an-invitation/03-details-send-invitation.webp)

   3. Click **Send**.
      *The message **Invitation sent to** appears, followed by the person's email address.*

#### Good to know

- If the person was invited before, the row icon reads **Resend invitation** and the dialog button reads **Resend**. The message then reads **Invitation resent to Ali Rahman**.
- Once the person signs in to the Sentritec Pass app, their Status changes from Pending to Active.
- The invitation affects the Sentritec Pass app only. The person's door access and other credentials do not change.

### Edit a user

Edit a user when a person's details change, when they move to another team, or when they must stop opening doors for a while. Every change is made on the person's details page.

> **Important:** Before you begin:
> - The user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Change their details there.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. On the **User** tab, click the person's name. To find the person, see [Find a user](#find-a-user).
   *The person's details page opens.*
3. Do one of the following:

   #### Option A: Change details, groups or validity
   1. On the **User Details** card, click the **Edit** icon (the pencil).
      *The Edit User dialog opens, filled in with the person's current details.*

      ![Adam Yusof's User Details card, with the Edit icon marked](ui/manage-users-and-user-groups/edit-a-user/03-edit-icon.webp)

   2. Change **First Name**, **Last Name** or **Email** as needed. All three are required. A required field left empty is outlined in red when you click **Save**.

      ![The Edit User dialog for Adam Yusof, filled in with his name, email and user groups](ui/manage-users-and-user-groups/edit-a-user/03-edit-user-dialog.webp)

   3. (Optional) In **User Groups**, select each group to add the person to. To take the person out of a group, click the **x** on the group's name.
   4. (Optional) To end the person's access on a set day, check **Set validity period**, then enter the last day in **End date**.
      *The **Start date** shows the day the person joined, greyed out. **Start date** cannot be changed after the user is created.*
      If the person already has a validity period, the dialog shows **Validity period** in place of the checkbox, with the period's **Start date** greyed out. You can change only **End date**, to extend or shorten the period.
   5. (Optional) To make the person an admin, check **Assign as admin** and select their role in **Role**. To change an admin's role, select another role.
   6. Click **Save**.
      *The dialog closes and the message **User details updated** appears. The **User Details** card shows the new details.*

   > **Warning:** Unchecking **Assign as admin** for an admin removes their admin role. The person can no longer sign in to Sentritec One.

   If you unchecked **Assign as admin** for an admin, the Remove admin role? dialog opens when you click **Save**. Click **Remove**.
   *The dialog closes and the person's admin role is removed.*

   #### Option B: Turn door access off or on
   1. On the **User Details** card, turn off **Door Access**.
      *The Disable door access? dialog opens.*
   2. Click **Disable**.
      *The message **Door access disabled** appears. Under the person's name, Enabled changes to Disabled. The person can no longer unlock any door with any credential.*

   > **Warning:** Turning off **Door Access** stops the person at every door straight away, whatever their user groups allow.

   To restore door access, turn on **Door Access**. No dialog opens, and the message **Door access enabled** appears.

#### Troubleshooting

**I click Save and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: a name is empty, the email address is not valid, **End date** is empty or before **Start date**, or **Role** is empty.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Save** again.

**I can't see the Edit icon**
- **Cause:** The user's **Source** is SCIM. The details page shows a **SCIM** badge beside the name, and the user's details come from your identity provider.
- **Solution:** Change the user's details in your identity provider.

**I can't see Assign as admin**
- **Cause:** Your admin role does not allow **Settings › Admins & Roles**, or the person is a **Full Access Admin** and you are not one.
- **Solution:** Ask your Full Access Admin to give, change or remove the person's admin role.

#### Good to know

- When you give, change or remove an admin role, the message reads **User details updated — Ali Rahman notified by email, in the Sentritec Pass app and in Sentritec One**.
- A validity period cannot be removed in the Edit User dialog once it is saved.
- To add several users to a group, or turn door access off or on for several users at once, check their rows in the User list and use the icons in the bar above the list.
- The person's app access is set on the **Credentials** tab, in the **Mobile App** section.

### Delete users

Delete a user when a person leaves your organisation and will not come back. You can delete one person or several people at once.

> **Warning:** Deleting a user cannot be undone. The person loses access to every door at once, and their record leaves the User list. To stop a person's access for a while instead, turn off their door access: see [Edit a user](#edit-a-user).

> **Important:** Before you begin:
> - The user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Remove them there.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
   *The list of users appears.*
3. Do one of the following:

   #### Option A: Delete one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
      *The list shows only the users whose name or email matches.*
   2. On the person's row, click the **Delete user** icon (the bin), at the right end of the row.
      *The Delete user? dialog opens and names the person.*

      ![Ali Rahman's row, with the Delete user icon marked](ui/manage-users-and-user-groups/delete-users/03-delete-user-icon.webp)

   3. Click **Delete**.
      *The message **Ali Rahman deleted** appears, and Ali's row leaves the list.*

   #### Option B: Delete several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Delete users** icon (the bin).
      *The Delete 3 users? dialog opens, with the number of rows you selected.*

      ![Ali Rahman, Sarah Chen and Rohan Kumar checked, with the Delete users icon marked in the bar above the list](ui/manage-users-and-user-groups/delete-users/03-bulk-delete-users-icon.webp)

   3. Click **Delete**.
      *The message **3 users deleted** appears, and the rows leave the list.*

   #### Option C: Delete one person from their details page
   1. Click the person's name.
      *The person's details page opens.*
   2. On the **User Details** card, click the **Delete user** icon (the bin).
      *The Delete user? dialog opens.*

      ![Adam Yusof's User Details card, with the Delete user icon marked](ui/manage-users-and-user-groups/delete-users/03-details-delete-user-icon.webp)

   3. Click **Delete**.
      *The User list opens with the message **Ali Rahman deleted**.*

#### Troubleshooting

**I can't see the Delete user icon on a row**
- **Cause:** The user's **Source** is SCIM. Your identity provider manages the user, so the row has no delete icon.
- **Solution:** Remove the user in your identity provider.

**The dialog counts fewer users than I checked**
- **Cause:** Some of the rows you selected are SCIM users. They are left out, and the dialog says how many.
- **Solution:** Click **Delete** to delete the others. Remove the SCIM users in your identity provider.

#### Good to know

- If every row you selected is a SCIM user, no dialog opens and the message **These users are managed by SCIM and can't be deleted** appears.

## Manage user groups

### Create a user group

A user group is a list of people and the access levels they share. Every member can open the doors that the group's access levels cover.

> **Important:** Before you begin:
> - You need at least one user, because a group needs at least one member. See [Add a user](#add-a-user).

1. In the side menu, click **Users**.
   *The Users page opens on the User tab.*
2. Click the **Group** tab, then click **New Group**.
   *The New Group dialog opens.*
3. In **Name**, enter a name for the group, for example `Finance Team`.
4. Under **Users**, check each person you want in the group.
   To find someone, enter their name or email in **Search by name or email…**. To add every person in the list, check **Select all**.
5. Under **Assign Access Levels**, check each access level the group needs.
   Click the arrow beside an access level to see its doors.

   ![The New Group dialog: Name and Users on the left, Assign Access Levels on the right](ui/manage-users-and-user-groups/create-a-user-group/03-new-group-dialog.webp)

6. Click **Create**.
   *The group appears at the top of the Group list, and the message **Group "Finance Team" created** appears.*

> **Note:** **Name** and **Users** are required. If one is missing, it is outlined in red and the group is not created.

> **Note:** You can leave **Assign Access Levels** empty and add access levels later. Until then, the group opens no doors.

### Add users to a group

Add users to a group when people who already exist in Sentritec One need the doors a group opens. Add several people to several groups at once from the User list, or one person from their details page.

> **Important:** Before you begin:
> - The people must already be users, and the groups must already exist. See [Add a user](#add-a-user) and [Create a user group](#create-a-user-group).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
3. Do one of the following:

   #### Option A: Add several users at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Assign to group** icon.
      *The Assign to group dialog opens.*

      ![Three users checked, with the Assign to group icon marked in the bar above the list](ui/manage-users-and-user-groups/add-users-to-a-group/03-assign-to-group-icon.webp)

   3. Check each group to add the people to, for example **IT** and **Executive**.
      To find a group, enter its name in **Search groups…**. **Create** is greyed out until you check at least one group.

      ![The Assign to group dialog for 3 users, with IT and Executive checked](ui/manage-users-and-user-groups/add-users-to-a-group/03-assign-to-group-dialog.webp)

   4. Click **Create**.
      *The dialog closes and the message **3 users added to 2 groups** appears.*

   #### Option B: Add one user from their details page
   1. Click the person's name in the list.
      *The person's details page opens.*
   2. On the **User Details** card, click the **Edit** icon (the pencil).
      *The Edit User dialog opens.*
   3. In **User Groups**, select each group to add the person to.
      *Each group you select appears in the field.*
   4. Click **Save**.
      *The dialog closes and the message **User details updated** appears. The new groups appear under **User Groups** on the card.*

#### Good to know

- Adding a person to a group they are already in changes nothing.
- A person managed by SCIM has no **Edit** icon on their details page. Use Option A to add them to a group.
- Adding a person to a group does not remove them from their other groups.

### Edit a user group

Edit a user group when people join or leave a team, or when the team needs different doors. Every change to the access levels applies to every member of the group.

> **Important:** Before you begin:
> - The group must already exist. See [Create a user group](#create-a-user-group).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **Group** tab.
3. On the group's row, click the **Edit group members** icon (the pencil).
   *The Edit Group dialog opens. Under the title, it shows how many members the group has.*
   Another way: click the group's name, then click the **Edit group** icon (the pencil) on the **Group Details** card.

   ![The Group list, with the Edit group members icon marked on the IT row](ui/manage-users-and-user-groups/edit-a-user-group/03-edit-group-icon.webp)

4. (Optional) In **Group name**, enter the new name.
5. (Optional) To add people, check each one under **Available**, then click the right arrow between the two lists.
   *The people move to **Members**. Under the title, the number of members goes up, followed by the number added but not saved yet, for example **(+1 pending)**.*

   ![The Edit Group dialog for IT, with Sarah Chen checked under Available and the right arrow marked](ui/manage-users-and-user-groups/edit-a-user-group/05-edit-group-dialog.webp)

6. (Optional) To remove people, check each one under **Members**, then click the left arrow between the two lists.
   *The people move back to **Available**.*
   To find someone in either list, enter their name or email in **Search name or email...** above the list.
7. (Optional) Under **Assign Access Levels**, check each access level the group needs, and uncheck each one it no longer needs.
   Click the arrow beside an access level to see its doors.
8. Click **Save**.
   *The dialog closes and a message names the group and what changed, for example **IT: 1 added, access updated**.*

> **Note:** **Save** is greyed out until you change something. **Group name** is required; if it is empty when you click **Save**, it is outlined in red and nothing is saved.

> **Warning:** A person you remove from the group can no longer open the doors the group gave them, unless another of their groups also opens those doors.

#### Good to know

- For a group whose **Source** is **SCIM**, the name and the members come from your identity provider. The dialog shows them but you cannot change them; you can still change **Assign Access Levels**.

### Import groups from SCIM

Import a group from SCIM when your organisation already keeps the team in its identity provider. The group's name and members come from the identity provider; you give the group its access levels in Sentritec One.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **Group** tab.
3. Click the arrow beside **New Group**.
   *A menu opens below the button.*
4. Click **Import SCIM Group**.
   *The Import SCIM group dialog opens. Under **Discovered SCIM groups**, it lists the groups in your identity provider that are not yet imported, with each group's number of members.*

   ![The menu under the New Group arrow, with Import SCIM Group marked](ui/manage-users-and-user-groups/import-groups-from-scim/04-import-scim-group-menu.webp)

5. Under **Discovered SCIM groups**, check each group to import, for example **Customer Success**.
   To find a group, enter its name in **Search by name…**. To import every group in the list, check **Select all**. **Create** is greyed out until you check at least one group.
6. (Optional) Under **Assign Access Levels**, check each access level the groups need, for example **Lobby & Reception**.
   Click the arrow beside an access level to see its doors. To make a new access level without leaving the dialog, click **Add** beside **Assign Access Levels**.

   ![The Import SCIM group dialog, with Customer Success checked under Discovered SCIM groups and Lobby & Reception checked under Assign Access Levels](ui/manage-users-and-user-groups/import-groups-from-scim/06-import-scim-group-dialog.webp)

7. Click **Create**.
   *The dialog closes and the message **Imported "Customer Success" from SCIM** appears. The group appears at the top of the Group list, with **Source** SCIM.*
   When you import more than one group, the message gives the number, for example **Imported 2 SCIM groups**.

> **Note:** Each group you check becomes its own group in Sentritec One, and every one of them gets the access levels you checked. To give the groups different access levels, edit each group after the import.

#### Good to know

- You cannot rename an imported group or change its members in Sentritec One. Change them in your identity provider.

### Delete a user group

Delete a user group when the team it stands for no longer exists, for example a project that has ended.

> **Important:** Before you begin:
> - The group's **Source** must be **Manual**. A group whose **Source** is **SCIM** cannot be deleted in Sentritec One. Delete it in your identity provider.

> **Note:** Deleting a group does not delete its members.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **Group** tab.
3. On the group's row, click the **More actions** icon (the three dots), for example on **Project Phoenix**.
   *A menu opens.*
4. Click **Delete group**.
   *The Delete 1 group? dialog opens.*

   ![The Project Phoenix row menu, with Delete group marked](ui/manage-users-and-user-groups/delete-a-user-group/04-delete-group-menu.webp)

5. Click **Delete**.
   *The dialog closes and the message **1 group deleted** appears. The group is no longer in the Group list.*

#### Delete several groups at once

1. On the **Group** tab, check the box at the start of each group's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the bin icon. When you point at the bin icon, its name appears with the number of groups, for example **Delete 2 groups**.
   *The Delete 2 groups? dialog opens, with the number of groups you selected.*
3. Click **Delete**.
   *The message gives the number of groups deleted, for example **2 groups deleted**.*

#### Troubleshooting

**I can't see More actions on the group's row**
- **Cause:** The group's **Source** is **SCIM**. The group belongs to your identity provider, so Sentritec One shows no delete option for it.
- **Solution:** Delete the group in your identity provider.

**Fewer groups were deleted than I checked**
- **Cause:** Some of the rows you selected have **Source** SCIM. Sentritec One leaves them out of the delete. If every row you selected has **Source** SCIM, nothing is deleted and the message **These groups are managed by SCIM — delete them in your identity provider** appears.
- **Solution:** Delete those groups in your identity provider.
