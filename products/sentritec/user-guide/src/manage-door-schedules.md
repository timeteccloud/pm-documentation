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

Create a door schedule to set how one or more doors behave each day of the week, for example **Unlocked** during office hours. One schedule can apply to many doors.

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign the schedule to them. See [Add a door](add-doors.html#add-a-door).

1. Click **Schedules › Door Schedules › New Schedule**.
   *The New Door Schedule dialog opens. Every day shows one **Access Controlled** time block, from 12:00 AM to 11:59 PM.*
2. In **Schedule Name**, enter a name, for example `Finance Floor Hours`. **Schedule Name** is required, and **Create** stays greyed out until you enter it.
3. Above the grid, beside **Access Mode**, click the access mode to add, for example **Unlocked**.
4. In the grid, drag along a day from the start time to the end time, for example on **Mon** from 8 AM to 5 PM.
   *A time block in that access mode appears, and the **Edit Time Block** panel on the right shows its day and times.*
   To give several days the same hours, drag down across their rows as well, for example from **Mon** to **Fri**.

   ![The New Door Schedule dialog: Unlocked marked beside Access Mode, Monday to Friday Unlocked from 8:00 AM to 5:00 PM, and the Monday time block open in Edit Time Block](ui/manage-schedules/create-a-door-schedule/04-new-door-schedule.webp)

5. (Optional) Repeat steps 3 and 4 for each other access mode, for example **Locked** at night.
6. (Optional) To set exact times on a time block:
   1. Beside **Access Mode**, click **Edit**.
   2. Click the time block.
      *The **Edit Time Block** panel shows the time block.*
   3. Change **Access Mode**, **From** or **To**. Click **Office Hours (8-5)** to set 8:00 AM to 5:00 PM, or **All Day** to set the whole day.
   4. (Optional) Under **Repeat on these days**, click the letter of each other day to give the same time block.
   5. Click **Apply**.
      *The time block changes in the grid.*
7. Click **Assign Doors**, then check each door that follows the schedule.
   To find a door, enter its site, building, floor or door name in **Search by site, building, floor, or door**. Click a site's name to show its doors.
8. Click **Create**.
   *The dialog closes and the message **Schedule "Finance Floor Hours" saved · applied to 4 doors** appears. The schedule appears in the list, with the number of doors in **Doors**.*

### Good to know

- A new time block replaces the hours it covers. Click **Remove** in **Edit Time Block** to put a time block's hours back to **Access Controlled**.
- With an access mode selected, click a time block once to change the whole block to that access mode.
- In the New Door Schedule and New Door Exception dialogs, dragging sets times in half-hour steps. Hold Alt while you drag for 15-minute steps.
- **Face + PIN** and **Face + Card** are not beside **Access Mode** above the grid. Select them in the **Access Mode** list of **Edit Time Block**.
- A door whose reader has no PIN keypad cannot take a schedule that uses **Card + PIN**. Under **Assign Doors**, such a door is greyed out with **No PIN keypad**. Once such a door is checked, **Card + PIN** is no longer offered.
- A schedule with no doors shows **None assigned** in **Doors**. You can assign doors later. See [Edit a door schedule](#edit-a-door-schedule).

## Edit a door schedule

Edit a door schedule to change its hours or the doors that follow it. The change applies to every door assigned to the schedule.

1. Click **Schedules › Door Schedules**.
   *The list of door schedules appears.*
2. On the schedule's row, click the **Edit schedule** icon (the pencil).
   *The Edit Door Schedule dialog opens with the schedule's name, time blocks and doors.*

   ![The Door Schedules list, with the Edit schedule icon on the Office Hours row marked](ui/manage-schedules/edit-a-door-schedule/02-edit-schedule-icon.webp)

3. Change **Schedule Name**, the time blocks or the doors under **Assign Doors**, the same way as in [Create a door schedule](#create-a-door-schedule).
4. Click **Save**.
   *The Save changes to "Finance Floor Hours"? dialog opens. It says how many doors the schedule applies to.*
5. Click **Save**.
   *Both dialogs close and the message **Schedule "Finance Floor Hours" updated** appears.*

To go back to your changes without saving them, click **Cancel** in the Save changes dialog.

## Delete a door schedule

Delete a door schedule when no door needs it any more.

> **Warning:** Deleting a door schedule cannot be undone. Every door that followed it goes back to **Access Controlled** at all times: a door that was **Locked** at night can then be opened with a credential, and a door that was **Unlocked** needs one.

1. Click **Schedules › Door Schedules**.
   *The list of door schedules appears.*
2. On the schedule's row, click the **Delete schedule** icon (the bin).
   *The Delete "Finance Floor Hours"? dialog opens. If the schedule applies to doors, it says how many, for example **Currently applied to 4 doors.***

   ![The Door Schedules list, with the Delete schedule icon on the Office Hours row marked](ui/manage-schedules/delete-a-door-schedule/02-delete-schedule-icon.webp)

3. Click **Delete**.
   *The message **Schedule "Finance Floor Hours" deleted** appears, and the schedule leaves the list.*
