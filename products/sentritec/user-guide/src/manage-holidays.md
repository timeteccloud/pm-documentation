---
title: Manage holidays
portal: User Admin Portal
section: Doors and access
parent: manage-schedules
order: 4
summary: Keep the holiday calendars that door and access exceptions can follow.
permission: Schedules
---

The **Holidays** tab shows one holiday calendar for one year. Select the calendar and the year in the two lists above the table. Click **Year** to see the twelve months with each holiday marked, and **List** to go back to the table.

## Import a holiday calendar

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

### Good to know

- A row with an empty name or date is outlined in red and is not created.
- **State / Region** is greyed out for a country with no state holidays.
- To start the same dialog from the calendar list, select **+ New Calendar** in it.
- A holiday calendar cannot be renamed or deleted.

## Add a holiday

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

## Turn a holiday off or on

Turn a holiday off when your organisation works on that day this year. The holiday stays in the calendar, but no exception runs on it.

1. Click **Schedules › Holidays**.
2. Select the calendar and the year above the table.
3. On the holiday's row, turn off the switch under **Status**.
   *The holiday becomes Inactive. Door exceptions and access exceptions that follow this calendar no longer run on its date.*

   ![The Holidays tab, with the Status switch on the New Year's Day row marked](ui/manage-schedules/turn-a-holiday-off-or-on/03-status-switch.webp)

To turn the holiday back on, turn on the switch.

## Edit a holiday

1. Click **Schedules › Holidays**.
2. Select the calendar and the year above the table.
3. On the holiday's row, click the **Edit holiday** icon (the pencil).
   *The Edit Holiday dialog opens.*

   ![The Holidays tab, with the Edit holiday icon on the New Year's Day row marked](ui/manage-schedules/edit-a-holiday/03-edit-holiday-icon.webp)

4. Change **Name**, **Date** or the switches. With more than one calendar, you can select another **Calendar** to move the holiday to.
5. Click **Save**.
   *The message **Holiday "Company Day" updated** appears. If you moved the holiday, the tab shows its new calendar.*

## Delete a holiday

> **Warning:** Deleting a holiday cannot be undone. Exceptions that follow its calendar no longer run on its date. Exceptions with **Custom dates** on that date stay in place.

1. Click **Schedules › Holidays**.
2. Select the calendar and the year above the table.
3. On the holiday's row, click the **Delete holiday** icon (the bin).
   *The Delete "Company Day"? dialog opens.*

   ![The Holidays tab, with the Delete holiday icon on the New Year's Day row marked](ui/manage-schedules/delete-a-holiday/03-delete-holiday-icon.webp)

4. Click **Delete**.
   *The message **Holiday "Company Day" deleted** appears, and the holiday leaves the list.*

To stop exceptions running on a holiday for now, without deleting it, see [Turn a holiday off or on](#turn-a-holiday-off-or-on).
