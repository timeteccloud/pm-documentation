---
title: Find Your Way Around
portal: User Admin Portal
section: Getting started
order: 2
summary: Learn the side menu, the top bar and the Dashboard, so you know where each part of Sentritec One lives.
checked: live
---

Every page of Sentritec One has the same frame. The side menu is on the left, the top bar across the top, and the page itself below the top bar.

> **Important:** You need to be signed in to Sentritec One. See [Sign In to Sentritec One](sign-in-to-sentritec-one.html). If you do not have an account, ask your Full Access Admin to add you.

## The side menu

Use the side menu to go to any page. It shows only the pages your admin role allows you to open.

> **Note:** On a narrow screen, the side menu is hidden. Click the Sentritec icon at the left of the top bar to open it.

1. Go to **Reports** or **Settings**.
   *Its pages appear below it.*
   To hide them, click it again.
2. To show icons only, click the Sentritec logo at the top of the side menu, or the icon to its right.
   *The side menu narrows to a column of icons.*
   Each time you open or reload Sentritec One, the side menu shows every page name again.
3. To see the name of a page while the side menu shows icons only, point at its icon.
   *The page's name appears beside the icon.*
   Clicking the **Reports** or **Settings** icon opens one of its pages. To see the full list, show every name again.
4. To show every name again, click the Sentritec icon at the top of the side menu.

The side menu holds these pages, in this order:

![The side menu showing every page name, with Dashboard selected](ui/find-your-way-around/01-side-menu.webp)

| Side menu | Page | What it is for |
| --- | --- | --- |
| — | **Dashboard** | A summary of your devices, doors, today's door events and occupancy. |
| **CONFIGURATION** | **Sites** | Your sites, the buildings on each site and the floors in each building. |
| **CONFIGURATION** | **Devices** | The devices registered to your organisation, and whether each is online. |
| **CONFIGURATION** | **Users** | The people who can access your doors, and the groups they belong to. |
| **ACCESS CONTROL** | **Doors / Access Levels** | Your doors, the access levels that say who can access which doors and when, and lockdowns. If your admin role cannot view both **Doors** and **Access Levels**, the item is named after the tab it can view, for example **Doors**. |
| **ACCESS CONTROL** | **Schedules** | When doors lock and unlock: door schedules, door exceptions and holidays. |
| **ACCESS CONTROL** | **Temporary Keys** | Keys that give a visitor access to doors for a set period. |
| **INTEGRATION** | **Space Management** | Rooms and their reservations. Marked **Beta**. Only on organisations that have this feature. |
| **INTEGRATION** | **Alert Integration** | Rules that send alerts to the services you connect. Marked **Beta**. Only on organisations that have this feature. |
| **Reports** | **Audit Trail** | Who changed what in Sentritec One, and when. |
| **Reports** | **Event Log** | Every door event: who presented which credential at which door, and the result. |
| **Reports** | **Reports** | Reports you run, schedule and look back on. |
| **Reports** | **Roll Call** | Roll calls that list who is safe on a site in an emergency, and their templates. Marked **Beta**. |
| **Settings** | **General** | Your organisation's details, timezone, and date and time format. |
| **Settings** | **Admins & Roles** | Who can sign in to Sentritec One, and what each admin role allows. |
| **Settings** | **Authentication** | SSO and SCIM provisioning with your identity provider. |
| **Settings** | **Mobile Restriction** | Where and how the Sentritec Pass app may unlock doors. |

> **Note:** The page you are on is the dark item in the side menu.

## The top bar

The top bar stays at the top of every page. From left to right, it shows:

![The top bar on the Dashboard: the page name, the organisation name, the Start roll call and Lockdown icons, the admin's name and role, and the Switch profile icon](ui/find-your-way-around/02-top-bar.webp)

- **Breadcrumb.** The side menu group and the page you are on, for example **Configuration › Users**. Click an earlier part of the breadcrumb to go back to that page. A side menu group, such as **Configuration**, is not a link.
- **Alarm banner.** While a door is in alarm, the top bar turns light red and shows **Active alarm**. Beside it is the number of doors, for example **3 doors on alarm**. Click the number to open the **Door alarms** dialog on the page you are on. The banner stays until every alarm is cleared. See [Clear a door's alarm](look-after-doors.html#clear-a-door-s-alarm).
- **Organisation name.** The organisation you are managing, for example **Sentritec Demo**. It is hidden on a narrow screen.
- **Start roll call** icon (two people). Opens the **Start Roll Call** menu, which lists your roll call templates and their sites. Select a template to start a roll call for its site. A template marked **Running** opens the roll call already running instead. Click **All roll calls** to open the **Roll Call** page. A green dot on the icon means a roll call is running. The icon appears only if your admin role can edit **Roll Call**.
- **Lockdown** icon (the shield). Opens the **Select Lockdown to Activate** dialog. The icon appears only if your admin role can view **Lockdowns** and includes **Activate / Release Lockdown**.
- **Your name and admin role.** Click your name to open a menu with **My Profile**, your email and **Logout**. **My Profile** opens your profile page (see [Manage Your Profile](manage-your-profile.html#open-your-profile)). **Logout** signs you out.
- **Switch profile** icon. Opens the **Switch Profile** dialog, where you click another organisation or role that you hold. The icon appears only if you hold more than one.

> **Important:** Selecting a template under **Start roll call** starts the roll call straight away and opens its report.

While a lockdown is on, the top bar turns red and does not show the alarm banner. It shows **Lockdown**, the lockdown's name, how many doors are locked and the lockdown's emergency message. The **Lockdown** icon is hidden until the lockdown is released.

- To see the lockdown, click its name. The **Lockdowns** tab of **Doors / Access Levels** opens.
- To end the lockdown, click **Release**, then click **Release** in the **Release Lockdown** dialog. The doors return to their normal schedule.

> **Note:** If the top bar shows **You are not in a deactivate group of this lockdown.** instead of **Release**, you cannot release that lockdown. Ask an admin who can. If it shows neither, your admin role does not include **Activate / Release Lockdown**.

## The Dashboard

The Dashboard gives a picture of your organisation at a glance. It is the first page you see after you sign in. To open it, click **Dashboard** in the side menu. Its title is your organisation's name, with the time the page was last updated under it.

- **Site and building filters.** At the top right, **All sites** and **All buildings** set what the cards show. Select a site first; the building list then shows that site's buildings. While the Dashboard is open, the alarm banner in the top bar counts only the doors in the site or building you selected. The Dashboard starts again at **All sites** each time you open it.
- **Device.** The total number of devices. Beside it, **30-day uptime** reads **Coming soon** until Sentritec One can show it. A bar splits them into **Online** and **Offline**: click a colour to open the **Devices** page showing only those devices. **Unassigned devices** counts the devices no door uses yet; click it to see them. **View All** opens the **Devices** page.
- **Door.** The total number of doors and a bar that splits them by status. **View All** opens the **Doors / Access Levels** page.
  - **Opened** counts doors standing open, unlocked by their schedule or forced open.
  - **Closed** counts doors locked by a lockdown.
  - **Offline** counts doors that are offline.
  - **Normal** counts every other door.
  - Click a colour to open the door list. **Door activity today** gives today's number of door events. **Doors with sensor** counts the doors that can raise forced-open, held-open or tamper alarms.
  - The red banner, such as **3 doors on alarm**, opens the **Door alarms** dialog, where you can [clear an alarm](look-after-doors.html#clear-a-door-s-alarm). The amber banner, such as **1 door held open**, lists the doors held open today.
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
