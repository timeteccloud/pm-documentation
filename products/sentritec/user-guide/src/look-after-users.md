---
title: Edit and Delete Users
portal: User Admin Portal
section: Users and credentials
parent: manage-users-and-user-groups
order: 2
summary: Find a user, invite them to the Sentritec Pass app, change their details, export the list or delete them.
permission: Users
checked: live
---

## Find a user

Find a user when you need to check or change one person's access.

1. Go to **Users › User**.
2. In the box under the **User** column heading, enter part of the person's name or email, for example `Ali`.
3. (Optional) To narrow the list further, select a value in the box under another column heading, for example **Not invited** under **Status**.

   | Column | Values you can select |
   | --- | --- |
   | **Role** | Access User, Admin |
   | **Source** | SCIM, Manual |
   | **Validity** | Set, Not set |
   | **Credentials** | Has credential gap, No gaps |
   | **Door Access** | Enabled, Disabled |
   | **App Access** | Enabled, Disabled |
   | **Status** | Not invited, Pending, Active, Inactive |

   The **App Access** column appears only if your admin role can see **Mobile App (Remote Unlock, Bluetooth Unlock)**, under **Privacy & Personal Info**.

   **Status** follows the person's invitation to the Sentritec Pass app, unless their validity period has ended:
   - **Not invited** means the person has not been sent an invitation.
   - **Pending** means the person was invited but has not signed in to the app yet.
   - **Active** means the person has signed in to the app at least once. It stays Active after their app access is taken away.
   - **Inactive** means the end date of the person's validity period has passed.

   Whether the person can open doors shows under **Door Access**, not under **Status**.

4. Click the person's name.
   *The person's details page opens on the **Credentials** tab. The **User Details** card on the left shows the person's details, groups and active credentials, and the **Door Access** switch.*

### Troubleshooting

**The list shows No users match your search.**
- **Cause:** A filter from an earlier search is still set, or no user matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the person's name again.

## See which doors a user can open

Check a person's doors when they report that a door will not open for them, or before you change their groups.

1. Go to **Users › User**, then click the person's name. To find the person, see [Find a user](#find-a-user).
2. Click the **Door Access** tab. The tab shows how many doors the person can open.
   *Each door is listed with the **User Groups** and **Access Levels** that give it, its **Schedule** and the **Credentials** the person holds.*
3. (Optional) To see when the person used their doors, click the **Events** tab. Select a period, such as **Past 7 days**, a door, a site, or **Granted** or **Denied** to narrow the list. The **Events** tab appears only if your role can see **Personal access history**, under **Privacy & Personal Info**, and can view **Event Log**.

A person with access to doors but no credential gets the message **ACTION NEEDED · CREDENTIAL GAP** on the **Credentials** tab. See [Credentials](give-users-credentials.html).

## Send an invitation

Send an invitation when a person needs the Sentritec Pass app. The email allows them to download the app and sign in with their email address. Their door access and credentials do not change.

> **Important:** Prerequisites:
> - The person must already be in the User list, with an email address. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**.
2. Do one of the following:

   ### Option A: Invite one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
   2. On the person's row, click the **Send invitation** icon, at the right end of the row. If the person was invited before, the icon is **Resend invitation**.
      *The Send invitation? dialog shows the email address the invitation goes to.*
   3. Click **Send invitation**.

   ### Option B: Invite several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Send invitation** icon.
      *People who already use the Sentritec Pass app are skipped.*

   ### Option C: Invite one person from their details page
   1. Click the person's name.
      *The person's details page opens on the **Credentials** tab.*
   2. Under **Mobile App**, click **Send invitation**, then click **Send invitation** in the dialog.

The person's **Status** changes to Pending, then to Active once they sign in to the Sentritec Pass app.

An admin who has not yet activated their Sentritec One account gets an invitation to activate it instead. On their row, the icon is **Resend admin invitation**.

### Troubleshooting

**The Send invitation icon is greyed out**
- **Cause:** Pointing at the icon gives the reason:
  - **Already using the app — this account does not need another invitation.**: the person already uses the Sentritec Pass app.
  - **You do not have permission to change Mobile App (Remote Unlock, Bluetooth Unlock).**: your admin role cannot change this setting, under **Privacy & Personal Info**.
- **Solution:**
  - For the app, no invitation is needed. If the person has a new phone, they sign in to the Sentritec Pass app with their email address.
  - For the permission, ask your Full Access Admin to send the invitation, or to change your role.

**A row has no Send invitation icon**
- **Cause:** One of these:
  - The person has no email address.
  - Your admin role does not include **Send Mobile Invitation**, under **Users**. For a person with no Sentritec Pass account yet, it also needs **Edit** on **Users**.
  - The row is an admin's invitation to Sentritec One, and your admin role does not include **Edit** on **Admins**, under **Settings**.
- **Solution:** Add the person's email address, see [Edit a user](#edit-a-user). For a missing permission, ask your Full Access Admin to add it to your role.

## Edit a user

Edit a user when a person's details change, when they move to another team, or when they must stop opening doors for a while. When you give, change or remove an admin role, the person is notified by email, in the Sentritec Pass app and in Sentritec One.

> **Important:** Prerequisites:
> - To change details, the user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Change their details there.
> - To turn door access off or on, your admin role must include **Edit** on **Users** and **Enable / Disable Door Access**, under **Users**. Otherwise the **Door Access** switch is greyed out, and the **Change access status** icon does not appear.

1. Go to **Users › User**. To find the person, see [Find a user](#find-a-user).
2. Do one of the following:

   ### Option A: Change details, groups or validity
   1. Click the person's name, then click the **Edit** icon (the pencil) on the **User Details** card.

   > **Warning:** Unchecking **Assign as admin** for an admin removes their admin role. The person can no longer sign in to Sentritec One.

   2. In the **Edit User** dialog:
      1. Change **First Name**, **Last Name** or **Email** as needed.
      2. (Optional) In **User Groups**, select each group to add the person to. To take the person out of a group, click the **x** on the group's name. To add several users to a group at once, see [Add users to a group](manage-user-groups.html#add-users-to-a-group).
      3. (Optional) To end the person's access on a set day, check **Set validity period**, then enter the last day in **End date**. To change an existing validity period, change **Start date** or **End date**. To remove it, uncheck **Set validity period**.
      4. (Optional) To make the person an admin, check **Assign as admin** and select their role in **Role**. To change an admin's role, select another role.
      5. (Optional) If the person has no Sentritec Pass app login yet, check **Enable mobile app login**. The person can then sign in to the Sentritec Pass app. See [Sign In to Sentritec Pass](sign-in-to-sentritec-pass.html).
   3. Click **Save**. If you unchecked **Assign as admin** for an admin, click **Remove** in the Remove admin? dialog.

   ### Option B: Turn one person's door access off or on

   > **Warning:** Turning off **Door Access** stops the person at every door straight away, whatever their user groups allow. They are also signed out of the Sentritec Pass app. A reader that is **Offline** gets the change when it is back online; until then it still accepts the person's credentials.

   1. Click the person's name, then turn off **Door Access** on the **User Details** card.
   2. Click **Disable** in the Disable door access? dialog.
      *Under the person's name, Enabled changes to Disabled. None of their credentials gives access to a door.*

   To restore door access, turn on **Door Access**. It takes effect at once, and the person does not need a new invitation.

   ### Option C: Turn door access off or on for several people
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Change access status** icon, then click **Enable** or **Disable**.
   3. If you clicked **Disable**, click the button that gives the number of people, for example **Disable 3**.

> **Note:** The person's Sentritec Pass app access is set on the **Credentials** tab. See [Give Sentritec Pass App Access](sentritec-pass-app.html).

### Troubleshooting

**I click Save and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid, for example:
  - a name is empty
  - the email address is not valid
  - **End date** is empty, in the past or before **Start date**
  - **Role** is empty
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Save** again.

**I can't see the Edit icon**
- **Cause:** The user's **Source** is SCIM. The details page shows a **SCIM** badge beside the name, and the user's details come from your identity provider.
- **Solution:** Change the user's details in your identity provider.

**I can't see Assign as admin, or it is greyed out**
- **Cause:** One of these:
  - Your admin role does not allow editing **Admins** in **Settings**.
  - The person is a **Full Access Admin**, and you are not one.
  - The person is you.

  Pointing at the greyed-out box shows the reason.
- **Solution:** Ask your Full Access Admin to give, change or remove the person's admin role.

## Export users to a CSV file

Export users when you need a list of people outside Sentritec One, for example for a report. The file holds only the rows you select.

1. Go to **Users › User**, then check the box at the start of each person's row. To select every row on the page, check the box in the column heading.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the **Export CSV** icon.
   *The file users.csv downloads, with each person's **Name**, **Email**, **Unit**, **Role**, **Door Access**, **App Access**, **Status** and **Phone**.*

   The file has no **App Access** column if your admin role cannot see **Mobile App (Remote Unlock, Bluetooth Unlock)**.

## Delete users

Delete a user when a person leaves your organisation and will not come back. You can delete one person or several people at once.

> **Warning:** Deleting a user cannot be undone. The person loses access to every door at once, and their group memberships and credentials are removed. They are signed out of the Sentritec Pass app and Sentritec One. To stop a person's access for a while instead, turn off their door access: see [Edit a user](#edit-a-user).

1. Go to **Users › User**.
2. Do one of the following:

   ### Option A: Delete one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
   2. On the person's row, click the **Delete user** icon (the bin), at the right end of the row.
   3. In the Delete user? dialog, check the person's name, then click **Delete**.

   ### Option B: Delete several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Delete users** icon (the bin).
   3. Click the button that gives the number of people, for example **Delete 3**.

   ### Option C: Delete one person from their details page
   1. Click the person's name.
   2. On the **User Details** card, click the **Delete user** icon (the bin).
   3. Click **Delete**.
      *The User list opens.*

### Troubleshooting

**I can't see the Delete user icon on the details page**
- **Cause:** The user's **Source** is SCIM. Your identity provider manages the user.
- **Solution:** Remove the user in your identity provider.
