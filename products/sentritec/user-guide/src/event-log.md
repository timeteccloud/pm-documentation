---
title: Search the Event Log
portal: User Admin Portal
section: Monitoring and reports
order: 2
summary: Find who was let in or refused at a door and when, see the reader's photo, and export the events to a CSV file.
keywords: who opened a door, access history, entry history, swipe, tap, denied, door activity
checked: live
permission: "**Event Log**, under **Reports**"
hatnote: Looking for who changed something in Sentritec One? See [Review the Audit Trail](review-the-audit-trail.html).
---

The **Event Log** page lists every door event: when it happened, the event, the person, and the site, building and door.

## Check the event log

### Find an event

Find an event when you need to know who went through a door, or who was refused.

1. Go to **Reports › Event Log**.
   *The list shows the last 7 days, newest first, 15 events to a page.*
2. (Optional) To change the dates, click the date range under **Timestamp**, then do one of the following:
   - Select a quick range, such as **Last 24 hours** or **Last 30 days**.
   - Select the first and last day on the calendar, change **Start time** and **End time** if needed, then click **Apply**.

   The range can be up to 31 days. Times are in the timezone the picker names under the times.
3. Use the box under a column heading. Enter part of a value, or select one value to show.

   | Column | What to enter or select |
   | --- | --- |
   | **Event** | One event, such as **Card Denied** or **Face Unlock**. A keycard that opens the door shows as **NFC Unlock** |
   | **User** | Part of the person's name, for example `Ali Rahman` |
   | **Site** | One site, for example **KL HQ — Menara TechHub**. **(No site)** shows the events whose **Site** is - |
   | **Building** | One building on the selected site, for example **Tower A**. Changing **Site** clears **Building** |
   | **Door** | Part of the door's name, for example `Finance & Legal` |

4. (Optional) To sort the list, click a column heading. Click it again to reverse the order, and a third time to go back to newest first.
5. To see more events, click **›** at the bottom right of the list, or enter a page number in **Go to**. To show more events on a page, select a number at the bottom left: **25**, **50**, **100** or **200**.

An event that ends in **Unlock**, such as **Face Unlock**, let the person in. One that ends in **Denied**, such as **Card Denied**, refused them.

While the date range runs to now, new events appear on their own. They stop if you go to another page or sort the list.

A pale amber row marks a person refused three or more times within 10 minutes. Only the events on the page you are looking at are counted.

#### Troubleshooting

**The list shows No events match your search.**

- **Cause:** No event in the date range matches every filter you set.
- **Solution:** Click the **Clear filters** icon, at the right end of the row of filter boxes, then set only the filters you need.

**The page shows No access events in this date range**

- **Cause:** No door event happened between the dates you selected.
- **Solution:** Click **Widen to last 31 days**, or select another date range.

**The calendar shows The date range can be at most 31 days. Use Reports for a longer period.**

- **Cause:** The dates you selected are more than 31 days apart.
- **Solution:** Select a shorter range. For a longer period, generate an **Access Events Report**. See [Generate a report](reports.html#generate-a-report).

**The page shows No events recorded yet**

- **Cause:** No device in your organisation has sent a door event yet.
- **Solution:** Click **Go to Devices**, then check that your devices are online. See [Find a device](check-devices.html#find-a-device).

### See a door capture

See a door capture to check who was at the door, for example when a face was refused. Only events with a photo from the reader have one. The others show – under **Snapshot**.

1. Go to **Reports › Event Log**, then find the event. See [Find an event](#find-an-event).
2. On the event's row, click the **View door capture** icon (a picture) under **Snapshot**.
   *The Door Capture dialog opens. It shows the reader's photo marked **Granted**, **Face match** or **Denied**, with the time, the person, the door and the event.*

### Export the event log

Export the event log when you need the events outside Sentritec One, for example to share them with your security team. The file holds the events in the date range that match the filters, not only the page on screen. It holds up to 10,000 events, newest first, without the photos.

1. Go to **Reports › Event Log**.
2. Set the date range and the filters for the events you need. See [Find an event](#find-an-event).
3. Click **Export CSV**, at the top right of the page, beside the **Event Log** title.
   *A file named after the date range downloads, for example `event-log-2026-12-08-to-2026-12-14.csv`.*

**Export CSV** is greyed out while the list has no events.

#### Troubleshooting

**The message Exported the first 10,000 of … events. Narrow the range to export the rest. appears**

- **Cause:** One file holds up to 10,000 events. The newest 10,000 were exported.
- **Solution:** Select a shorter date range or add a filter, then click **Export CSV** again for each part. For a longer period in one file, generate an **Access Events Report**. See [Generate a report](reports.html#generate-a-report).
