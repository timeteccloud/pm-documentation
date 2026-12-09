---
title: Review the audit trail
portal: User Admin Portal
section: Monitoring and reports
order: 1
summary: Find who changed what in Sentritec One and when, and export the record to a spreadsheet.
permission: "**Audit Trail**, under **Reports**"
---

The audit trail is the record of every change made in Sentritec One. For each change, it shows who made it, in which part of the portal, when and from where. No one can change or delete an event.

This guide covers every task on the Audit Trail page. To open the page, click **Reports › Audit Trail** in the side menu. The page lists one row per event.

## Check the audit trail

### Find an event

Find an event when you need to know who made a change, or when. The list shows 15 events to a page.

1. Go to **Reports › Audit Trail**.
2. Use the box under a column heading. Enter part of a name, or check each value to show.
   *The list shows only the rows that match every filter you set.*

   | Column | What to enter or check |
   | --- | --- |
   | **User** | Part of the email address of the person who made the change. **system** is Sentritec One itself, for example when a device goes offline. |
   | **Role** | Admin, Normal User, System |
   | **Module** | Settings, Users, Access Groups, Schedules, Devices, Sites |
   | **Action / Detail** | A word from what was done, for example `invitation` or `Finance` |
   | **Source** | Web Portal, Mobile App, API, System |

#### Troubleshooting

**The list shows No rows match the current filters.**

- **Cause:** A filter from an earlier search is still set, or no event matches every filter.
- **Solution:** Click the **Clear filters** icon, at the right end of the row of filter boxes.

### Export the audit trail

Export the audit trail when you need the record outside Sentritec One, for example to keep it or to share it with an auditor. The file holds every event, not only the ones your filters show.

1. Go to **Reports › Audit Trail**, then click **Export to Excel**, at the top right of the page.
   *A file named after the day you export it downloads, for example `audit-trail-2026-12-08.xlsx`.*
