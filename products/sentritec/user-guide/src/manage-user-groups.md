---
title: Manage user groups
portal: User Admin Portal
section: Managing people
parent: manage-users-and-user-groups
order: 4
summary: Put users in groups, so each group can get its own access levels.
permission: Users
---

## Create a user group

Create a user group when several people need to open the same doors. A user group is a list of people and the access levels they share. Every member can open the doors that the group's access levels cover.

> **Important:** Prerequisites:
> - At least one user must exist. A group needs at least one member. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › Group**, then click **New Group**.
2. In the **New Group** dialog:
   1. In **Name**, enter a name for the group, for example `Finance Team`.
   2. Under **Users**, check each person you want in the group. To find someone, enter their name or email in **Search by name or email…**. To add every person in the list, check **Select all**.
   3. (Optional) Under **Assign Access Levels**, check each access level the group needs. Click the arrow beside an access level to see its doors. Until it has an access level, the group opens no doors.

   ![The New Group dialog: Name and Users on the left, Assign Access Levels on the right](ui/manage-users-and-user-groups/create-a-user-group/03-new-group-dialog.webp)

3. Click **Create**.
   *The group appears at the top of the Group list.*

## Add users to a group

Add users to a group when people who already exist in Sentritec One need the doors a group opens. Their other groups stay as they are, and a group they are already in does not change. Add several people to several groups at once from the User list, or one person from their details page.

> **Important:** Prerequisites:
> - The people must already be users, and the groups must already exist. See [Add a user](add-users.html#add-a-user) and [Create a user group](#create-a-user-group).

1. Go to **Users › User**.
2. Do one of the following:

   ### Option A: Add several users at once
   1. Check the box at the start of each person's row.
      *A bar appears above the list, showing how many rows are selected.*
   2. In the bar, click the **Assign to group** icon.

      ![Three users checked, with the Assign to group icon marked in the bar above the list](ui/manage-users-and-user-groups/add-users-to-a-group/03-assign-to-group-icon.webp)

   3. In the **Assign to group** dialog, check each group to add the people to, for example **IT** and **Executive**. To find a group, enter its name in **Search groups…**.

      ![The Assign to group dialog for 3 users, with IT and Executive checked](ui/manage-users-and-user-groups/add-users-to-a-group/03-assign-to-group-dialog.webp)

   4. Click **Create**.
      *The message **3 users added to 2 groups** appears.*

   ### Option B: Add one user from their details page
   1. Click the person's name in the list.
   2. On the **User Details** card, click the **Edit** icon (the pencil).
   3. In **User Groups**, select each group to add the person to.
   4. Click **Save**.
      *The new groups appear under **User Groups** on the card.*

### Troubleshooting

**I can't see the Edit icon on the person's details page**
- **Cause:** The person is managed by SCIM.
- **Solution:** Use [Option A](#option-a-add-several-users-at-once) to add them to a group.

## Edit a user group

Edit a user group when people join or leave a team, or when the team needs different doors. Every change to the access levels applies to every member of the group.

> **Important:** Prerequisites:
> - The group must already exist. See [Create a user group](#create-a-user-group).

1. Go to **Users › Group**, then click the **Edit group members** icon (the pencil) on the group's row. You can also click the group's name, then the **Edit group** icon on the **Group Details** card.
   *The Edit Group dialog shows, under its title, how many members the group has.*

   ![The Group list, with the Edit group members icon marked on the IT row](ui/manage-users-and-user-groups/edit-a-user-group/03-edit-group-icon.webp)

> **Warning:** A person you remove from the group loses the doors it gave them, unless another of their groups opens them too.

2. In the **Edit Group** dialog:
   1. (Optional) In **Group name**, enter the new name.
   2. (Optional) To add people, check each one under **Available**, then click the right arrow between the two lists.
      *The people move to **Members**. The count under the title shows those not saved yet, for example **(+1 pending)**.*

      ![The Edit Group dialog for IT, with Sarah Chen checked under Available and the right arrow marked](ui/manage-users-and-user-groups/edit-a-user-group/05-edit-group-dialog.webp)

   3. (Optional) To remove people, check each one under **Members**, then click the left arrow between the two lists. To find someone in either list, enter their name or email in **Search name or email...** above it.
   4. (Optional) Under **Assign Access Levels**, check each access level the group needs, and uncheck each one it no longer needs.
3. Click **Save**. It is greyed out until you change something.
   *A message names the group and what changed, for example **IT: 1 added, access updated**.*

### Troubleshooting

**I can't change the group's name or members**
- **Cause:** The group's **Source** is **SCIM**. Its name and members come from your identity provider.
- **Solution:** Change them in your identity provider. You can still change **Assign Access Levels** in Sentritec One.

## Import groups from SCIM

Import a group from SCIM when your organisation already keeps the team in its identity provider. The group's name and members come from the identity provider, and you cannot change them in Sentritec One. You give the group its access levels in Sentritec One.

1. Go to **Users › Group**, then click the arrow beside **New Group** and click **Import SCIM Group**.

   ![The menu under the New Group arrow, with Import SCIM Group marked](ui/manage-users-and-user-groups/import-groups-from-scim/04-import-scim-group-menu.webp)

2. In the **Import SCIM group** dialog:
   1. Under **Discovered SCIM groups**, check each group to import, for example **Customer Success**. The list shows the groups in your identity provider that are not yet imported. To find a group, enter its name in **Search by name…**. To import every group, check **Select all**.
   2. (Optional) Under **Assign Access Levels**, check each access level the groups need, for example **Lobby & Reception**. Every group you import gets them; to give groups different access levels, edit each group afterwards. To make a new access level, click **Add** beside **Assign Access Levels**.

   ![The Import SCIM group dialog, with Customer Success checked under Discovered SCIM groups and Lobby & Reception checked under Assign Access Levels](ui/manage-users-and-user-groups/import-groups-from-scim/06-import-scim-group-dialog.webp)

3. Click **Create**.
   *Each group appears at the top of the Group list, with **Source** SCIM.*

## Delete a user group

Delete a user group when the team it stands for no longer exists, for example a project that has ended. Its members stay in Sentritec One.

> **Important:** Prerequisites:
> - The group's **Source** must be **Manual**. A group whose **Source** is **SCIM** cannot be deleted in Sentritec One. Delete it in your identity provider.

1. Go to **Users › Group**, then click the **More actions** icon (the three dots) on the group's row, for example **Project Phoenix**.
2. Click **Delete group**.

   ![The Project Phoenix row menu, with Delete group marked](ui/manage-users-and-user-groups/delete-a-user-group/04-delete-group-menu.webp)

> **Warning:** Deleting a group cannot be undone. Its members lose the doors it gave them, unless another of their groups opens them too.

3. Click **Delete**.
   *The group is no longer in the Group list.*

### Delete several groups at once

1. Go to **Users › Group**, then check the box at the start of each group's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the bin icon. When you point at it, its name appears with the number of groups, for example **Delete 2 groups**.
3. Click **Delete**.
   *The message gives the number of groups deleted, for example **2 groups deleted**.*

### Troubleshooting

**I can't see More actions on the group's row**
- **Cause:** The group's **Source** is **SCIM**. The group belongs to your identity provider, so Sentritec One shows no delete option for it.
- **Solution:** Delete the group in your identity provider.

**Fewer groups were deleted than I checked**
- **Cause:** Some of the rows you selected have **Source** SCIM. Sentritec One leaves them out of the delete.
- **Solution:** Delete those groups in your identity provider.

**No dialog opens, and the message These groups are managed by SCIM — delete them in your identity provider appears**
- **Cause:** Every row you selected has **Source** SCIM.
- **Solution:** Delete those groups in your identity provider.
