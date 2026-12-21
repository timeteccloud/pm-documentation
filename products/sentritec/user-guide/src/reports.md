---
title: Generate and Schedule Reports
portal: User Admin Portal
section: Monitoring and reports
order: 3
summary: Build a report on door events, users, devices or admin changes, download it, and have it emailed to admins on a schedule.
keywords: export, weekly, monthly, email a report, CSV, Excel
permission: "**Reports**, under **Reports**"
checked: live
---

The **Reports** page builds reports on door events, users, devices and admin changes, to download or to email to admins on a schedule. It has three parts:

- **Generate Report**: builds a report and shows a preview of its first page.
- **History**: lists the reports downloaded in the past 7 days.
- **Scheduled**: lists the reports that run automatically and are emailed to admins.

## Report types

Each report belongs to a module:

| Module | Report Type | What it lists |
| --- | --- | --- |
| **Access Events** | **Access Events Report** | Each door event: time, person, door, method, reader and result |
| **Access Events** | **Door Activity Summary** | Each door's events, how many were granted and denied, and the last one |
| **Access Events** | **Denied Access Report** | Each refused event: time, person, door, method and reason |
| **Users** | **User Summary Report** | Every user, with their email, role, access status and how many groups they are in |
| **Users** | **User Activity Report** | Each user's events, how many were granted and denied, and their last activity |
| **Users** | **Inactive Users Report** | Users who have access but no door event in the last 30 days |
| **Users** | **Pre-Authorized Guests Report** | Each guest, with their host, purpose, site, expected time and status |
| **Devices** | **Device Status Report** | Every device, with its model, serial number, door, and whether it is online and assigned |
| **Devices** | **Device Activity Summary** | Each device's events and its last event |
| **Audit Log** | **Admin Audit Log** | Each change made in Sentritec One: time, user, module, action and detail |

**User Summary Report**, **Inactive Users Report** and **Device Status Report** show how things are now, so they have no dates.

**User Summary Report**, **User Activity Report** and **Inactive Users Report** list emails. They are hidden unless your role can see **Email address**, under **Privacy & Personal Info**.

## Generate Report

### Generate a report

Generate a report when you need a record of a period, or a list of your users or devices as they are now. Unlike the Event Log, a report can cover more than 31 days.

1. Go to **Reports › Reports**.
2. On the **Generate Report** card:
   1. In **Module**, select what the report is about, for example **Access Events**.
   2. In **Report Type**, select the report, for example **Denied Access Report**. **Report Name** is filled in from it, for example `denied-access-report`.
   3. (Optional) In **Report Name**, enter a name you will recognise in **Report History**, for example `finance-legal-denied-december`.
   4. (Optional) For **Access Events**, under **Report Filters**, select the **Result** and **Access Method** to include, for example **Keycard** and **Face Unlock**. Leave either one empty to include every value.
   5. Select the **From Date** and **To Date**, or click a quick range: **Last 7 Days**, **Last 30 Days**, **This Month** or **Last 3 Months**. The dates start on this month so far.
3. Click **Generate**.
   *The first page of the report appears under **Preview Report**, with the number of rows the full report holds.*
4. (Optional) To see the preview larger, click the **Fullscreen preview** icon (two arrows) at the top right of the preview.

Changing the module, the report type, a filter or a date clears the preview. Click **Generate** again to see the new one.

**Next:** download the report. See [Download a report](#download-a-report).

#### Troubleshooting

**A red message appears under a field**

- **Cause:** The message says what to fix:
  - **Name is required**: **Report Name** is empty.
  - **From date is required** or **To date is required**: a date is empty.
  - **From date must be on or before To date**: the dates are the wrong way round.
- **Solution:** Correct the field, then click **Generate** again.

**The preview shows This report is limited to the first 20,000 rows. Narrow the date range to include the rest.**

- **Cause:** One report holds up to 20,000 rows.
- **Solution:** Select a shorter date range, or generate one report for each part of the period.

### Download a report

Download a report to keep it or share it outside Sentritec One. The file holds every row of the report, up to 20,000, not only the first page in the preview. Each download is also kept in **Report History** for 7 days.

> **Important:** Prerequisites:
> - Your role must also include **Export Data**, under **Reports**. Without it, **PDF**, **CSV** and **Excel** do not appear.

1. Generate the report. See [Generate a report](#generate-a-report).
2. At the top of **Preview Report**, click **PDF**, **CSV** or **Excel**.
   *The file downloads under the name in **Report Name**.*

## Report History

**Report History** lists the reports downloaded or sent by a schedule in the past 7 days, newest first. A report from a schedule shows **(Scheduled)** after **Generated By**.

### Download a report again

Download a report again when you need the same file, for example for another person. After 7 days a report's **Status** becomes **Expired** and it can no longer be downloaded. To get it again, [run it again](#run-a-report-again).

> **Important:** Prerequisites:
> - Your role must also include **Export Data**, under **Reports**. Without it, the **Download report** icon does not appear.

1. Go to **Reports › Reports**, then click **History**.
   *The Report History page opens.*
2. On the report's row, click the **Download report** icon (an arrow pointing down).

#### Troubleshooting

**The message This report shows email addresses that your role cannot view. appears**
- **Cause:** An admin whose role can see emails made the report, and your role cannot see **Email address**.
- **Solution:** Generate the report again yourself. Its emails are hidden. See [Generate a report](#generate-a-report).

### Run a report again

Run a report again when you need it with newer data. Its module, report type, name, filters and dates are filled in for you, so you can change only what you need.

> **Important:** Prerequisites:
> - Your role must include **Edit** on **Reports**, under **Reports**. Without it, the **More actions** icon does not appear.

1. Go to **Reports › Reports**, then click **History**.
2. On the report's row, click the **More actions** icon (three dots), then click **Re-run report**.
   *The Reports page opens with the report's settings on the **Generate Report** card.*
3. (Optional) Change the dates, for example click **Last 30 Days**.
4. Click **Generate**.

### Delete a report from history

Delete a report from history when no one needs to download it again. Reports are also removed on their own after 7 days.

> **Important:** Prerequisites:
> - Your role must include **Edit** on **Reports**, under **Reports**. Without it, **Delete from history** does not appear.

> **Warning:** A deleted report cannot be downloaded again. To get it back, generate it again. See [Generate a report](#generate-a-report).

1. Go to **Reports › Reports**, then click **History**.
2. On the report's row, click the **More actions** icon (three dots), then click **Delete from history**.
3. In the **Delete "…"?** dialog, click **Delete**.

## Schedule Report

A schedule runs a report on its own, as an Excel file, and keeps it in **Report History**. Each recipient gets an email, **Your scheduled report is ready**, with a **Download Report** link. The link works while the report is in **Report History**.

Your role must also include **Schedule Reports**, under **Reports**, to add, change or delete a schedule. Without it, the page lists the schedules, but **Add Schedule**, **Enabled** and the icons on each row do not appear.

### Add a schedule

Add a schedule when admins need the same report regularly, for example the denied access events every Monday morning.

To schedule the report you are setting up on the **Generate Report** card, click **Schedule this instead** under **Report Preview**, before you click **Generate**. The **Add scheduled report** dialog opens with the report, its name and its filters filled in.

> **Important:** Prerequisites:
> - Each recipient must be an admin whose role includes **Export Data** and **View** on **Reports**, under **Reports**. Other people are not listed under **Recipients**. See [Manage Admins and Roles](manage-admins-and-roles.html).

1. Go to **Reports › Reports**, then click **Scheduled**.
   *The Schedule Report page opens.*
2. Click **Add Schedule**.
   *The Add scheduled report dialog opens.*
3. In the **Add scheduled report** dialog:
   1. In **Report**, select the report, for example **Denied Access Report** under **Access Events**. **Report name** is filled in from it.
   2. (Optional) In **Report name**, enter a name the recipients will recognise, for example `Finance & Legal denied access`. The email's subject ends with it.
   3. In **Time period**, select how far back each run looks, for example **Last 7 days**. It starts on **Last 30 days**. The period ends on the day the report runs.
   4. (Optional) For an **Access Events** report, select the **Result** and **Access Method** to include, for example **Denied**.
   5. Click how often the report runs: **Daily**, **Weekly**, **Monthly** or **Yearly**. It starts on **Weekly**. **Never** saves the schedule without running it, and hides the day and time fields.
   6. For **Weekly**, click each day the report runs, for example **M** for Monday. Tuesday starts selected. For **Monthly**, select the **Day of month**. For **Yearly**, select the **Month** and **Day**. The days go up to the 28th, so the report runs every month.
   7. In **Time of day**, enter when the report runs, for example `08:00`. It starts at `09:00`, in your organisation's timezone, shown under the box and set in **Settings › General**.
   8. Click **Select recipients**, then check each person who gets the email, for example **Muhammad Hafiz Ismail**. Enter part of a name or email to find someone. A schedule can have up to 50 recipients.
4. Click **Save Schedule**.
   *The schedule's **Status** is **Active**. A schedule set to **Never** shows **Paused** under **Frequency** and **Status**.*

#### Troubleshooting

**A red message appears in the dialog**

- **Cause:** The message says what to fix:
  - **Name is required**: **Report name** is empty.
  - **A weekly schedule needs 1 to 7 different days, …**: no day is selected.
  - **Choose 1 to 50 recipients**: no one is checked under **Recipients**, or more than 50 are. <!-- guide-style: ok -->
  - **One or more recipients cannot download reports**: a person's role no longer includes **Export Data**, or **View** on **Reports**.
- **Solution:** Correct the dialog, then click **Save Schedule** again.

**A person is not listed under Recipients**

- **Cause:** The person is not an admin, or their role does not include **Export Data** and **View** on **Reports**, under **Reports**.
- **Solution:** Ask your Full Access Admin to give the person a role with both. See [Add an admin](manage-admins-and-roles.html#add-an-admin).

**A recipient no longer gets the email**

- **Cause:** The person's role no longer includes **Export Data**, or **View** on **Reports**. Each run leaves out the recipients who cannot download reports.
- **Solution:** Give the person a role with both again, or edit the schedule and select another recipient.

### Edit a schedule

Edit a schedule when its report, timing or recipients change.

1. Go to **Reports › Reports**, then click **Scheduled**.
2. On the schedule's row, click the **Edit schedule** icon (the pencil).
3. In the **Edit scheduled report** dialog, change the fields you need, as in [Add a schedule](#add-a-schedule).
4. Click **Save Changes**.

### Pause a schedule

Pause a schedule when its recipients do not need the report for a while, for example during the year-end break. Its settings stay, and it runs again once you turn it back on.

1. Go to **Reports › Reports**, then click **Scheduled**.
2. On the schedule's row, turn off **Enabled**.
   *The schedule's **Status** changes to Paused. It does not run until you turn **Enabled** back on.*

### Delete a schedule

Delete a schedule when no one needs the report any more.

> **Warning:** A deleted schedule cannot be restored, and its recipients stop getting the report. To send it again, add the schedule again.

1. Go to **Reports › Reports**, then click **Scheduled**.
2. On the schedule's row, click the **Delete schedule** icon (the bin).
3. In the **Delete schedule for "…"?** dialog, click **Delete**.
