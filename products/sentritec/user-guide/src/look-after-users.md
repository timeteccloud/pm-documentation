---
title: Look after users
portal: User Admin Portal
section: Managing people
parent: manage-users-and-user-groups
order: 3
summary: Find a user, invite them to Sentritec One, change their details or delete them.
permission: Users
---

## Find a user

Find a user when you need to check or change one person's access. Each name in the User list opens that person's details page.

1. Go to **Users › User**.
2. In the box under the **User** column heading, enter part of the person's name or email, for example `Ali`.
   *The list shows only the users whose name or email contains what you entered.*

   ![Ali entered in the box under the User heading, with Ali Rahman the only row left](ui/manage-users-and-user-groups/find-a-user/03-filter-by-name.webp)

3. (Optional) To narrow the list further, click the box under another column heading and check each value to show, for example **Not invited** under **Status**. You can check more than one value in a box.
   *The list shows only the rows that match every filter you set.*

   | Column | Values you can check |
   | --- | --- |
   | **Role** | Admin, Normal User |
   | **Source** | SCIM, Manual |
   | **Credentials** | Has credential gap, No gaps |
   | **Door Access** | Enabled, Disabled |
   | **App Access** | Enabled, Disabled |
   | **Status** | Not invited, Pending, Active, Inactive |

4. Click the person's name.
   *The person's details page opens on the **Credentials** tab. The **User Details** card on the left shows their email, role, the date they joined, their user groups and the **Door Access** switch.*

### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no user matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the person's name again.

## Send an invitation

Send an invitation when a person needs the Sentritec Pass app. The email lets them download the app and sign in with their email address. Their door access and credentials do not change.

The person's **Status** changes to Pending, then to Active once they sign in to the Sentritec Pass app. Send the invitation to one person or to several people at once.

> **Important:** Prerequisites:
> - The person must already be in the User list. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**.
2. Do one of the following:

   ### Option A: Invite one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
   2. On the person's row, click the **Send invitation** icon, at the right end of the row. If the person was invited before, the icon is **Resend invitation**.
      *The Send invitation? dialog shows the email address the invitation goes to.*

      ![Ali Rahman's row, with the Send invitation icon marked](ui/manage-users-and-user-groups/send-an-invitation/03-send-invitation-icon.webp)

   3. Click **Send**, or **Resend** if the person was invited before.
      *Ali's **Status** changes from Not invited to Pending.*

   ### Option B: Invite several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Send invitation** icon.

      ![Ali Rahman, Sarah Chen and Rohan Kumar checked, with the Send invitation icon marked in the bar above the list](ui/manage-users-and-user-groups/send-an-invitation/03-bulk-send-invitation-icon.webp)

   3. Click **Send**.
      *The message **3 invitations sent** appears. Each person whose Status was Not invited changes to Pending.*

   ### Option C: Invite one person from their details page
   1. Click the person's name.
      *The person's details page opens on the **Credentials** tab.*
   2. In the **Mobile App** section, click **Send invitation**, then click **Send**.
      *The message **Invitation sent to** appears, followed by the person's email address.*

## Edit a user

Edit a user when a person's details change, when they move to another team, or when they must stop opening doors for a while. When you give, change or remove an admin role, the person is notified by email, in the Sentritec Pass app and in Sentritec One.

To change several users at once, check their rows in the User list. Then click the **Assign to group** or **Change door access** icon in the bar above the list. The person's Sentritec Pass app access is set on the **Credentials** tab: see [Option D](give-users-credentials.html#option-d-let-the-person-unlock-with-the-sentritec-pass-app).

> **Important:** Prerequisites:
> - The user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Change their details there.

1. Go to **Users › User**, then click the person's name. To find the person, see [Find a user](#find-a-user).
2. Do one of the following:

   ### Option A: Change details, groups or validity
   1. On the **User Details** card, click the **Edit** icon (the pencil).

      ![Adam Yusof's User Details card, with the Edit icon marked](ui/manage-users-and-user-groups/edit-a-user/03-edit-icon.webp)

   > **Warning:** Unchecking **Assign as admin** for an admin removes their admin role. The person can no longer sign in to Sentritec One.

   2. In the **Edit User** dialog:
      1. Change **First Name**, **Last Name** or **Email** as needed.
      2. (Optional) In **User Groups**, select each group to add the person to. To take the person out of a group, click the **x** on the group's name.
      3. (Optional) To end the person's access on a set day, check **Set validity period**, then enter the last day in **End date**. If the person already has a validity period, the dialog shows **Validity period** instead: change its **End date** to extend or shorten it. **Start date** cannot be changed, and a saved validity period cannot be removed.
      4. (Optional) To make the person an admin, check **Assign as admin** and select their role in **Role**. To change an admin's role, select another role.

      ![The Edit User dialog for Adam Yusof, filled in with his name, email and user groups](ui/manage-users-and-user-groups/edit-a-user/03-edit-user-dialog.webp)

   3. Click **Save**. If you unchecked **Assign as admin** for an admin, click **Remove** in the Remove admin role? dialog.
      *The message **User details updated** appears. The **User Details** card shows the new details.*

   ### Option B: Turn door access off or on

   > **Warning:** Turning off **Door Access** stops the person at every door straight away, whatever their user groups allow.

   1. On the **User Details** card, turn off **Door Access**, then click **Disable**.
      *Under the person's name, Enabled changes to Disabled. The person can no longer unlock any door with any credential.*

   To restore door access, turn on **Door Access**.

### Troubleshooting

**I click Save and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid, for example:
  - a name is empty
  - the email address is not valid
  - **End date** is empty or before **Start date**
  - **Role** is empty
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Save** again.

**I can't see the Edit icon**
- **Cause:** The user's **Source** is SCIM. The details page shows a **SCIM** badge beside the name, and the user's details come from your identity provider.
- **Solution:** Change the user's details in your identity provider.

**I can't see Assign as admin**
- **Cause:** Your admin role does not allow **Settings › Admins & Roles**, or the person is a **Full Access Admin** and you are not one.
- **Solution:** Ask your Full Access Admin to give, change or remove the person's admin role.

## Delete users

Delete a user when a person leaves your organisation and will not come back. You can delete one person or several people at once.

> **Important:** Prerequisites:
> - The user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Remove them there.

> **Warning:** Deleting a user cannot be undone. The person loses access to every door at once, and their record leaves the User list. To stop a person's access for a while instead, turn off their door access: see [Edit a user](#edit-a-user).

1. Go to **Users › User**.
2. Do one of the following:

   ### Option A: Delete one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
   2. On the person's row, click the **Delete user** icon (the bin), at the right end of the row.

      ![Ali Rahman's row, with the Delete user icon marked](ui/manage-users-and-user-groups/delete-users/03-delete-user-icon.webp)

   3. In the Delete user? dialog, check the person's name, then click **Delete**.
      *Ali's row leaves the list.*

   ### Option B: Delete several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Delete users** icon (the bin).

      ![Ali Rahman, Sarah Chen and Rohan Kumar checked, with the Delete users icon marked in the bar above the list](ui/manage-users-and-user-groups/delete-users/03-bulk-delete-users-icon.webp)

   3. Click **Delete**.
      *The rows leave the list.*

   ### Option C: Delete one person from their details page
   1. Click the person's name.
   2. On the **User Details** card, click the **Delete user** icon (the bin).

      ![Adam Yusof's User Details card, with the Delete user icon marked](ui/manage-users-and-user-groups/delete-users/03-details-delete-user-icon.webp)

   3. Click **Delete**.
      *The User list opens with the message **Ali Rahman deleted**.*

### Troubleshooting

**I can't see the Delete user icon on a row**
- **Cause:** The user's **Source** is SCIM. Your identity provider manages the user, so the row has no delete icon.
- **Solution:** Remove the user in your identity provider.

**The dialog counts fewer users than I checked**
- **Cause:** Some of the rows you selected are SCIM users. They are left out, and the dialog says how many.
- **Solution:** Click **Delete** to delete the others. Remove the SCIM users in your identity provider.

**No dialog opens, and the message These users are managed by SCIM and can't be deleted appears**
- **Cause:** Every row you selected is a SCIM user.
- **Solution:** Remove the users in your identity provider.
