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
> - Your admin role must include **Edit** on **Access Levels**, under **Doors / Access Levels**. Otherwise **New Level** does not appear.
> - The doors must already exist. See [Add a door](add-doors.html#add-a-door).
> - To assign user groups now, the groups must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).
> - To assign user groups now, your admin role must also include **Bind Access Levels**, under **Users**. Otherwise the level is not created.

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

**A red message says You do not have permission to bind access levels to user groups.**
- **Cause:** You checked user groups under **Assign User Groups**, and your admin role does not include **Bind Access Levels**.
- **Solution:** Uncheck the user groups, then click **Create** again. To assign them later, ask an admin whose role includes **Bind Access Levels**.

**A red message says a device would need more schedules than it can hold, or a user would have more schedules than the device accepts**
- **Cause:** The level adds more schedules to a door's device than the device can hold. The message names the device, and the user if there is one.
- **Solution:**
  1. Give the level the same hours as an existing access level, or take that device's doors out of this level or another level.
  2. Click **Create** again.

## Change an access level's doors or user groups

Change a level's doors or user groups when who can access which doors changes. There are three ways:

- [In the access level](#edit-an-access-level): its name, hours, doors and user groups together.
- From the door: the levels that cover one door. See [Edit a door](look-after-doors.html#edit-a-door).
- From the user group: the levels one group has. See [Edit a user group](manage-user-groups.html#edit-a-user-group).

> **Warning:** Taking a door out of a level, or a level away from a group, stops those users opening the door straight away. They can still open it if another of their access levels also covers it.

## Edit an access level

Edit an access level when its name, hours, doors or user groups change.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Access Levels**, under **Doors / Access Levels**. Otherwise **Edit** does not appear in the **More actions** menu.
> - To change the level's user groups, your admin role must also include **Bind Access Levels**, under **Users**. Otherwise the change is not saved.

> **Warning:** Unchecking a door or a user group stops those users opening the door straight away, unless another of their access levels also covers it.

1. Go to **Doors / Access Levels › Access Levels**. To check a level's groups, doors and hours first, click **View details** in its **More actions** menu.
2. On the level's row, click the **More actions** icon (the three dots), then click **Edit**.
3. In the **Edit Access Level** dialog, change the **Name**, the time block, the doors or the user groups. See [Create an access level and its schedule](#create-an-access-level-and-its-schedule).

   A note under **Name** appears when other access levels share this level's hours. Changing the time block changes their hours too.

4. Click **Save**.

### Troubleshooting

**A red message appears when I click Save**
- **Cause:** The save is refused. The message says one of these:
  - **You do not have permission to bind access levels to user groups.** You changed the user groups, and your admin role does not include **Bind Access Levels**.
  - A device would need more schedules than it can hold, or a user would have more schedules than the device accepts. The message names the device.
- **Solution:**
  1. For the permission message, put the user groups back as they were. To change them, ask an admin whose role includes **Bind Access Levels**.
  2. For a device message, give the level an existing level's hours, or take that device's doors out of this level or another one.
  3. Click **Save** again.

## Delete an access level

Delete an access level when no user group needs it any more.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Access Levels**, under **Doors / Access Levels**. Otherwise **Delete** does not appear in the **More actions** menu.

> **Warning:** Deleting an access level cannot be undone. The user groups that had it no longer have access to its doors through it.

1. Go to **Doors / Access Levels › Access Levels**.
2. On the level's row, click the **More actions** icon (the three dots), then click **Delete**.
3. In the **Delete Access Level** dialog, click **Delete Level**.
