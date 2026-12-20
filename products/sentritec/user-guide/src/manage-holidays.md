---
title: Manage Holiday Calendars
portal: User Admin Portal
section: Access control
parent: manage-schedules
order: 4
summary: Keep the holiday calendars that door exceptions can follow.
permission: Schedules
checked: live
---

The **Holidays** tab shows one holiday calendar for one year. Select the calendar and the year in the two lists above the table.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Door Exceptions & Holidays**, under **Schedules**. Otherwise **Add Holiday**, **Import Calendar**, **+ New Calendar** and the icons on each row do not appear. The switches under **Status** are greyed out.

## Import a holiday calendar

A holiday calendar is a named list of holidays for one place, such as one office. Import one to start from a country's public holidays, then remove the days your organisation does not observe.

1. Go to **Schedules › Holidays**, then click **Import Calendar**. You can also select **+ New Calendar** in the calendar list.
2. In the **New Holiday Calendar** dialog:
   1. In **Calendar name**, enter a name for the place, for example `KL HQ`. A holiday calendar cannot be renamed or deleted.
   2. Select the **Country** and the **Year**. Select the year first: changing it later sets **State / Region** back to **National only** when that year has no holidays for the state.
   3. (Optional) In **State / Region**, select a state to add its state holidays, for example **Kuala Lumpur**. It starts at **National only**, and is greyed out for a country with no state holidays.
      *One row appears for each holiday, with its **Name**, **Date**, **Repeat** and **Status**.*

      ![The New Holiday Calendar dialog: KL HQ, Malaysia, Kuala Lumpur, 2027, with the first holidays listed](ui/manage-schedules/import-a-holiday-calendar/03-new-holiday-calendar.webp)

   4. (Optional) Change the list before you create it:
      - Change a holiday's name or date in its row. A row left with an empty name or date is outlined in red and is not created.
      - Check **Repeat** for a holiday on the same date every year. It is already checked for holidays such as New Year's Day, and unchecked for holidays whose date moves.
      - Turn off **Status** for a holiday your organisation works on, so that no door exception runs on it.
      - Click the **x** at the end of a row to leave that holiday out.
3. Click **Create**. The button shows how many holidays it creates, for example **Create (18)**.

## Add a holiday

Add a holiday by hand for a day the import does not include, such as a company day off.

> **Important:** Prerequisites:
> - At least one holiday calendar must exist. Until then, **Add Holiday** is greyed out. See [Import a holiday calendar](#import-a-holiday-calendar).

1. Go to **Schedules › Holidays**, then click **Add Holiday**.
2. In the **Add Holiday** dialog:
   1. In **Calendars**, select each calendar the holiday belongs to, for example **KL HQ**. The calendar on screen is already selected, and **Calendars** appears only when you have more than one calendar. Each calendar gets its own copy of the holiday, so editing one copy later does not change the others.
   2. Enter the holiday's **Name** and **Date**, for example `Company Family Day`.

      ![The Add Holiday dialog, with Company Family Day on 18/12/2026](ui/manage-schedules/add-a-holiday/05-add-holiday-dialog.webp)

   3. (Optional) For a one-off day, turn off **Repeats on this date every year**.
   4. Leave **Active · Apply on Holiday Exception** on, so that door exceptions that follow the calendar run on this date.
3. Click **Create**.

## See a year's holidays on a calendar

1. Go to **Schedules › Holidays**, then select the calendar and the year above the table.
2. Click **Year**.
   *The twelve months appear, with each holiday marked.*
3. To go back to the table, click **List**.

## Turn a holiday off or on

Turn a holiday off when your organisation works on that day this year. The holiday stays in the calendar, but door exceptions that follow the calendar no longer run on its date. To undo it, turn the switch back on.

1. Go to **Schedules › Holidays**, then select the calendar and the year above the table.
2. On the holiday's row, turn off the switch under **Status**.
   *The holiday becomes Inactive.*

## Edit a holiday

1. Go to **Schedules › Holidays**, then select the calendar and the year above the table.
2. On the holiday's row, click the **Edit holiday** icon (the pencil).

   ![The Holidays tab, with the Edit holiday icon on the New Year's Day row marked](ui/manage-schedules/edit-a-holiday/03-edit-holiday-icon.webp)

3. In the **Edit Holiday** dialog, change **Name**, **Date** or the switches. With more than one calendar, you can select another **Calendar** to move the holiday to.
4. Click **Save**.
   *If you moved the holiday, the tab shows its new calendar.*

## Delete a holiday

To stop door exceptions running on a holiday for now, without deleting it, [turn it off](#turn-a-holiday-off-or-on) instead.

> **Warning:** Deleting a holiday cannot be undone. Door exceptions that follow its calendar no longer run on its date. Door exceptions with **Custom dates** on that date stay in place.

1. Go to **Schedules › Holidays**, then select the calendar and the year above the table.
2. On the holiday's row, click the **Delete holiday** icon (the bin).

   ![The Holidays tab, with the Delete holiday icon on the New Year's Day row marked](ui/manage-schedules/delete-a-holiday/03-delete-holiday-icon.webp)

3. Click **Delete**.
