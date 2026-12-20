---
title: Add Users
portal: User Admin Portal
section: Users and credentials
parent: manage-users-and-user-groups
order: 1
summary: Add people one at a time, or many at once from a CSV file.
permission: Users
checked: live
---

## Add a user

Add a user when a new person needs to get through your doors. They can access doors once they have a credential, such as a keycard, and a user group with an access level.

> **Important:** Prerequisites:
> - To add the person to a user group, the group must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).

1. Go to **Users › User**, then click **Add User**.

2. In the **Add User** dialog:
   1. Enter the person's **First Name**, **Last Name** and **Email**, for example `Ali`, `Rahman` and `ali.rahman@example.com`.
   2. (Optional) In **User Groups**, select each group the person belongs to, for example **Finance**. Each group you select appears below the field.
   3. (Optional) To give the person access for a set period only, check **Set validity period**. **Start date** is filled in with today; change it to start on a later day. Then enter the last day in **End date**. Access starts and ends at midnight in your organisation's timezone, set in **Settings › General**.
   4. (Optional) To make the person an admin, check **Assign as admin**, then select their **Role**. The message the person gets appears under **Role**. Not sure which role to give? See [See what a role allows](manage-admins-and-roles.html#see-what-a-role-allows).
   5. (Optional) To email the person their invitation to the Sentritec Pass app now, check **Send invitation mailer now**. You can also [send it later](look-after-users.html#send-an-invitation).

   ![The Add User dialog filled in for Ali Rahman, with the Finance group selected](ui/manage-users-and-user-groups/add-a-user/02-add-user-dialog.webp)

3. Click **Create**.
   *The person appears in the user list. If you checked **Send invitation mailer now**, their **Status** changes from **Not invited** to **Pending** once the email is sent.*

**Next:** give the person a credential, such as a keycard. See [Credentials](give-users-credentials.html).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under the field gives the reason, for example:
  - **End date is required when a validity period is set.**
  - **End date cannot be in the past.**
  - **End date must not be before start date.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**The message A user with this email already exists appears**
- **Cause:** Another user already has this email address. The message names that user.
- **Solution:** Click **View existing user** in the message to open that user, or enter a different email address.

**The user is added, but a message says the mobile login could not be set up**
- **Cause:** The person has no Sentritec Pass login yet, most often because another login in your organisation already uses the email. The message gives the reason. No invitation is sent.
- **Solution:**
  1. If another person uses the email, correct **Email**. See [Edit a user](look-after-users.html#edit-a-user).
  2. In the **Edit User** dialog, check **Enable mobile app login**, then click **Save**.
  3. Send the invitation. See [Send an invitation](look-after-users.html#send-an-invitation).

**I can't see User Groups in the dialog**
- **Cause:** Your organisation has no user groups yet.
- **Solution:** Create the group first, then add the person to it. See [Create a user group](manage-user-groups.html#create-a-user-group).

**I can't see Assign as admin**
- **Cause:** Your admin role does not allow editing **Admins** in **Settings**.
- **Solution:** Ask your Full Access Admin to make the person an admin.

**Full Access Admin is not listed in Role**
- **Cause:** Only a Full Access Admin can make someone a Full Access Admin.
- **Solution:** Ask your Full Access Admin to give the person that role.

## Import users from a CSV file

Import users when you have many people to add at once. Each row of the file becomes one user. By default, the import emails nobody, and existing users are left as they are.

> **Important:** Prerequisites:
> - Your admin role must include **Import from CSV**, under **Users**. Otherwise **Import** does not appear.
> - Every user group named in the file must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).
> - Your spreadsheet program must be able to save a file as CSV.

1. Go to **Users › User**, then click **Import › Import users (CSV)**.
   *The Import Users dialog opens at Step 1 of 4 — Upload.*
2. Click **Download template**.
   *The file sentritec_users_template.csv downloads. It holds the column names only.*
3. In the template, add one row per person, then save the file as CSV. The columns are:

   | Column | What to enter | Example |
   | --- | --- | --- |
   | `first_name` | The person's first name. Required. | `Ali` |
   | `last_name` | The person's last name. Required. | `Rahman` |
   | `email` | The person's email address. Required. | `ali.rahman@example.com` |
   | `external_id` | The person's ID in your HR system or identity provider: letters and digits only, 10 characters or fewer. An import cannot change it later. | `EMP2001` |
   | `groups` | User group names, separated by a semicolon. | `All Employees;Finance` |
   | `start_date` | The first day of access, written DD-MM-YYYY. | `01-12-2026` |
   | `end_date` | The last day of access, written DD-MM-YYYY. | `31-05-2027` |

4. Drag the file onto **Drop CSV file here**, or click **Browse files** and select the file.

> **Warning:** With **Overwrite existing users** turned on, a row's `start_date` and `end_date` replace the dates of the user it matches. A blank cell removes that date, so a blank `end_date` means the person's access never ends. An earlier `end_date` shortens that person's access. To keep people's dates, delete the `start_date` and `end_date` columns from the file.

5. Click **Next**.
   *Step 2 of 4 — Configure appears.*
   1. (Optional) To update people who are already users, turn on **Overwrite existing users**. A row matches a user by external ID or email. The file's user groups are added to the person's groups; no group is removed, and credentials do not change.
   2. Under **Send invitation mailer**, select who receives the invitation to the Sentritec Pass app. Unless your role can change **Mobile App**, only **Don't send invitations** can be selected:
      - **Send to all users in the CSV**. People who are already users are invited too. With **Overwrite existing users** off, their details do not change. People who already use the Sentritec Pass app are not invited again, and a person whose door access is off is not invited.
      - **Send to new users only**
      - **Don't send invitations**, which is selected at first. You can [invite people later](look-after-users.html#send-an-invitation).

6. Click **Next**.
   *Step 3 of 4 — Review Rows appears. If some rows cannot be imported, a message says how many, and the list shows each problem with its **Column**, **Value** and **Reason**.*

   ![Step 3 of 4 — Review Rows, with one row not imported because its group Finanse does not exist](ui/manage-users-and-user-groups/import-users-from-a-csv-file/06-review-rows.webp)
7. Click **Create**.
   *Step 4 of 4 — Import shows how many users were imported, and how many failed.*
8. Click **Done**.

**Next:** give the users credentials. See [Import credentials from a CSV file](give-credentials-to-many-users.html#import-credentials-from-a-csv-file).

### Troubleshooting

**Next stays greyed out after I add the file**
- **Cause:** The file is too big. A message under the file gives the reason:
  - **The file must be under 10 MB.**
  - **A bulk import cannot exceed 5,000 rows.**
- **Solution:**
  1. Split the file into smaller files.
  2. Click the **Remove file** icon beside the file name, then add the first smaller file.

**A red message appears when I click Next on Step 2 of 4 — Configure**
- **Cause:** The file cannot be read as an import, for example **Missing required column(s): email.**
- **Solution:**
  1. Click **Back**, then click the **Remove file** icon beside the file name.
  2. Correct the file: keep the column names from the template, and save it as CSV.
  3. Add the corrected file, then click **Next**.

**Some rows were not imported**
- **Cause:** Each of those rows has a problem, named in **Reason**, for example:
  - **Unknown group: 'Finanse'. Groups are never auto-created by import — create it first.**
  - **A user with this email or external ID already exists. Enable overwrite to update them.**
  - **External ID must be alphanumeric, 10 characters or fewer.**
  - **Duplicate email within this file.**
- **Solution:**
  1. On Step 4 of 4 — Import, click **Download CSV**.
     *The file import_errors.csv downloads. It holds only the rows that were not imported. The values to fix are blank, and the `_errors` column gives each reason.*
  2. Fill in the blank values and save the file.
  3. Import the corrected file, starting again from step 1.

**The dialog shows Import needs email visibility**
- **Cause:** Your admin role cannot see email addresses. The import matches people by email, so it cannot run.
- **Solution:** Ask your Full Access Admin to allow your role to see **Email address**.
