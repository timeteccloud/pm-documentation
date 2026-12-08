---
title: Manage schedules
portal: User Admin Portal
section: Doors and access
order: 2
summary: Set how each door behaves through the week, change doors and access levels on selected dates, and keep the holiday calendars those changes can follow.
---

The Schedules page sets when your doors are open, when they need a credential and when they stay shut. To open it, click **Schedules** in the side menu. The page has four tabs: **Door Schedules**, **Door Exceptions**, **Access Exceptions** and **Holidays**.

Without a schedule, a door stays locked. Users unlock it with their credential, during the times their access level allows. This is called **Access Controlled**. A door schedule changes that through the week, one time block at a time. Each time block has one access mode:

| Access mode | What the door does |
| --- | --- |
| **Access Controlled** | The door stays locked. A user unlocks it with a valid credential, such as a keycard, a PIN or their face. |
| **Unlocked** | The door is open. Anyone walks through, with no credential. |
| **Locked** | The door stays locked for everyone, even a user whose access level includes the door. |
| **Card + PIN** | The user taps a keycard, then enters their PIN. |
| **Face + PIN** | The user shows their face to the reader, then enters their PIN. |
| **Face + Card** | The user shows their face to the reader, then taps a keycard. |

A door opens for a user only when its schedule and the user's access level both allow it. See [How door access works](how-door-access-works.html).

Apart from [an override](manage-doors-and-access-levels.html#override-a-door-s-schedule), [**Unlock all doors**](manage-doors-and-access-levels.html#unlock-every-door) or [a lockdown](manage-doors-and-access-levels.html#activate-and-release-a-lockdown), one of these sets what a door does on any date:

1. A **door exception** for that door on that date. Its time blocks replace the door schedule for the whole day.
2. Otherwise, the **door schedule** the door is assigned to, for that day of the week.
3. Otherwise, **Access Controlled** all day.

A user opens a door with a credential only when both of these allow it at that moment:

- the door is in an access mode that needs a credential: **Access Controlled**, **Card + PIN**, **Face + PIN** or **Face + Card**
- the user's access level is **Access Granted**

For example, Ali Rahman is in the Finance group, which has the **Finance & Legal Floor** access level. If the floor's door is **Access Controlled** from 8:00 AM to 8:00 PM, and the access level grants access from 9:00 AM to 6:00 PM, Ali's keycard opens the door from 9:00 AM to 6:00 PM.

An **Unlocked** door opens for anyone, with no credential. A **Locked** door opens for no one.

An **access exception** changes when an access level grants access, on selected dates. A **holiday** changes nothing on its own: it gives a door exception or an access exception the dates to run on.

## Before you begin

You need:

- **Full Access Admin**, or a role that includes permission on **Schedules**. If you are not sure, ask your Full Access Admin.
- doors already added to Sentritec One, to assign a door schedule or a door exception to. See [Manage doors and access levels](manage-doors-and-access-levels.html).

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Door schedules

### Create a door schedule

Create a door schedule to set how one or more doors behave each day of the week, for example **Unlocked** during office hours. One schedule can apply to many doors.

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

#### Good to know

- A new time block replaces the hours it covers. Click **Remove** in **Edit Time Block** to put a time block's hours back to **Access Controlled**.
- With an access mode selected, click a time block once to change the whole block to that access mode.
- In the New Door Schedule and New Door Exception dialogs, dragging sets times in half-hour steps. Hold Alt while you drag for 15-minute steps.
- **Face + PIN** and **Face + Card** are not beside **Access Mode** above the grid. Select them in the **Access Mode** list of **Edit Time Block**.
- A door whose reader has no PIN keypad cannot take a schedule that uses **Card + PIN**. Under **Assign Doors**, such a door is greyed out with **No PIN keypad**. Once such a door is checked, **Card + PIN** is no longer offered.
- A schedule with no doors shows **None assigned** in **Doors**. You can assign doors later. See [Edit a door schedule](#edit-a-door-schedule).

### Edit a door schedule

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

### Delete a door schedule

Delete a door schedule when no door needs it any more.

> **Warning:** Deleting a door schedule cannot be undone. Every door that followed it goes back to **Access Controlled** at all times: a door that was **Locked** at night can then be opened with a credential, and a door that was **Unlocked** needs one.

1. Click **Schedules › Door Schedules**.
   *The list of door schedules appears.*
2. On the schedule's row, click the **Delete schedule** icon (the bin).
   *The Delete "Finance Floor Hours"? dialog opens. If the schedule applies to doors, it says how many, for example **Currently applied to 4 doors.***

   ![The Door Schedules list, with the Delete schedule icon on the Office Hours row marked](ui/manage-schedules/delete-a-door-schedule/02-delete-schedule-icon.webp)

3. Click **Delete**.
   *The message **Schedule "Finance Floor Hours" deleted** appears, and the schedule leaves the list.*

## Door exceptions

### Create a door exception

A door exception sets what selected doors do on selected dates, in place of their door schedule. Use one for a public holiday, a renovation or an open day. On every other date the door schedule applies again, so there is nothing to undo afterwards.

> **Important:** Before you begin:
> - To take the dates from a holiday calendar, the calendar must exist. See [Import a holiday calendar](#import-a-holiday-calendar).

1. Click **Schedules › Door Exceptions › New Exception**.
   *The New Door Exception dialog opens.*
2. In **Exception name**, enter a name, for example `Office Renovation`.
3. Under **Date source**, select where the dates come from:
   - **Custom dates**: on the calendar, click the first date, then the last date. Every date between them is selected. To add or remove one date on its own, hold Ctrl (Cmd on a Mac) and click it.
   - **Holiday Calendar**: in **Holiday calendar**, select the calendar. The exception runs on every Active holiday in it, and the number of Active holidays appears under the list.

   *The grid shows one row per date. Each row starts **Locked** all day.*

   ![The New Door Exception dialog for Office Renovation: three custom dates selected on the calendar, and one Locked row for each date](ui/manage-schedules/create-a-door-exception/04-new-door-exception.webp)

4. Leave the rows **Locked**, or change them the same way as a door schedule: click an access mode beside **Access Mode**, then drag along a row. See [Create a door schedule](#create-a-door-schedule).
   To give every date the same time block, click the time block, check **Apply to all selected dates** in **Edit Time Block**, then click **Apply**.
5. Click **Apply to doors**, then check each door the exception applies to.
   Check a site, building or floor to check every door in it.
6. Click **Create**.
   *The dialog closes and the message **Exception "Office Renovation" saved · 3 dates · 2 doors** appears. The exception appears in the list.*

**Exception name**, at least one date and at least one door are required. **Create** stays greyed out until all three are set.

#### Good to know

- A door exception sets the door for the whole of each of its dates, from 12:00 AM to 11:59 PM. Hours you do not change stay **Locked**.
- **Remove** in **Edit Time Block** puts a time block's hours to **Access Controlled**, not **Locked**.
- An exception that follows a holiday calendar follows changes to it. A holiday added to the calendar later adds its date to the exception, and a holiday turned off removes it. See [Turn a holiday off or on](#turn-a-holiday-off-or-on).
- When a custom date falls on a holiday, a note under the calendar names it, for example **Falls on Christmas Day**.
- In the list, **Effect** and **Time** sum up the exception in one access mode and one time range. Click the **Edit exception** icon to see every time block.
- Do not give two door exceptions the same door on the same date.

### Edit a door exception

1. Click **Schedules › Door Exceptions**.
   *The list of door exceptions appears.*
2. On the exception's row, click the **Edit exception** icon (the pencil).
   *The Edit Door Exception dialog opens with the exception's name, dates, time blocks and doors.*

   ![The Door Exceptions list, with the Edit exception icon on the first row marked](ui/manage-schedules/edit-a-door-exception/02-edit-exception-icon.webp)

3. Change any of them, the same way as in [Create a door exception](#create-a-door-exception).
4. Click **Save**.
   *The dialog closes and the message **Exception "Office Renovation" updated** appears, with the number of dates and doors.*

To find an exception, enter its name in **Search door exceptions…**, or select a date under **Date / Holiday**. The list then shows the exceptions whose dates run across that date. Point at the number in **Doors** to see the doors' names.

### Delete a door exception

> **Warning:** Deleting a door exception cannot be undone. On its dates, its doors follow their door schedule again.

1. Click **Schedules › Door Exceptions**.
   *The list of door exceptions appears.*
2. On the exception's row, click the **Delete exception** icon (the bin).
   *The Delete "Office Renovation"? dialog opens.*

   ![The Door Exceptions list, with the Delete exception icon on the first row marked](ui/manage-schedules/delete-a-door-exception/02-delete-exception-icon.webp)

3. Click **Delete**.
   *The message **Exception "Office Renovation" deleted** appears, and the exception leaves the list.*

## Access exceptions

### Create an access exception

An access exception changes when access levels let their user groups in, on selected dates. Use one when the doors of an access level are closed for work, or open for shorter hours. It affects every door in the access levels you check. On each of its dates, the access levels you check grant access only in the exception's **Access Granted** windows. Every other hour of that date is **No Access**.

For example, an access exception on **Finance & Legal Floor** for one date, with one window from 9:00 AM to 5:00 PM, lets Ali Rahman open its doors that day only between those times.

> **Important:** Before you begin:
> - At least one access level must exist. See [Manage doors and access levels](manage-doors-and-access-levels.html).

1. Click **Schedules › Access Exceptions › New Exception**.
   *The New Access Exception dialog opens.*
2. In **Exception name**, enter a name, for example `Gym Refurbishment`.
3. Under **Date source**, select the dates, the same way as for a door exception: **Custom dates** or **Holiday Calendar**. See [Create a door exception](#create-a-door-exception).
   *The grid shows one row per date. Each row starts **No Access** all day.*
4. On each date that needs access, drag along the row from the start time to the end time.
   *An **Access Granted** window appears.*
5. (Optional) To set exact times, click the window, then in **Edit Time Block** change **From** and **To**. To give every date the same window, check **Apply to all selected dates**. Click **Apply**.

   ![The New Access Exception dialog for Gym Refurbishment: three dates, an Access Granted window from 9:00 AM to 5:00 PM on the first, and Lobby & Reception checked under Apply to access levels](ui/manage-schedules/create-an-access-exception/05-new-access-exception.webp)

6. Click **Apply to access levels**, then check each access level the exception applies to.
   To find an access level, enter its name in **Filter…**.
7. Click **Save**.
   *The dialog closes and the message **Access exception "Gym Refurbishment" saved · 1 access level** appears. The exception appears in the list.*

**Exception name**, at least one date, at least one **Access Granted** window and at least one access level are required. **Save** stays greyed out until all four are set.

> **Important:** A date left at **No Access** keeps every user of those access levels out all day.

#### Good to know

- Windows on one row that overlap or touch join into one window. In the New Access Exception dialog, dragging sets times in 15-minute steps.
- To delete one window, click it, then click **Remove** in **Edit Time Block**. To delete every window, click **Clear schedule** under the grid.
- An access exception changes only the access level's hours. The door still follows its door schedule and door exceptions.

### Edit an access exception

1. Click **Schedules › Access Exceptions**.
   *The list of access exceptions appears.*
2. On the exception's row, click the **Edit access exception** icon (the pencil).
   *The Edit Access Exception dialog opens with the exception's name, dates, windows and access levels.*

   ![The Access Exceptions list, with the Edit access exception icon on the first row marked](ui/manage-schedules/edit-an-access-exception/02-edit-access-exception-icon.webp)

3. Change any of them, the same way as in [Create an access exception](#create-an-access-exception).
4. Click **Save**.
   *The dialog closes and the message **Access exception "Gym Refurbishment" updated** appears, with the number of access levels.*

### Delete an access exception

> **Warning:** Deleting an access exception cannot be undone. On its dates, its access levels grant access in their own hours again.

1. Click **Schedules › Access Exceptions**.
   *The list of access exceptions appears.*
2. On the exception's row, click the **Delete access exception** icon (the bin).
   *The Delete "Gym Refurbishment"? dialog opens.*

   ![The Access Exceptions list, with the Delete access exception icon on the first row marked](ui/manage-schedules/delete-an-access-exception/02-delete-access-exception-icon.webp)

3. Click **Delete**.
   *The message **Access exception "Gym Refurbishment" deleted** appears, and the exception leaves the list.*

## Holidays

The **Holidays** tab shows one holiday calendar for one year. Select the calendar and the year in the two lists above the table. Click **Year** to see the twelve months with each holiday marked, and **List** to go back to the table.

### Import a holiday calendar

A holiday calendar is a named list of holidays for one place, such as one office. Import one to start from a country's public holidays, then remove the days your organisation does not observe.

1. Click **Schedules › Holidays › Import Calendar**.
   *The New Holiday Calendar dialog opens.*
2. In **Calendar name**, enter a name for the place, for example `Penang Office`. **Calendar name** is required.
3. Select the **Country** and the **Year**.
4. (Optional) In **State / Region**, select a state to add its state holidays. **National only** is selected by default.
   *Under **Holidays**, one row appears for each holiday. A holiday that lasts two days has two rows.*

   ![The New Holiday Calendar dialog: Penang Office, Malaysia, National only, 2027, with the first holidays listed](ui/manage-schedules/import-a-holiday-calendar/03-new-holiday-calendar.webp)

5. (Optional) Change the list before you create it:
   - Change a holiday's name or date in its row.
   - Check **Repeat** for a holiday on the same date every year. It is already checked for holidays such as New Year's Day, and unchecked for holidays whose date moves.
   - Turn off **Status** for a holiday your organisation works on, so that no exception runs on it.
   - Click the **x** at the end of a row to leave that holiday out.
6. Click **Create**. The button shows how many holidays it creates, for example **Create (15)**.
   *The dialog closes and the message **Calendar "Penang Office" created with 15 holidays** appears. The **Holidays** tab shows the new calendar.*

#### Good to know

- A row with an empty name or date is outlined in red and is not created.
- **State / Region** is greyed out for a country with no state holidays.
- To start the same dialog from the calendar list, select **+ New Calendar** in it.
- A holiday calendar cannot be renamed or deleted.

### Add a holiday

Add a holiday by hand for a day the import does not include, such as a company day off.

1. Click **Schedules › Holidays**.
   *The holidays of the first calendar appear.*
2. In the calendar list above the table, select the calendar, for example **HQ Kuala Lumpur**.
3. Click **Add Holiday**.
   *The Add Holiday dialog opens.*
4. (Optional) In **Calendars**, select each calendar the holiday belongs to. The calendar on screen is already selected. **Calendars** appears only when you have more than one calendar.
5. In **Name**, enter the holiday's name, for example `Company Day`.

   ![The Add Holiday dialog, with Company Day entered in Name](ui/manage-schedules/add-a-holiday/05-add-holiday-dialog.webp)

6. In **Date**, enter the date.
7. Leave **Repeats on this date every year** on for a holiday on the same date each year. Turn it off for a one-off day.
8. Leave **Active · Apply on Holiday Exception** on, so that exceptions that follow the calendar run on this date.
9. Click **Create**.
   *The dialog closes and the message **Holiday "Company Day" added** appears. With two or more calendars selected, the message reads **Holiday "Company Day" added to 2 calendars**.*

**Name** and **Date** are required. A required field left empty is outlined in red when you click **Create**.

> **Note:** Each calendar you select gets its own copy of the holiday. Editing one copy later does not change the others.

### Turn a holiday off or on

Turn a holiday off when your organisation works on that day this year. The holiday stays in the calendar, but no exception runs on it.

1. Click **Schedules › Holidays**.
2. Select the calendar and the year above the table.
3. On the holiday's row, turn off the switch under **Status**.
   *The holiday becomes Inactive. Door exceptions and access exceptions that follow this calendar no longer run on its date.*

   ![The Holidays tab, with the Status switch on the New Year's Day row marked](ui/manage-schedules/turn-a-holiday-off-or-on/03-status-switch.webp)

To turn the holiday back on, turn on the switch.

### Edit a holiday

1. Click **Schedules › Holidays**.
2. Select the calendar and the year above the table.
3. On the holiday's row, click the **Edit holiday** icon (the pencil).
   *The Edit Holiday dialog opens.*

   ![The Holidays tab, with the Edit holiday icon on the New Year's Day row marked](ui/manage-schedules/edit-a-holiday/03-edit-holiday-icon.webp)

4. Change **Name**, **Date** or the switches. With more than one calendar, you can select another **Calendar** to move the holiday to.
5. Click **Save**.
   *The message **Holiday "Company Day" updated** appears. If you moved the holiday, the tab shows its new calendar.*

### Delete a holiday

> **Warning:** Deleting a holiday cannot be undone. Exceptions that follow its calendar no longer run on its date. Exceptions with **Custom dates** on that date stay in place.

1. Click **Schedules › Holidays**.
2. Select the calendar and the year above the table.
3. On the holiday's row, click the **Delete holiday** icon (the bin).
   *The Delete "Company Day"? dialog opens.*

   ![The Holidays tab, with the Delete holiday icon on the New Year's Day row marked](ui/manage-schedules/delete-a-holiday/03-delete-holiday-icon.webp)

4. Click **Delete**.
   *The message **Holiday "Company Day" deleted** appears, and the holiday leaves the list.*

To stop exceptions running on a holiday for now, without deleting it, see [Turn a holiday off or on](#turn-a-holiday-off-or-on).
