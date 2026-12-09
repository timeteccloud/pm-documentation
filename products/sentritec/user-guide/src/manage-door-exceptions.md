---
title: Manage door exceptions
portal: User Admin Portal
section: Doors and access
parent: manage-schedules
order: 2
summary: Change what doors do on selected dates, such as a holiday or an open day.
permission: Schedules
---

## Create a door exception

A door exception sets what selected doors do on selected dates, in place of their door schedule. Use one for a public holiday, a renovation or an open day. On every other date the door schedule applies again, so there is nothing to undo afterwards.

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign the exception to them. See [Add a door](add-doors.html#add-a-door).
> - To take the dates from a holiday calendar, the calendar must exist. See [Import a holiday calendar](manage-holidays.html#import-a-holiday-calendar).

1. Go to **Schedules › Door Exceptions**, then click **New Exception**.
   *The New Door Exception dialog opens.*
2. In **Exception name**, enter a name, for example `Office Renovation`.
3. Under **Date source**, select where the dates come from:
   - **Custom dates**: on the calendar, click the first date, then the last date. Every date between them is selected. To add or remove one date on its own, hold Ctrl (Cmd on a Mac) and click it.
   - **Holiday Calendar**: in **Holiday calendar**, select the calendar. The exception runs on every Active holiday in it, and the number of Active holidays appears under the list.

   *The grid shows one row per date. Each row starts **Locked** all day.*

   ![The New Door Exception dialog for Office Renovation: three custom dates selected on the calendar, and one Locked row for each date](ui/manage-schedules/create-a-door-exception/04-new-door-exception.webp)

4. Leave the rows **Locked**, or change them the same way as a door schedule: click an access mode beside **Access Mode**, then drag along a row. See [Create a door schedule](manage-door-schedules.html#create-a-door-schedule).
   To give every date the same time block, click the time block, check **Apply to all selected dates** in **Edit Time Block**, then click **Apply**.
5. Click **Apply to doors**, then check each door the exception applies to.
   Check a site, building or floor to check every door in it.
6. Click **Create**.
   *The dialog closes and the message **Exception "Office Renovation" saved · 3 dates · 2 doors** appears. The exception appears in the list.*

**Exception name**, at least one date and at least one door are required. **Create** stays greyed out until all three are set.

### Good to know

- A door exception sets the door for the whole of each of its dates, from 12:00 AM to 11:59 PM. Hours you do not change stay **Locked**.
- **Remove** in **Edit Time Block** puts a time block's hours to **Access Controlled**, not **Locked**.
- An exception that follows a holiday calendar follows changes to it. A holiday added to the calendar later adds its date to the exception, and a holiday turned off removes it. See [Turn a holiday off or on](manage-holidays.html#turn-a-holiday-off-or-on).
- When a custom date falls on a holiday, a note under the calendar names it, for example **Falls on Christmas Day**.
- In the list, **Effect** and **Time** sum up the exception in one access mode and one time range. Click the **Edit exception** icon to see every time block.
- Do not give two door exceptions the same door on the same date.

## Edit a door exception

1. Go to **Schedules › Door Exceptions**.
   *The list of door exceptions appears.*
2. On the exception's row, click the **Edit exception** icon (the pencil).
   *The Edit Door Exception dialog opens with the exception's name, dates, time blocks and doors.*

   ![The Door Exceptions list, with the Edit exception icon on the first row marked](ui/manage-schedules/edit-a-door-exception/02-edit-exception-icon.webp)

3. Change any of them, the same way as in [Create a door exception](#create-a-door-exception).
4. Click **Save**.
   *The dialog closes and the message **Exception "Office Renovation" updated** appears, with the number of dates and doors.*

To find an exception, enter its name in **Search door exceptions…**, or select a date under **Date / Holiday**. The list then shows the exceptions whose dates run across that date. Point at the number in **Doors** to see the doors' names.

## Delete a door exception

> **Warning:** Deleting a door exception cannot be undone. On its dates, its doors follow their door schedule again.

1. Go to **Schedules › Door Exceptions**.
   *The list of door exceptions appears.*
2. On the exception's row, click the **Delete exception** icon (the bin).
   *The Delete "Office Renovation"? dialog opens.*

   ![The Door Exceptions list, with the Delete exception icon on the first row marked](ui/manage-schedules/delete-a-door-exception/02-delete-exception-icon.webp)

3. Click **Delete**.
   *The message **Exception "Office Renovation" deleted** appears, and the exception leaves the list.*
