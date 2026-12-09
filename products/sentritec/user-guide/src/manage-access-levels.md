---
title: Manage access levels
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 4
summary: Create access levels, and set their doors and user groups.
permission: Doors / Access Levels
---

## Create an access level

Create an access level to give user groups a set of doors, at the times it allows. Most organisations need three or four, for example All Staff, After Hours, Contractors and Facilities.

> **Important:** Prerequisites:
> - The doors must already be on a floor. See [Add a door](add-doors.html#add-a-door).
> - To assign user groups now, the groups must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).

1. Go to **Doors / Access Levels › Access Levels**, then click **New Level**.
2. In the **New Access Level** dialog:
   1. In **Name**, enter a name for the level, for example `Finance Office Hours`.
   2. Drag across a day's row from the start time to the end time, for example Mon from 9 AM to 6 PM. To give several days the same hours, drag down across their rows. A level with no time block opens no door at any hour. A new drag on a day replaces that day's time block. Hold Alt while you drag for 15-minute steps.
      *The time block appears in green as **Access Granted**.*
   3. (Optional) To set exact times, click the time block. Under **Edit Time Block**, change **From** and **To**, or click **Office Hours (8-5)** or **All Day**. To copy the block to other days, click them under **Repeat on these days**. Click **Apply**, or **Remove** to remove the block.
   4. Click **Assign Doors**, then check each door the level covers. To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**. You can also click a site to see its doors.
   5. (Optional) Click **Assign User Groups**, then check each user group that gets this level, for example **Finance**.

   ![The New Access Level dialog: Finance Office Hours with Access Granted from 9 AM to 6 PM on Mon to Fri, and Finance & Legal Entry checked under Assign Doors](ui/manage-doors-and-access-levels/create-an-access-level/06-new-access-level.webp)

3. Click **Create**.
   *The level appears in the Access Levels list. To see its doors, point at the number in its **Doors** column.*

**Next:** if you assigned no user group, give one the level. Until then it shows **Unused** in the **User Groups** column and opens no door. See [Change an access level's doors or user groups](#change-an-access-level-s-doors-or-user-groups).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** **Name** is empty, or no door is checked. The field or the **Assign Doors** card is outlined in red.
- **Solution:**
  1. Enter the **Name**, or check at least one door under **Assign Doors**.
  2. Click **Create** again.

## Change an access level's doors or user groups

Change a level's doors or user groups when who can open which doors changes. An access level cannot be edited or deleted once it is created. Instead, change a level's doors from each door, and its user groups from each group.

> **Warning:** Taking a door out of a level, or a level away from a group, stops those users opening the door straight away. They can still open it if another of their access levels also covers it.

1. Do one of the following:

   ### Option A: Add a door to an access level, or take it out
   1. Go to **Doors / Access Levels › Doors**, then click the door's name.
   2. On the **Door Details** card, click the **Edit door** icon (the pencil).
   3. In the **Edit door** dialog, under **Assign Access Level**, check the level to add the door to it. Uncheck it to take the door out.
   4. Click **Save**.
      *The level's count in the **Doors** column of the Access Levels list changes.*

   ### Option B: Give a user group an access level, or take it away
   1. Go to **Users › Group**, then click the **Edit group members** icon (the pencil) on the group's row.
   2. In the **Edit Group** dialog, under **Assign Access Levels**, check or uncheck the level.
   3. Click **Save**.
      *The group's members can open the level's doors at its times, or can no longer.*

   For the full steps, see [Edit a user group](manage-user-groups.html#edit-a-user-group).
