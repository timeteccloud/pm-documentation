---
title: Set Door Schedules
portal: User Admin Portal
section: Access control
parent: manage-schedules
order: 1
summary: Set how doors behave on each day of the week.
permission: Schedules
hatnote: Looking to change what doors do on selected dates, such as a public holiday? See [Add Door Exceptions](manage-door-exceptions.html).
checked: live
---

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Door Schedules**, under **Schedules**. Otherwise **New Schedule** and the **Edit schedule** and **Delete schedule** icons do not appear.

## Create a door schedule

Create a door schedule to set how one or more doors behave each day of the week, for example **Unlocked** during office hours. One schedule can apply to many doors. Each time block you add replaces the hours it covers, and every other hour stays **Access Controlled**.

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign the schedule to them. See [Add a door](add-doors.html#add-a-door).

1. Go to **Schedules › Door Schedules**, then click **New Schedule**.
2. In the **New Door Schedule** dialog:
   1. In **Schedule Name**, enter a name, for example `Finance After-Hours`.
   2. Above the grid, beside **Access Mode**, click the access mode to add, for example **Card + PIN**.
   3. In the grid, drag along a day from the start time to the end time, for example on **Mon** from 7 PM to midnight. To give several days the same hours, drag down across their rows as well, for example from **Mon** to **Fri**.
      Dragging sets times in half-hour steps. Hold Alt while you drag for 15-minute steps.
      *A time block in that access mode appears, and **Edit Time Block** on the right shows its day, access mode and times.*
   4. (Optional) Repeat the two sub-steps above for each other access mode, for example **Locked** at night. With an access mode selected, click a time block once to change the whole block to that access mode.
   5. (Optional) To set exact times on a time block:
      1. Beside **Access Mode**, click **Edit**, then click the time block.
      2. In **Edit Time Block**, change **Mode**, **From** or **To**. Click **Office Hours (8-5)** to set 8:00 AM to 5:00 PM, or **All Day** to set the whole day. To put the hours back to **Access Controlled**, click **Remove** instead.
      3. (Optional) Under **Repeat on these days**, check each other day that gets the same time block.
      4. Click **Apply**.
   6. Click **Assign Doors**, then check each door that follows the schedule. Check a site, building or floor to check every door in it. To find a door, enter its name in **Search doors…**. You can also assign doors later.

   ![The New Door Schedule dialog: Card + PIN from 7 PM to 11:59 PM, Monday to Friday, assigned to Finance & Legal Entrance](ui/manage-schedules/create-a-door-schedule/04-new-door-schedule.webp)
3. Click **Create**.

### Troubleshooting

**I click Create and a red message appears under Schedule Name**
- **Cause:** **Schedule Name** is empty.
- **Solution:** Enter a name in **Schedule Name**, then click **Create** again.

**A door is greyed out under Assign Doors, with No PIN keypad**
- **Cause:** The schedule uses **Card + PIN** or **PIN + Card**, and the door's reader has no PIN keypad, for example an **Access Core**. Once such a door is checked, **Card + PIN** and **PIN + Card** are greyed out.
- **Solution:** Change the schedule's **Card + PIN** and **PIN + Card** time blocks to another access mode, or give the door another schedule.

**I click Create and a red message appears at the bottom of the dialog**
- **Cause:** A door you checked already follows another schedule with a time block at the same time on the same day. The message names the schedule and the time.
- **Solution:**
  1. Change the time blocks so they do not overlap, or uncheck the door.
  2. Click **Create** again.

## Edit a door schedule

Edit a door schedule to change its hours or the doors that follow it. The change applies to every door assigned to the schedule.

1. Go to **Schedules › Door Schedules**, then on the schedule's row, click the **Edit schedule** icon (the pencil).

   ![The Door Schedules list, with the Edit schedule icon on the Office Hours row marked](ui/manage-schedules/edit-a-door-schedule/02-edit-schedule-icon.webp)

2. In the **Edit Door Schedule** dialog, change **Schedule Name**, the time blocks or the doors under **Assign Doors**. See [Create a door schedule](#create-a-door-schedule).
3. Click **Save**.
   *A dialog asks you to confirm, and says how many doors the schedule applies to.*
4. Click **Save** to confirm, or **Cancel** to go back to your changes.

## Delete a door schedule

Delete a door schedule when no door needs it any more.

> **Warning:** Deleting a door schedule cannot be undone. A door that follows no other schedule goes back to **Access Controlled** at all times. A door that was **Locked** at night can then be opened with a credential, and a door that was **Unlocked** needs one.

1. Go to **Schedules › Door Schedules**, then on the schedule's row, click the **Delete schedule** icon (the bin).
   *A dialog asks you to confirm, and says how many doors the schedule applies to, if any.*

   ![The Door Schedules list, with the Delete schedule icon on the Office Hours row marked](ui/manage-schedules/delete-a-door-schedule/02-delete-schedule-icon.webp)

2. Click **Delete**.

## Set a door's schedules

Set a door's schedules when its access mode changes through the week, for example **Unlocked** during office hours. A door can follow more than one door schedule. Without one, the door is **Access Controlled** at all times: locked, and a credential opens it during the times its access level allows.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Doors**, under **Doors / Access Levels**. Otherwise the **Edit schedule** icon does not appear.
> - The door schedules must already exist. See [Create a door schedule](#create-a-door-schedule).

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. Click the **Schedule** tab.
3. On the **Door Schedule** card, click the **Edit schedule** icon (the pencil).
4. In the **Edit Door Schedule** dialog, check each schedule the door follows, and uncheck each one it no longer follows. To find a schedule, enter its name in **Search schedules…**. To keep the door **Access Controlled**, uncheck every schedule.
5. Click **Save**.
   ***Calendar View** shows the door's new week.*

The **Door Exceptions** card lists the door exceptions that apply to the door. To change them, click one: the **Door Exceptions** tab of the Schedules page opens. See [Edit a door exception](manage-door-exceptions.html#edit-a-door-exception).

### Troubleshooting

**A schedule is greyed out, with No PIN keypad**
- **Cause:** The schedule uses **Card + PIN** or **PIN + Card**, and the door's entry reader has no PIN keypad, for example an **Access Core**.
- **Solution:** Give the door a schedule that uses neither, or change the schedule. See [Edit a door schedule](#edit-a-door-schedule).

**I click Save and a red message appears in the dialog**
- **Cause:** Two of the checked schedules have time blocks at the same time on the same day, or another schedule on the same reader does. The message names what to change.
- **Solution:**
  1. Uncheck one of the schedules the message names, or change its time blocks. See [Edit a door schedule](#edit-a-door-schedule).
  2. Click **Save** again.
