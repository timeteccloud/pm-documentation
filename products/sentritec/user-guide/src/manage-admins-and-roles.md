---
title: Manage Admins and Roles
portal: User Admin Portal
section: Account and settings
order: 3
summary: Set what each admin role allows in Sentritec One, and decide who signs in as an admin and with which role.
permission: "**Admins** and **Roles & Permissions**, under **Settings**"
checked: live
---

The **Admins & Roles** page has two tabs:

- **Roles & Permissions**: lists the admin roles and what each one allows.
- **Admins**: lists the people who can sign in to Sentritec One, with their role.

## Manage roles

Your organisation starts with four roles: **Full Access Admin**, **Manager**, **Site Admin** and **Auditor**. **Full Access Admin** has every permission. It cannot be changed or deleted.

### See what a role allows

Check a role before you give it to someone, or when an admin cannot open a page they need. The **Permission** column shows how many permissions the role grants, out of all of them.

1. Go to **Settings › Admins & Roles › Roles & Permissions**.
2. On the role's row, click the **View role** icon (the eye).
   *The View Role dialog opens on **Modules**. Each module shows how many of its permissions the role has, for example **6/6**.*

   ![The Roles & Permissions tab listing Full Access Admin, Manager, Site Admin, Auditor and Facilities Manager, each with the View role icon at the right end of its row](ui/manage-admins-and-roles/find-a-role/01-roles-list.webp)

3. Click the arrow at the end of a module's row to see its permissions.
4. (Optional) Click **Privacy & Personal Info** to see which details about people the role can see and change.

### Create a role

Create a role when none of the roles fits a job. For example, a facilities team looks after devices and door schedules, but not users.

> **Important:** You can give a role only the permissions your own role has. The others are greyed out. A Full Access Admin can give every permission.

1. Go to **Settings › Admins & Roles › Roles & Permissions**, then click **New Role**.
   *The New Role dialog opens with every permission checked.*
2. In the **New Role** dialog:
   1. In **Role Name**, enter a name for the job, for example `Facilities Manager`.
   2. Under **Modules**, turn off each module the role does not need, for example **Users**.
   3. For each module left on, click the arrow at the end of its row. Then uncheck each **View** or **Edit** the role does not need, for example **Edit** on **Doors**. See [What each checkbox allows](#what-each-checkbox-allows).
   4. Click **Privacy & Personal Info**, then uncheck each detail the role must not see or change.

   ![The New Role dialog for Facilities Manager, with Devices turned on and expanded at 6 of 6 permissions, and Organization and Users turned off](ui/manage-admins-and-roles/create-a-role/02-new-role-dialog.webp)

3. Click **Create**.

When the role needs only a few permissions, click **Disable All** first. Every permission is unchecked, under **Privacy & Personal Info** too. Then turn on each module the role needs, open it and check its permissions. A module you turn on after **Disable All** starts with none checked.

#### What each checkbox allows

- **View** opens the page and shows what is on it. **Edit** adds, changes and deletes there. Checking **Edit** also checks **View**.
- A permission with only an **Edit** box is an action, such as **Reboot Device**. One with only a **View** box can only be read, such as **Audit Trail**.
- Unchecking the last permission of a module turns the module off. **Modules** counts only the modules that grant something.
- Some permissions need another one first, such as **Remote Unlock (Web Portal)**, which needs **View** on **Doors**. Until the role has it, their boxes are greyed out. See [Troubleshooting](#troubleshooting).
- An amber triangle marks a high-impact permission, such as **Remote Unlock (Web Portal)**. Give it only to roles that need it.

**Privacy & Personal Info** sets what the role can see and change about people:

- **Email address**, which can be seen but never changed
- **Profile photo**
- **Access credential (PIN, Keycard, Face)**
- **Mobile App (Remote Unlock, Bluetooth Unlock)**
- **Personal access history**

A detail the role cannot see shows as •••.

**Next:** give the role to the people who do that job. See [Add an admin](#add-an-admin).

#### Troubleshooting

**I can't see the Roles & Permissions tab**

- **Cause:** Your role does not include **View** on **Roles & Permissions**, under **Settings**.
- **Solution:** Ask your Full Access Admin to give your role **View** on **Roles & Permissions**.

**I can't see New Role, or Edit role is greyed out**

- **Cause:** Your role includes **View** on **Roles & Permissions** but not **Edit**. You can open each role to see what it allows, but not change it. **Assign admin** and **Delete role** are greyed out too.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **Roles & Permissions**.

**A permission's box is greyed out, and pointing at it shows Needs …**

- **Cause:** The permission needs another one in the same module first:
  - **Remote Unlock (Web Portal)** needs **View** on **Doors**.
  - **Share / Resend Key**, **Revoke Key** and **Manage Settings** need **View** on **Temporary Keys**.
  - **Schedule Reports** and **Export Data** need **View** on **Reports**.
  - **Manage Wi-Fi Networks**, **Configure Geofencing**, **Manage Exemptions** and **Configure Access Methods** need **Edit** on **Mobile Restriction**.
- **Solution:** Check the permission the message names first, for example **View** on **Doors**.

### Edit a role

Edit a role when the job it is for changes. The change applies to every admin who holds the role. You can edit **Manager**, **Site Admin**, **Auditor** and the roles your organisation created, but not your own role.

1. Go to **Settings › Admins & Roles › Roles & Permissions**.
2. On the role's row, click the **More actions** icon (three dots), then click **Edit role**.
3. In the **Edit Role** dialog, change the **Role Name** or the permissions, as in [Create a role](#create-a-role).
4. Click **Save**.

### Change who holds a role

Change who holds a role from the role itself when several people move at once. This is also how a Full Access Admin gives someone **Full Access Admin**. Each person you add or remove is notified by email, in the Sentritec Pass app and in Sentritec One.

> **Warning:** Unchecking a person removes their admin access. They can no longer sign in to Sentritec One. They stay a user, with their door access and credentials.

> **Important:** Your organisation must keep at least one **Full Access Admin**. To take the role from the last one, first give **Full Access Admin** to someone else.

1. Go to **Settings › Admins & Roles › Roles & Permissions**.
2. On the role's row, do one of the following:
   - For **Full Access Admin**, click the **Assign admin** icon (a person with a cog).
   - For any other role, click the **More actions** icon (three dots), then click **Assign admin**.

   *The View Role dialog opens on **Assigned Admin**, listing the admins who hold the role.*
3. To give the role to someone, enter at least three letters of their name or email in **Search user to add as admin…**. Then click the person. An admin who holds another role moves to this one. A user who is not an admin yet becomes one.
4. To take the role from an admin, uncheck their row.
5. Click **Save**.

**Next:** a person who was not an admin before activates their account from the invitation email. See [Activate your admin account](sign-in-to-sentritec-one.html#activate-your-admin-account).

### Delete a role

Delete a role your organisation no longer uses. You can delete only the roles your organisation created, and not your own role. **Full Access Admin**, **Manager**, **Site Admin** and **Auditor** cannot be deleted.

> **Warning:** A deleted role cannot be restored. If you revoke the portal access of the admins who hold it, they can no longer sign in to Sentritec One.

1. Go to **Settings › Admins & Roles › Roles & Permissions**.
2. On the role's row, click the **More actions** icon (three dots), then click **Delete role**.
3. In the **Delete role?** dialog, if admins hold the role, select what happens to them:
   - **Move them to another role**, then select the **Role**. They are notified of their new role.
   - **Revoke their portal access**. They stay users, with their door access and credentials.
4. Click **Delete**.

## Manage admins

The **Admins** tab appears only if your role can also view **Users**, under **Users**.

### Add an admin

Add an admin when someone who is already a user must sign in to Sentritec One. The person is notified by email, in the Sentritec Pass app and in Sentritec One. They also get an email to activate their admin account.

> **Note:** You can also make someone an admin when you add or edit them as a user. See [Add a user](add-users.html#add-a-user).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Admins** and **View** on **Roles & Permissions**, under **Settings**. It must also be able to see **Email address**, under **Privacy & Personal Info**.
> - The person must already be a user, with an email address. See [Add a user](add-users.html#add-a-user).
> - The role must exist. See [Create a role](#create-a-role).

1. Go to **Settings › Admins & Roles › Admins**, then click **Add Admin**.
2. In the **Add Admin** dialog:
   1. In **Name**, enter at least three letters of the person's name or email, then select the person, for example **Muhammad Hafiz Ismail**. **Email** is filled in from the user.
   2. In **Role**, select the person's role, for example **Facilities Manager**.

   ![The Add Admin dialog with Muhammad Hafiz Ismail, hafiz.ismail@example.com and the Facilities Manager role](ui/manage-admins-and-roles/add-an-admin/02-add-admin-dialog.webp)

3. Click **Add**.

**Next:** the person activates their account from the email. See [Activate your admin account](sign-in-to-sentritec-one.html#activate-your-admin-account).

#### Troubleshooting

**The person is not listed under Name, or No eligible users to promote. appears**

- **Cause:** The person is already an admin, has no email address, or is not a user yet. Or your role cannot see **Email address**.
- **Solution:** Check the **Admins** tab first. If the person is not there, add their email address (see [Edit a user](look-after-users.html#edit-a-user)) or add them as a user (see [Add a user](add-users.html#add-a-user)).

**Full Access Admin is not listed in Role**

- **Cause:** Only a Full Access Admin can make someone a Full Access Admin.
- **Solution:** Ask your Full Access Admin to give the person that role.

**The person did not get the activation email**

- **Cause:** The email went to their spam folder, or the link is more than 48 hours old.
- **Solution:** Send the invitation again from the **Users** page. See [Send an invitation](look-after-users.html#send-an-invitation).

### Change an admin's role

Change an admin's role when their job changes. The admin is notified of their new role by email, in the Sentritec Pass app and in Sentritec One.

1. Go to **Settings › Admins & Roles › Admins**.
2. On the admin's row, click the **Edit admin** icon (the pencil).
3. In the **Edit Admin** dialog, select the new **Role**.
4. Click **Save**.

#### Troubleshooting

**The Edit admin or Remove admin icon is greyed out**

- **Cause:** One of these:
  - The admin is you.
  - The admin is a **Full Access Admin**, and you are not one.
  - Your role cannot edit **Admins**, under **Settings**.

  Pointing at the icon shows the reason.
- **Solution:** Ask your Full Access Admin to make the change.

### Remove an admin

Remove an admin when the person no longer looks after Sentritec One. They are notified by email, in the Sentritec Pass app and in Sentritec One.

> **Warning:** The person can no longer sign in to Sentritec One. They stay a user, with their door access and credentials. To make them an admin again, [add them again](#add-an-admin).

> **Important:** Your organisation must keep at least one **Full Access Admin**. To remove the last one, first give **Full Access Admin** to someone else. See [Change who holds a role](#change-who-holds-a-role).

1. Go to **Settings › Admins & Roles › Admins**.
2. On the admin's row, click the **Remove admin** icon (a person with a minus sign).
3. In the **Remove admin?** dialog, click **Remove**.
