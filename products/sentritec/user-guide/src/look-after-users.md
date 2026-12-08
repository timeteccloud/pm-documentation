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

### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no user matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Enter the person's name again.

### Good to know

- To sort the list, click a column heading. Click it again to reverse the order, and a third time to stop sorting.
- The **Reset sorting** icon, beside **Clear filters**, puts the list back in its first order.
- To return to the list from a details page, click the back arrow beside the person's name.

## Send an invitation

The invitation email lets a person download the Sentritec Pass app and sign in with their email address. Send it to one person or to several people at once.

> **Important:** Prerequisites:
> - The person must already be in the User list. See [Add a user](add-users.html#add-a-user).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
   *The list of users appears.*
3. Do one of the following:

   ### Option A: Invite one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
      *The list shows only the users whose name or email matches.*
   2. On the person's row, click the **Send invitation** icon, at the right end of the row.
      *The Send invitation? dialog opens and shows the email address the invitation goes to.*

      ![Ali Rahman's row, with the Send invitation icon marked](ui/manage-users-and-user-groups/send-an-invitation/03-send-invitation-icon.webp)

   3. Click **Send**.
      *The message **Invitation sent to Ali Rahman** appears. Ali's **Status** changes from Not invited to Pending: he has the invitation but has not signed in to the Sentritec Pass app yet.*

   ### Option B: Invite several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Send invitation** icon.
      *The Send 3 invitations? dialog opens, with the number of rows you selected.*

      ![Ali Rahman, Sarah Chen and Rohan Kumar checked, with the Send invitation icon marked in the bar above the list](ui/manage-users-and-user-groups/send-an-invitation/03-bulk-send-invitation-icon.webp)

   3. Click **Send**.
      *The message **3 invitations sent** appears. Each person whose Status was Not invited changes to Pending.*

   ### Option C: Invite one person from their details page
   1. Click the person's name.
      *The person's details page opens on the **Credentials** tab.*
   2. In the **Mobile App** section, click **Send invitation**.
      *The Send invitation? dialog opens.*

      ![Adam Yusof's details page, with Send invitation marked in the Mobile App section](ui/manage-users-and-user-groups/send-an-invitation/03-details-send-invitation.webp)

   3. Click **Send**.
      *The message **Invitation sent to** appears, followed by the person's email address.*

### Good to know

- If the person was invited before, the row icon reads **Resend invitation** and the dialog button reads **Resend**. The message then reads **Invitation resent to Ali Rahman**.
- Once the person signs in to the Sentritec Pass app, their Status changes from Pending to Active.
- The invitation affects the Sentritec Pass app only. The person's door access and other credentials do not change.

## Edit a user

Edit a user when a person's details change, when they move to another team, or when they must stop opening doors for a while. Every change is made on the person's details page.

> **Important:** Prerequisites:
> - The user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Change their details there.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. On the **User** tab, click the person's name. To find the person, see [Find a user](#find-a-user).
   *The person's details page opens.*
3. Do one of the following:

   ### Option A: Change details, groups or validity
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

   ### Option B: Turn door access off or on
   1. On the **User Details** card, turn off **Door Access**.
      *The Disable door access? dialog opens.*
   2. Click **Disable**.
      *The message **Door access disabled** appears. Under the person's name, Enabled changes to Disabled. The person can no longer unlock any door with any credential.*

   > **Warning:** Turning off **Door Access** stops the person at every door straight away, whatever their user groups allow.

   To restore door access, turn on **Door Access**. No dialog opens, and the message **Door access enabled** appears.

### Troubleshooting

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

### Good to know

- When you give, change or remove an admin role, the message reads **User details updated — Ali Rahman notified by email, in the Sentritec Pass app and in Sentritec One**.
- A validity period cannot be removed in the Edit User dialog once it is saved.
- To add several users to a group, or turn door access off or on for several users at once, check their rows in the User list and use the icons in the bar above the list.
- The person's app access is set on the **Credentials** tab, in the **Mobile App** section.

## Delete users

Delete a user when a person leaves your organisation and will not come back. You can delete one person or several people at once.

> **Warning:** Deleting a user cannot be undone. The person loses access to every door at once, and their record leaves the User list. To stop a person's access for a while instead, turn off their door access: see [Edit a user](#edit-a-user).

> **Important:** Prerequisites:
> - The user must have been added in Sentritec One. A user whose **Source** is SCIM is managed by your identity provider. Remove them there.

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
   *The list of users appears.*
3. Do one of the following:

   ### Option A: Delete one person from the list
   1. In the box under the **User** column heading, enter the person's name, for example `Ali`.
      *The list shows only the users whose name or email matches.*
   2. On the person's row, click the **Delete user** icon (the bin), at the right end of the row.
      *The Delete user? dialog opens and names the person.*

      ![Ali Rahman's row, with the Delete user icon marked](ui/manage-users-and-user-groups/delete-users/03-delete-user-icon.webp)

   3. Click **Delete**.
      *The message **Ali Rahman deleted** appears, and Ali's row leaves the list.*

   ### Option B: Delete several people at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Delete users** icon (the bin).
      *The Delete 3 users? dialog opens, with the number of rows you selected.*

      ![Ali Rahman, Sarah Chen and Rohan Kumar checked, with the Delete users icon marked in the bar above the list](ui/manage-users-and-user-groups/delete-users/03-bulk-delete-users-icon.webp)

   3. Click **Delete**.
      *The message **3 users deleted** appears, and the rows leave the list.*

   ### Option C: Delete one person from their details page
   1. Click the person's name.
      *The person's details page opens.*
   2. On the **User Details** card, click the **Delete user** icon (the bin).
      *The Delete user? dialog opens.*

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

### Good to know

- If every row you selected is a SCIM user, no dialog opens and the message **These users are managed by SCIM and can't be deleted** appears.
