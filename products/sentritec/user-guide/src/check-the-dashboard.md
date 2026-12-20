---
title: Check the Dashboard
portal: User Admin Portal
section: Monitoring and reports
order: 0
summary: See your devices, doors, today's door events and occupancy at a glance, and open the page behind each figure.
checked: live
---

The Dashboard gives a picture of your organisation at a glance, and is the first page you see after you sign in. Its title is your organisation's name, with the time the page was last updated under it.

## What the Dashboard shows

To open it, click **Dashboard** in the side menu.

- **Site and building filters.** At the top right, **All sites** and **All buildings** set what the cards show. Select a site first; the building list then shows that site's buildings. While the Dashboard is open, the alarm banner in the top bar counts only the doors in the site or building you selected. The Dashboard starts again at **All sites** each time you open it.
- **Device.** The total number of devices. Beside it, **30-day uptime** reads **Coming soon** until Sentritec One can show it. A bar splits them into **Online** and **Offline**: click a colour to open the **Devices** page showing only those devices. **Unassigned devices** counts the devices no door uses yet; click it to see them. **View All** opens the **Devices** page.
- **Door.** The total number of doors and a bar that splits them by status. **View All** opens the **Doors / Access Levels** page.
  - **Opened** counts doors standing open, unlocked by their schedule or forced open.
  - **Closed** counts online doors locked by a lockdown. A locked door that is offline or open counts under **Offline** or **Opened**.
  - **Offline** counts doors that are offline.
  - **Normal** counts every other door.
  - Click a colour to open the door list. **Door activity today** gives today's number of door events. **Doors with sensor** counts the doors marked as fitted with a door sensor. A door raises forced-open and held-open alarms only when its reader has **Door Sensor** turned on in **Hardware Settings**.
  - The red banner, such as **3 doors on alarm**, opens the **Door alarms** dialog, where you can [clear an alarm](clear-door-alarms.html#clear-a-door-s-alarm). The amber banner, such as **1 door held open**, lists the doors held open today.
- **Live Events.** Today's latest door events, with **Success** or **Failed**, the time, the door and the person. Click **Denied** or **Granted** to show only that result, or **All** for both. **View All** opens the **Event Log** page.
- **Occupancy Trends** (marked **Beta**). A chart of entries, exits and net occupancy, updated as door events arrive. Click **Today**, **7 days** or **30 days** to change the period.
- **System Usage.** How many users, user groups, doors, access levels, devices, temporary keys, door schedules and door exceptions you have, across all sites. Click a number to open its page.

> **Note:** The Dashboard shows only what your admin role can view:
> - **Device** needs **Devices**, and **Door** needs **Doors**. On the **Door** card, **Closed** also needs **Lockdowns**, and **Door activity today** also needs **Event Log**.
> - **Live Events** and **Occupancy Trends** need **Event Log**.
> - The site and building filters need **Buildings**.
> - Each **System Usage** number needs its own page, for example **Users** for the number of users.
> - A link to another page, such as **View All**, appears only if your admin role can open that page.
>
> If your admin role can view no card, the Dashboard reads **Nothing on the dashboard for your role yet.** To see the names behind a colour on the Device or Door card, point at it.
