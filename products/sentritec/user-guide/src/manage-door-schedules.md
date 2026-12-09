---
title: Manage door schedules
portal: User Admin Portal
section: Doors and access
parent: manage-schedules
order: 1
summary: Set how doors behave on each day of the week.
permission: Schedules
hatnote: Looking to change when people can get in on selected dates? See [Manage access exceptions](manage-access-exceptions.html).
---

## Create a door schedule

Create a door schedule to set how one or more doors behave each day of the week, for example **Unlocked** during office hours. One schedule can apply to many doors. Each time block you add replaces the hours it covers, and every other hour stays **Access Controlled**.

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign the schedule to them. See [Add a door](add-doors.html#add-a-door).

1. Go to **Schedules › Door Schedules**, then click **New Schedule**.
2. In the **New Door Schedule** dialog:
   1. In **Schedule Name**, enter a name, for example `Finance Floor Hours`.
   2. Above the grid, beside **Access Mode**, click the access mode to add, for example **Unlocked**. **Face + PIN** and **Face + Card** are not offered here; select them in **Edit Time Block**.
   3. In the grid, drag along a day from the start time to the end time, for example on **Mon** from 8 AM to 5 PM. To give several days the same hours, drag down across their rows as well, for example from **Mon** to **Fri**.
      Dragging sets times in half-hour steps. Hold Alt while you drag for 15-minute steps.
      *A time block in that access mode appears, and the **Edit Time Block** panel on the right shows its day and times.*

      ![The New Door Schedule dialog: Unlocked marked beside Access Mode, Monday to Friday Unlocked from 8:00 AM to 5:00 PM, and the Monday time block open in Edit Time Block](ui/manage-schedules/create-a-door-schedule/04-new-door-schedule.webp)

   4. (Optional) Repeat the two sub-steps above for each other access mode, for example **Locked** at night. With an access mode selected, click a time block once to change the whole block to that access mode.
   5. (Optional) To set exact times on a time block:
      1. Beside **Access Mode**, click **Edit**, then click the time block.
      2. In **Edit Time Block**, change **Access Mode**, **From** or **To**. Click **Office Hours (8-5)** to set 8:00 AM to 5:00 PM, or **All Day** to set the whole day. To put the hours back to **Access Controlled**, click **Remove** instead.
      3. (Optional) Under **Repeat on these days**, click the letter of each other day to give the same time block.
      4. Click **Apply**.
   6. Click **Assign Doors**, then check each door that follows the schedule. You can also assign doors later.
      To find a door, enter its site, building, floor or door name in **Search by site, building, floor, or door**. Click a site's name to show its doors.
3. Click **Create**.
   *The schedule appears in the list, with the number of its doors in **Doors**, or **None assigned**.*

### Troubleshooting

**Create stays greyed out**
- **Cause:** **Schedule Name** is empty.
- **Solution:** Enter a name in **Schedule Name**.

**A door is greyed out under Assign Doors, with No PIN keypad**
- **Cause:** The schedule uses **Card + PIN**, and the door's reader has no PIN keypad. Once such a door is checked, **Card + PIN** is no longer offered.
- **Solution:** Change the schedule's **Card + PIN** time blocks to another access mode, or give the door another schedule.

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

> **Warning:** Deleting a door schedule cannot be undone. Every door that followed it goes back to **Access Controlled** at all times. A door that was **Locked** at night can then be opened with a credential, and a door that was **Unlocked** needs one.

1. Go to **Schedules › Door Schedules**, then on the schedule's row, click the **Delete schedule** icon (the bin).
   *A dialog asks you to confirm, and says how many doors follow the schedule, if any.*

   ![The Door Schedules list, with the Delete schedule icon on the Office Hours row marked](ui/manage-schedules/delete-a-door-schedule/02-delete-schedule-icon.webp)

2. Click **Delete**.
