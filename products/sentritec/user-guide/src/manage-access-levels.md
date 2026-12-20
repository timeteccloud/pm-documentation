---
title: Add and Modify Access Levels
portal: User Admin Portal
section: Access control
order: 1
summary: Create access levels, set their hours, doors and user groups, and delete the ones you no longer need.
permission: Doors / Access Levels
checked: live
---

## Create an access level and its schedule

Create an access level to give user groups a set of doors, at the times it allows. Most organisations need three or four, for example one for each floor and one for the facilities team.

> **Important:** Prerequisites:
> - The doors must already exist. See [Add a door](add-doors.html#add-a-door).
> - To assign user groups now, the groups must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).

1. Go to **Doors / Access Levels › Access Levels**, then click **New Level**.
2. In the **New Access Level** dialog:
   1. In **Name**, enter a name for the level, for example `Finance & Legal Floor`.
   2. Drag along a day's row from the start time to the end time, for example Mon from 8 AM to 7 PM. Dragging sets times in 15-minute steps.
      *An **Access Granted** time block appears, and **Edit Time Block** on the right shows its day and times.*

      An access level has one time block, the same on every day it applies. Dragging on another day adds that day, and every day already added takes the new times.
   3. (Optional) To set exact times or more days, in **Edit Time Block**:
      1. Change **From** and **To**, or click **Office Hours (8-5)** or **All Day**.
      2. Under **Applies on these days**, click the letter of each other day the level applies on.
      3. Click **Apply**.

      To take one day out, click its time block, then click **Remove**.
   4. Click **Assign Doors**, then check each door the level covers. To find a door, enter its site, building, floor or name in **Search by site, building, floor, or door**.
   5. (Optional) Click **Assign User Groups**, then check each user group that gets this level, for example **Finance**. To find a group, enter its name in **Search by group name**.

   ![The New Access Level dialog for Finance & Legal Floor: weekdays 8 AM to 7 PM, two doors and the Finance group](ui/manage-doors-and-access-levels/create-an-access-level/06-new-access-level.webp)
3. Click **Create**.

**Next:** if you assigned no user group, give one the level. Until then it shows **Unused** in the **User Groups** column and opens no door. See [Change an access level's doors or user groups](#change-an-access-level-s-doors-or-user-groups).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** **Name** is empty, or no door is checked. The field or the **Assign Doors** card is outlined in red, with **Name is required.** or **At least one door is required.**
- **Solution:**
  1. Enter the **Name**, or check at least one door under **Assign Doors**.
  2. Click **Create** again.

**The dialog says Nothing granted — members of this level cannot enter at any time.**
- **Cause:** The level has no time block.
- **Solution:** Drag along at least one day's row.

## View an access level

View an access level to see its user groups, its doors by floor and its hours on one screen.

1. Go to **Doors / Access Levels › Access Levels**.
2. On the level's row, click the **More actions** icon (the three dots), then click **View details**.
   *A dialog named after the level opens, with **Groups**, **Doors**, **Last Modified** and **Schedule**. To change the level, click **Edit**.*

   ![The Access Levels tab with Finance & Legal Floor, HR & People Ops Floor and Facilities — All Doors, and the More actions menu open on Finance & Legal Floor: View details, Edit and Delete](ui/manage-doors-and-access-levels/view-an-access-level/02-row-menu.webp)

## Change an access level's doors or user groups

Change a level's doors or user groups when who can access which doors changes. There are three ways:

- [In the access level](#edit-an-access-level): its name, hours, doors and user groups together.
- From the door: the levels that cover one door. See [Edit a door](look-after-doors.html#edit-a-door).
- From the user group: the levels one group has. See [Edit a user group](manage-user-groups.html#edit-a-user-group).

> **Warning:** Taking a door out of a level, or a level away from a group, stops those users opening the door straight away. They can still open it if another of their access levels also covers it.

## Edit an access level

Edit an access level when its name, hours, doors or user groups change.

> **Warning:** Unchecking a door or a user group stops those users opening the door straight away, unless another of their access levels also covers it.

1. Go to **Doors / Access Levels › Access Levels**.
2. On the level's row, click the **More actions** icon (the three dots), then click **Edit**.
3. In the **Edit Access Level** dialog, change the **Name**, the time block, the doors or the user groups. See [Create an access level and its schedule](#create-an-access-level-and-its-schedule).

   A note under **Name** appears when other access levels share this level's hours. Changing the time block changes their hours too.

4. Click **Save**.

## Delete an access level

Delete an access level when no user group needs it any more.

> **Warning:** Deleting an access level cannot be undone. The user groups that had it no longer have access to its doors through it.

1. Go to **Doors / Access Levels › Access Levels**.
2. On the level's row, click the **More actions** icon (the three dots), then click **Delete**.
3. In the **Delete Access Level** dialog, click **Delete Level**.
