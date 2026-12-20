---
title: Add and Modify User Groups
portal: User Admin Portal
section: Users and credentials
parent: manage-users-and-user-groups
order: 3
summary: Put users in groups, so each group can get its own access levels.
permission: Users
checked: live
---

## Create a user group

Create a user group when several people need access to the same doors. A user group is a list of people and the access levels they share. Every member can open the doors that the group's access levels cover.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **User Groups**, under **Users**. Otherwise **New Group** does not appear.
> - To give a group access levels, your admin role must also include **Bind Access Levels**, and **Edit** on **Access Levels**. Otherwise the access levels are greyed out.
> - At least one user must exist. A group needs at least one member. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › Group**, then click **New Group**.
2. In the **New Group** dialog:
   1. In **Name**, enter a name for the group, for example `Finance`.
   2. Under **Users**, check each person you want in the group. To find someone, enter their name or email in **Search by name or email...**. To add every person in the list, check **Select all**.
   3. (Optional) Under **Assign Access Levels**, check each access level the group needs. Click the arrow beside an access level to see its doors. To make a new access level, click **Add**. Until it has an access level, the group opens no doors.

   ![The New Group dialog for Finance, with Mei Ling Tan and Priya Nair checked](ui/manage-users-and-user-groups/create-a-user-group/02-new-group-dialog.webp)
3. Click **Create**.

## Add users to a group

Add users to a group when people who already exist in Sentritec One need the doors a group opens. Their other groups stay as they are, and a group they are already in does not change. Add several people to several groups at once from the User list, or one person from their details page.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **User Groups**, under **Users**. Otherwise the **Assign to group** icon does not appear, and **User Groups** is greyed out on the person's page.
> - The people must already be users, and the groups must already exist. See [Add a user](add-users.html#add-a-user) and [Create a user group](#create-a-user-group).

1. Go to **Users › User**.
2. Do one of the following:

   ### Option A: Add several users at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Assign to group** icon.
   3. In the **Assign to group** dialog, check each group to add the people to, for example **Finance**. To find a group, enter its name in **Search groups…**.

      ![The Assign to group dialog for 2 users, with Finance checked](ui/manage-users-and-user-groups/add-users-to-a-group/03-assign-to-group-dialog.webp)

   4. Click **Create**.

   ### Option B: Add one user from their details page
   1. Click the person's name in the list.
   2. On the **User Details** card, click the **Edit** icon (the pencil).
   3. In **User Groups**, select each group to add the person to.
   4. Click **Save**.

### Troubleshooting

**I can't see the Edit icon on the person's details page**
- **Cause:** The person is managed by SCIM.
- **Solution:** Use [Option A](#option-a-add-several-users-at-once) to add them to a group.

## Edit a user group

Edit a user group when people join or leave a team, or when the team needs different doors. Every change to the access levels applies to every member of the group.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **User Groups**, under **Users**. Otherwise the **Edit group** icon does not appear.
> - To give a group access levels, your admin role must also include **Bind Access Levels**, and **Edit** on **Access Levels**. Otherwise the access levels are greyed out.
> - The group must already exist. See [Create a user group](#create-a-user-group).

1. Go to **Users › Group**, then click the **Edit group** icon (the pencil) on the group's row.
   *The Edit Group dialog opens, with the group's members and access levels checked.*

> **Warning:** A person you remove from the group loses the doors it gave them, unless another of their groups opens them too.

2. In the **Edit Group** dialog:
   1. (Optional) In **Name**, enter the new name.
   2. (Optional) Under **Users**, check each person to add, and uncheck each person to remove. To find someone, enter their name or email in **Search by name or email...**.
   3. (Optional) Under **Assign Access Levels**, check each access level the group needs, and uncheck each one it no longer needs.
3. Click **Save**.

## Add SCIM groups

Add a group from SCIM when your organisation already keeps the team in its identity provider. The group's members come from the identity provider. You give the group its access levels in Sentritec One.

> **Important:** Prerequisites:
> - Your admin role must include **Import SCIM Groups**, under **Users**. Otherwise **Add SCIM Group** does not appear.

1. Go to **Users › Group**, then click the arrow beside **New Group** and click **Add SCIM Group**.
2. In the **Add SCIM group** dialog:
   1. Under **Discovered SCIM Groups**, check each group to add, for example **KL HQ Staff**. Each group shows its number of members. To find a group, enter its name in **Search by name...**. To add every group, check **Select all**.
   2. (Optional) Under **Assign Access Levels**, check each access level the groups need, for example **Finance & Legal Floor**. Every group you add gets them; to give groups different access levels, edit each group afterwards. To make a new access level, click **Add** beside **Assign Access Levels**.

   > **Warning:** A group marked **overwrite** has the same name as a group already in Sentritec One, or was added before. Adding it replaces that group's members with the members in your identity provider. A person who is removed loses the doors the group gave them, unless another of their groups opens them too. The group keeps its access levels.

3. Click **Create**.

### Troubleshooting

**The dialog reads No SCIM groups discovered yet.**
- **Cause:** Your identity provider has not sent any groups to Sentritec One, for example because SCIM is not set up yet.
- **Solution:** Set up SCIM provisioning, then push the groups from your identity provider. See [Connect your identity provider](scim-provisioning.html#connect-your-identity-provider).

## Delete a user group

Delete a user group when the team it stands for no longer exists, for example a project that has ended. Its members stay in Sentritec One.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **User Groups**, under **Users**. Otherwise the **Delete group** and **Delete groups** icons do not appear.

> **Warning:** Deleting a group cannot be undone. Its members lose the doors it gave them, unless another of their groups opens them too.

1. Go to **Users › Group**.
2. Do one of the following:

   ### Option A: Delete one group
   1. On the group's row, click the **Delete group** icon (the bin), for example on **Project Phoenix**.
   2. Click **Delete** in the Delete group? dialog.

   ### Option B: Delete several groups at once
   1. Check the box at the start of each group's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Delete groups** icon (the bin).
   3. Click **Delete**.

### Troubleshooting

**The message This group is the only group allowed to activate … Add another group to the scenario first. appears**
- **Cause:** The group is the only group in **Can activate lockdown** or **Can deactivate lockdown** of a lockdown scenario.
- **Solution:** Add another group to that field of the scenario, then delete the group. See [Set Up Lockdown Scenarios](prepare-for-an-incident.html).

## Export user groups to a CSV file

Export user groups when you need a list of your groups outside Sentritec One, for example to check access with a team lead. The file holds only the rows you select.

1. Go to **Users › Group**, then check the box at the start of each group's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the **Export CSV** icon.
   *The file groups.csv downloads, with each group's **Name**, **Members**, **Source**, **Access Levels** and **Last Modified**.*
