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

Create a door exception for a public holiday, a renovation or an open day. On each of its dates, it sets what the selected doors do for the whole day, in place of their door schedule. On every other date the door schedule applies again, so there is nothing to undo afterwards.

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign the exception to them. See [Add a door](add-doors.html#add-a-door).
> - To take the dates from a holiday calendar, the calendar must exist. See [Import a holiday calendar](manage-holidays.html#import-a-holiday-calendar).

1. Go to **Schedules › Door Exceptions**, then click **New Exception**.
2. In the **New Door Exception** dialog:
   1. In **Exception name**, enter a name, for example `Office Renovation`.
   2. Under **Date source**, select where the dates come from:
      - **Custom dates**: on the calendar, click the first date, then the last date. Every date between them is selected. To add or remove one date on its own, hold Ctrl (Cmd on a Mac) and click it. When a date falls on a holiday, a note under the calendar names it, for example **Falls on Christmas Day**.
      - **Holiday Calendar**: in **Holiday calendar**, select the calendar. The exception runs on every Active holiday in it, and the number of Active holidays appears under the list. It also follows later changes to the calendar. See [Turn a holiday off or on](manage-holidays.html#turn-a-holiday-off-or-on).

      *The grid shows one row per date. Each row starts **Locked** all day.*

      ![The New Door Exception dialog for Office Renovation: three custom dates selected on the calendar, and one Locked row for each date](ui/manage-schedules/create-a-door-exception/04-new-door-exception.webp)

   3. Leave the rows **Locked**, or change them as in a door schedule: click an access mode beside **Access Mode**, then drag along a row. See [Create a door schedule](manage-door-schedules.html#create-a-door-schedule). Hours you do not change stay **Locked**. **Remove** in **Edit Time Block** sets a time block's hours to **Access Controlled**, not **Locked**.
      To give every date the same time block, click the time block, check **Apply to all selected dates** in **Edit Time Block**, then click **Apply**.
   4. Click **Apply to doors**, then check each door the exception applies to. Check a site, building or floor to check every door in it. Do not give two door exceptions the same door on the same date.
3. Click **Create**.
   *The exception appears in the list.*

### Troubleshooting

**Create stays greyed out**
- **Cause:** **Exception name**, a date or a door is missing.
- **Solution:** Enter **Exception name**, select at least one date and check at least one door.

## Edit a door exception

Edit a door exception to see or change all of its time blocks. In the list, **Effect** and **Time** sum up each exception in one access mode and one time range. To see an exception's doors without opening it, point at the number in **Doors**.

1. Go to **Schedules › Door Exceptions**, then on the exception's row, click the **Edit exception** icon (the pencil).
   To find an exception, enter its name in **Search door exceptions…**, or select a date under **Date / Holiday**. The list then shows the exceptions whose dates run across that date.

   ![The Door Exceptions list, with the Edit exception icon on the first row marked](ui/manage-schedules/edit-a-door-exception/02-edit-exception-icon.webp)

2. In the **Edit Door Exception** dialog, change the name, dates, time blocks or doors, the same way as in [Create a door exception](#create-a-door-exception).
3. Click **Save**.

## Delete a door exception

> **Warning:** Deleting a door exception cannot be undone. On its dates, its doors follow their door schedule again.

1. Go to **Schedules › Door Exceptions**, then on the exception's row, click the **Delete exception** icon (the bin).

   ![The Door Exceptions list, with the Delete exception icon on the first row marked](ui/manage-schedules/delete-a-door-exception/02-delete-exception-icon.webp)

2. Click **Delete**.
