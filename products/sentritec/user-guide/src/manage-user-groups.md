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

A user group is a list of people and the access levels they share. Every member can open the doors that the group's access levels cover.

> **Important:** Prerequisites:
> - At least one user must exist. A group needs at least one member. See [Add a user](add-users.html#add-a-user).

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

## Add users to a group

Add users to a group when people who already exist in Sentritec One need the doors a group opens. Add several people to several groups at once from the User list, or one person from their details page.

> **Important:** Prerequisites:
> - The people must already be users, and the groups must already exist. See [Add a user](add-users.html#add-a-user) and [Create a user group](#create-a-user-group).

1. In the side menu, click **Users**.
   *The Users page opens.*
2. Click the **User** tab.
3. Do one of the following:

   ### Option A: Add several users at once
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

   ### Option B: Add one user from their details page
   1. Click the person's name in the list.
      *The person's details page opens.*
   2. On the **User Details** card, click the **Edit** icon (the pencil).
      *The Edit User dialog opens.*
   3. In **User Groups**, select each group to add the person to.
      *Each group you select appears in the field.*
   4. Click **Save**.
      *The dialog closes and the message **User details updated** appears. The new groups appear under **User Groups** on the card.*

### Good to know

- Adding a person to a group they are already in changes nothing.
- A person managed by SCIM has no **Edit** icon on their details page. Use Option A to add them to a group.
- Adding a person to a group does not remove them from their other groups.

## Edit a user group

Edit a user group when people join or leave a team, or when the team needs different doors. Every change to the access levels applies to every member of the group.

> **Important:** Prerequisites:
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

### Good to know

- For a group whose **Source** is **SCIM**, the name and the members come from your identity provider. The dialog shows them but you cannot change them; you can still change **Assign Access Levels**.

## Import groups from SCIM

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

### Good to know

- You cannot rename an imported group or change its members in Sentritec One. Change them in your identity provider.

## Delete a user group

Delete a user group when the team it stands for no longer exists, for example a project that has ended.

> **Important:** Prerequisites:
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

### Delete several groups at once

1. On the **Group** tab, check the box at the start of each group's row.
   *A bar appears above the list, showing how many rows are selected.*
2. In the bar, click the bin icon. When you point at the bin icon, its name appears with the number of groups, for example **Delete 2 groups**.
   *The Delete 2 groups? dialog opens, with the number of groups you selected.*
3. Click **Delete**.
   *The message gives the number of groups deleted, for example **2 groups deleted**.*

### Troubleshooting

**I can't see More actions on the group's row**
- **Cause:** The group's **Source** is **SCIM**. The group belongs to your identity provider, so Sentritec One shows no delete option for it.
- **Solution:** Delete the group in your identity provider.

**Fewer groups were deleted than I checked**
- **Cause:** Some of the rows you selected have **Source** SCIM. Sentritec One leaves them out of the delete. If every row you selected has **Source** SCIM, nothing is deleted and the message **These groups are managed by SCIM — delete them in your identity provider** appears.
- **Solution:** Delete those groups in your identity provider.
