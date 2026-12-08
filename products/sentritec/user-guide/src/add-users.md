---
title: Add users
portal: User Admin Portal
section: Managing people
parent: manage-users-and-user-groups
order: 1
summary: Add people one at a time, or many at once from a CSV file.
permission: Users
---

## Add a user

Add a user when a new person needs to get through your doors. In the same dialog you can also:

- put the person in their user groups
- limit their access to a set period
- make them an admin
- email their invitation

> **Important:** Prerequisites:
> - To add the person to a user group, the group must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).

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

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: a required field is empty, the email address is not valid, **End date** is empty or before **Start date**, or **Role** is empty.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**I can't see Assign as admin**
- **Cause:** Your admin role does not allow **Settings › Admins & Roles**, so the **Assign as admin** box is hidden.
- **Solution:** Ask your Full Access Admin to make the person an admin.

### Good to know

- A new user cannot open any door yet. They first need a credential, such as a PIN or a keycard, and membership of a user group that has an access level.
- **Full Access Admin** is listed in **Role** only when you are a Full Access Admin yourself.
- A user whose Status is Not invited can be invited later. See [Send an invitation](look-after-users.html#send-an-invitation).
- Once the person signs in to the Sentritec Pass app, their Status changes from Pending to Active.

## Import users from a CSV file

Import users when you have many people to add at once. Each row of the file becomes one user. In the same import you can also:

- put the users in their user groups
- give them a start and end date
- email their invitations

> **Important:** Prerequisites:
> - Every user group named in the file must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).
> - Your spreadsheet program must be able to save a file as CSV.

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

### Troubleshooting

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

### Good to know

- Every new user has **Door Access** Enabled. The import never makes anyone an admin. To make a person an admin, edit their details after the import.
- A user who receives the invitation has the Status Pending. A user who does not has the Status Not invited, and can be invited later from their row in the list.
- Overwriting adds the file's user groups to the person's groups. It never removes the person from a group they are already in.
- Overwriting does not change a user's credentials.
- The import adds no PIN, keycard or face. To give credentials to many users at once, see [Import credentials from a CSV file](give-users-credentials.html#import-credentials-from-a-csv-file).
