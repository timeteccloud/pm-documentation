---
title: Manage access levels
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 4
summary: Create an access level and change an access level's doors or user groups.
permission: Doors / Access Levels
---

## Create an access level

An access level gives its user groups the doors it covers, at the times it allows. Most organisations need three or four, for example All Staff, After Hours, Contractors and Facilities.

> **Important:** Prerequisites:
> - The doors must already be on a floor. See [Add a door](add-doors.html#add-a-door).
> - To assign user groups now, the groups must already exist. See [Create a user group](manage-users-and-user-groups.html#create-a-user-group).

1. Click **Doors / Access Levels › Access Levels**.
   *The list of access levels appears.*
2. Click **New Level**.
   *The New Access Level dialog opens. Every hour of every day starts as **No Access**.*
3. In **Name**, enter a name for the level, for example `Finance Office Hours`.
4. Drag across a day's row from the start time to the end time, for example Mon from 9 AM to 6 PM.
   *The time block appears in green as **Access Granted**. To give several days the same hours, drag down across their rows, for example from Mon to Fri.*
5. (Optional) To set exact times, click the time block, then change **From** and **To** under **Edit Time Block**, or click **Office Hours (8-5)** or **All Day**. To copy the block to other days, click them under **Repeat on these days**. Click **Apply**.
6. Click **Assign Doors**, then check each door the level covers.
   To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**, or click a site to see its doors.

   ![The New Access Level dialog: Finance Office Hours with Access Granted from 9 AM to 6 PM on Mon to Fri, and Finance & Legal Entry checked under Assign Doors](ui/manage-doors-and-access-levels/create-an-access-level/06-new-access-level.webp)

7. (Optional) Click **Assign User Groups**, then check each user group that gets this level, for example **Finance**.
8. Click **Create**.
   *The dialog closes and the message **Access Level "Finance Office Hours" added — bound to 1 group** appears. The level appears in the Access Levels list.*

**Name** and at least one door are required. If one is missing, the field or the **Assign Doors** card is outlined in red and the level is not created.

> **Note:** A level with no time block opens no door at any hour. A level with no user group shows **Unused** in the **User Groups** column and opens no door for anyone.

### Good to know

- To remove a time block, click it, then click **Remove** under **Edit Time Block**.
- A new drag on a day replaces that day's time block.
- Drag edges move in half-hour steps. Hold Alt while you drag for 15-minute steps.
- In the Access Levels list, point at a number in the **Doors** column to see the door names. To find a level, enter its name in **Search access levels…**.

## Change an access level's doors or user groups

An access level cannot be edited or deleted once it is created. Instead, change a level's doors from each door, and its user groups from each group.

1. Do one of the following:

   ### Option A: Add a door to an access level, or take it out
   1. Click **Doors / Access Levels**, then click the door's name.
      *The door's page opens.*
   2. On the **Door Details** card, click the **Edit door** icon (the pencil).
      *The Edit door dialog opens.*
   3. Under **Assign Access Level**, check the level to add the door to it, or uncheck it to take the door out.

      ![The Edit door dialog for Finance & Legal Entry, with the Assign Access Level card marked](ui/manage-doors-and-access-levels/change-an-access-levels-doors-or-user-groups/03-assign-access-level.webp)

   4. Click **Save**.
      *The message **Door "Finance & Legal Entry" updated** appears. The level's count in the **Doors** column changes.*

   ### Option B: Give a user group an access level, or take it away
   1. Click **Users › Group**, then click the **Edit group members** icon (the pencil) on the group's row.
      *The Edit Group dialog opens.*
   2. Under **Assign Access Levels**, check or uncheck the level.
   3. Click **Save**.
      *The group's members can open the level's doors at its times, or can no longer.*

   For the full steps, see [Edit a user group](manage-users-and-user-groups.html#edit-a-user-group).

> **Warning:** Taking a door out of a level, or a level away from a group, stops those users opening the door straight away, unless another of their access levels also covers it.
