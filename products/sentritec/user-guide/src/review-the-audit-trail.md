---
title: Review the Audit Trail
portal: User Admin Portal
section: Monitoring and reports
order: 1
summary: Find who changed what in Sentritec One and who signed in, and export the record to a spreadsheet.
checked: live
permission: "**Audit Trail**, under **Reports**"
---

The audit trail is the record of changes made in Sentritec One, and of each sign-in and sign-out, including failed sign-ins. For each event, it shows who and when, the module, what was done, where it came from and the IP address.

## Check the audit trail

### Find an event

Find an event when you need to know who made a change or signed in, or when.

1. Go to **Reports › Audit Trail**.
   *The list shows the last 7 days, newest first, 50 events to a page.*
2. (Optional) To change the dates, click the date range under **Timestamp**, then do one of the following:
   - Select a quick range, such as **Last 30 days**.
   - Select the first and last day on the calendar, change **Start time** and **End time** if needed, then click **Apply**.

   The range can be up to 90 days. Times are in the timezone the picker names under the times.
3. Use the box under a column heading. Enter part of a value, or select each value to show.

   | Column | What to enter or select |
   | --- | --- |
   | **User** | Part of the name or email of the person who made the change |
   | **Role** | One or more roles, such as Admin, Manager or System. **System** is Sentritec One itself |
   | **Module** | One or more modules, such as Access Groups, Devices, Settings or Users. Sign-ins and sign-outs are under **Security** |
   | **Action / Detail** | A word from what was done |
   | **Source** | **Web Portal**, **Mobile App** or **System** |
   | **IP Address** | Part of the IP address, for example `10.0` |

4. (Optional) To show the oldest events first, click the **Timestamp** heading.
5. To see more events, click **Next** at the bottom of the list. To show more events on a page, select a number beside **Show**.

When a change added or removed many items in a list, its row shows **View all**. Click it to open the **Changed list items** dialog, which lists every item **Added** and **Removed**.

#### Troubleshooting

**The list shows No audit entries found**

- **Cause:** No change was made in the date range, or a filter from an earlier search is still set.
- **Solution:** Click the **Clear filters** icon, at the right end of the row of filter boxes, or select a longer date range.

**The page shows You can pick up to 90 days.** <!-- guide-style: ok -->

- **Cause:** The date range is longer than 90 days.
- **Solution:** Select a shorter date range.

### Export the audit trail

Export the audit trail when you need the record outside Sentritec One, for example to keep it or to share it with an auditor. The file holds every event in the date range that matches your filters, not only the page you see.

1. Go to **Reports › Audit Trail**.
2. Set the date range and the filters for the events you need. See [Find an event](#find-an-event).
3. Click **Export to Excel**, at the top right of the page.
   *A file named after the date range downloads, for example `audit-trail-2026-12-01-to-2026-12-07.xlsx`.*

#### Troubleshooting

**The export stops with This range has more than 50,000 records.**

- **Cause:** One file holds up to 50,000 events.
- **Solution:** Select a shorter date range or add a filter, then click **Export to Excel** again.
