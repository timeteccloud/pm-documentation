---
title: Find your way around
portal: User Admin Portal
section: Getting started
order: 2
summary: Learn the side menu, the top bar and the Dashboard, so you know where each part of Sentritec One lives.
---

Every page of Sentritec One has the same frame: the side menu on the left, the top bar across the top, and the page itself below the top bar. The Dashboard is the first page you see after you sign in.

## Before you begin

- You need to be signed in to Sentritec One. See [Sign in to Sentritec One](sign-in-to-sentritec-one.html). If you do not have an account, ask your Full Access Admin to add you.

## The side menu

Use the side menu to go to any page. Each time you open or reload Sentritec One, the side menu shows icons only.

![The side menu showing icons only, with the logo at the top marked](ui/find-your-way-around/01-side-menu-collapsed.webp)

1. To see the name of a page, point at its icon.
   *The page's name appears beside the icon. For **Reports** and **Settings**, a list of their pages appears instead.*
   To open a page in the list, click its name.

   ![The side menu showing icons only, with the Settings icon marked and the list of Settings pages beside it](ui/find-your-way-around/01-settings-flyout.webp)

2. To show every name at once, click the Sentritec logo at the top of the side menu. When you point at the logo, **Expand menu** appears.
   *The side menu widens. The pages are grouped under **Configuration** and **Access Control**, with **Reports** and **Settings** at the bottom.*
3. Click **Reports** or **Settings**.
   *Its pages appear below it.*
   To hide them, click it again.
4. To show icons only again, click the collapse icon beside the logo.

![The side menu expanded, with the collapse icon beside the logo marked](ui/find-your-way-around/01-side-menu-expanded.webp)

The side menu holds these pages, in this order:

| Side menu | Page | What it is for |
| --- | --- | --- |
| — | **Dashboard** | A summary of your devices, doors, today's door events and how many people are on site. |
| **Configuration** | **Sites** | Your sites, the buildings on each site and the floors in each building. |
| **Configuration** | **Devices** | The devices registered to your organisation, and whether each is online. |
| **Configuration** | **Users** | The people who open your doors, and the user groups they belong to. |
| **Access Control** | **Doors / Access Levels** | Your doors and controllers, the access levels that say who opens which doors and when, and lockdowns. |
| **Access Control** | **Schedules** | When doors lock and unlock: door schedules, door exceptions, access exceptions and holidays. |
| **Access Control** | **Temporary Keys** | Keys that let a visitor open doors for a set period. |
| **Reports** | **Audit Trail** | Who changed what in Sentritec One, and when. |
| **Reports** | **Event Log** | Every door event: who presented which credential at which door, and the result. |
| **Reports** | **Reports** | Reports you build and export as a PDF or CSV file. |
| **Reports** | **Roll Call** | Roll calls that list who is safe on a site in an emergency, and their templates. |
| **Settings** | **General** | Your organisation's details, timezone, language and how long records are kept. |
| **Settings** | **Admins & Roles** | Who can sign in to Sentritec One, and what each admin role allows. |
| **Settings** | **Authentication** | Single sign-on (SSO) and user sync (SCIM) with your identity provider. |
| **Settings** | **Mobile Restriction** | Where and how the Sentritec Pass app may unlock doors. |
| **Settings** | **License & Subscription** | Your portal subscription, your device licenses and your dealer. |

> **Note:** The page you are on is the dark item in the side menu.

## The top bar

The top bar stays at the top of every page. From left to right, it shows:

![The top bar on the Users page: the breadcrumb, the alarm banner, the organisation name, three icons and the admin's name](ui/find-your-way-around/02-top-bar.webp)

- **Breadcrumb.** The side menu group and the page you are on, for example **Configuration › Users**. Click an earlier part of the breadcrumb to go back to that page. A side menu group, such as **Configuration**, is not a link.
- **Alarm banner.** While a door is in alarm, the top bar turns light red and shows **Active alarm** with the number of doors, for example **3 doors on alarm**. Click the number to see the doors in alarm on the Dashboard. Click **Dismiss** to hide the banner until you sign out. The alarms stay on the Dashboard.
- **Organisation name.** The organisation you are managing, for example **FT Sentritec Sdn. Bhd.**
- **Start roll call** icon (two people). Opens a list of roll call templates. Select a template to start an emergency roll call for its site, or click **All roll calls** to open the **Roll Call** page. A green dot on the icon means an emergency roll call is running; an amber dot means a drill is running.
- **Activate lockdown** icon (the shield). Opens the **Select Lockdown to Activate** dialog.
- **Your name and admin role.** Click your name to open a menu with **My Profile**, your email and **Logout**. **My Profile** opens your profile page (see [Manage your profile](manage-your-profile.html#open-your-profile)). **Logout** signs you out.

  ![The menu under the admin's name: My Profile, the admin's email and Logout](ui/find-your-way-around/02-profile-menu.webp)

- **Switch profile** icon. Opens the **Switch Profile** dialog, where you select another organisation or role that you hold.

> **Important:** Selecting a template under **Start roll call** starts an emergency roll call straight away and opens its report. If a roll call is already running on that site, a dialog asks you first.

#### Good to know

- During a lockdown, the whole top bar turns red and shows **Lockdown**, the lockdown's name and its sites, with **Release**. The **Activate lockdown** icon is hidden until the lockdown is released.
- While all doors are held unlocked, the top bar turns green and shows **All doors unlocked**, the time left and **Revert**. To hold all doors unlocked, see [Unlock every door](manage-doors-and-access-levels.html#unlock-every-door).
- During a lockdown, or while all doors are held unlocked, the top bar does not show the alarm banner.
- On a narrow screen, the side menu is hidden. Click the Sentritec icon at the left of the top bar to open it.

## The Dashboard

The Dashboard gives a picture of your organisation at a glance. To open it, click **Dashboard** in the side menu.

![The Dashboard: the site filters at the top, then the Device, Door, Live Events, Occupancy Trends and System Usage cards](ui/find-your-way-around/03-dashboard.webp)

- **Site and building filters.** At the top right, **All sites** and **All buildings** set what every card shows. Select a site first; the building list then shows that site's buildings. While the Dashboard is open, the alarm banner in the top bar counts only the doors in the site or building you selected. The Dashboard starts again at **All sites** each time you open it.
- **Device.** The total number of devices, their uptime over the last 30 days, how many are online and offline, and how many no door uses yet (**Unassigned devices**). **View All** opens the **Devices** page.
- **Door.** The total number of doors, a bar that splits them into **Normal**, **Opened** and **Closed**, and today's door activity. **Opened** counts doors standing open, on their schedule or in alarm. **Closed** counts doors shut by a lockdown. **Normal** counts every other door. The red banner (for example **3 doors on alarm**) and the amber banner (for example **1 door held open**) each open a list of those doors. **View All** opens the **Doors / Access Levels** page.
- **Live Events.** The latest six door events, with the result, the time, the door and the person. Click **Denied** or **Granted** to show only that result, or **All** for both. **View All** opens the **Event Log** page.
- **Occupancy Trends.** A chart of entries, exits and how many people are on site. Click **Today**, **7 days** or **30 days** to change the period.
- **System Usage.** How many users, user groups, doors, access levels, devices, temporary keys, door schedules and door exceptions you have. Click a number to open its page.

> **Note:** To see more about a number or a colour on the Device or Door card, point at it.
