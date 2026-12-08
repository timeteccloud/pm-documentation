---
title: Review the audit trail
portal: User Admin Portal
section: Monitoring and reports
order: 1
summary: Find who changed what in Sentritec One and when, and export the record to a spreadsheet.
---

The audit trail is the record of every change made in Sentritec One. For each change, it shows who made it, in which part of the portal, when and from where.

This guide covers every task on the Audit Trail page. To open the page, click **Reports › Audit Trail** in the side menu. The page lists one row per event.

## Before you begin

You need **Full Access Admin**, or a role that includes permission on **Audit Trail**, under **Reports**. If you are not sure, ask your Full Access Admin.

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Check the audit trail

### Find an event

Find an event when you need to know who made a change, or when. The list filters by user, role, module, action and source.

1. Click **Reports › Audit Trail**.
   *The Audit Trail page opens. The list shows 15 events to a page.*
2. Use the box under a column heading. Enter part of a name, or check each value to show.
   *The list shows only the rows that match every filter you set.*

   | Column | What to enter or check |
   | --- | --- |
   | **User** | Part of the email address of the person who made the change |
   | **Role** | Admin, Normal User, System |
   | **Module** | Settings, Users, Access Groups, Schedules, Devices, Sites |
   | **Action / Detail** | A word from what was done, for example `invitation` or `Finance` |
   | **Source** | Web Portal, Mobile App, API, System |

   ![The Audit Trail page, with the filter boxes under the column headings marked](ui/review-the-audit-trail/find-an-event/02-filter-boxes.webp)

#### Troubleshooting

**The list shows No rows match the current filters.**

- **Cause:** A filter from an earlier search is still set, or no event matches every filter.
- **Solution:** Click the **Clear filters** icon, at the right end of the row of filter boxes.

#### Good to know

- **Action / Detail** shows what was done in bold, with the details under it.
- To sort the list, click a column heading. Click it again to reverse the order. **IP Address** cannot be sorted.
- **Timestamp** and **IP Address** have no filter box.
- **system** in **User** means Sentritec One made the change itself, for example when a device goes offline. Its **IP Address** is a dash.
- No one can change or delete an event.

### Export the audit trail

Export the audit trail when you need the record outside Sentritec One, for example to keep it or to share it with an auditor.

1. Click **Reports › Audit Trail**.
   *The Audit Trail page opens.*
2. Click **Export to Excel**, at the top right of the page.
   *The file downloads, and a message gives the number of events, for example **Exported 12 events to Excel**.*

   ![The top of the Audit Trail page, with Export to Excel marked](ui/review-the-audit-trail/export-the-audit-trail/02-export-to-excel.webp)

#### Good to know

- The file holds every event, not only the ones your filters show.
- The file is named after the page and the day you export it, for example `audit-trail-2026-12-08.xlsx`.
- In the file, **Action** and **Detail** are separate columns, so you can sort and filter each one in your spreadsheet program.
