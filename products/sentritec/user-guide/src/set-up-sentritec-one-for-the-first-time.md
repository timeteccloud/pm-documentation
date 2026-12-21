---
title: Set Up Sentritec One
portal: User Admin Portal
section: Getting started
order: 4
summary: Learn the order to set up a new organisation.
checked: live
permission: "**Organization**, **Devices**, **Users**, **Doors / Access Levels** and **Schedules**"
---

> **Important:** Prerequisites:
> - Note each device's serial number from its label first, then power the device on and connect it. [Download template](files/sentritec-devices-template.csv)
> - The name and email of everyone who needs access to your doors. [Download template](files/sentritec_users_template.csv)

## The steps, in order

1. **Add your sites, buildings and floors.** Every door goes on a floor. See [Set Up Sites](set-up-sites.html), [Set Up Buildings](set-up-buildings.html) and [Set Up Floors and Floor Plans](set-up-floors-and-floor-plans.html).
2. **Add your devices.** Every door needs a reader. See [Add Devices](add-devices.html).
3. **Add your users and user groups.** Access is given to groups, not to each person. See [Add Users](add-users.html) and [Add and Modify User Groups](manage-user-groups.html).
4. **Give your users credentials.** A person opens a door with a credential, such as a keycard, a PIN or their face. See [Credentials](give-users-credentials.html).
5. **Add your doors and access levels.** A door uses a reader, and an access level says which groups can open it, and when. See [Add Doors](add-doors.html) and [Add and Modify Access Levels](manage-access-levels.html).
6. **(Optional) Set door schedules**, for example to keep a door unlocked during office hours. See [Set Door Schedules](manage-door-schedules.html).
7. **(Optional) Turn on temporary keys**, if you give guests access. They are off in a new organisation. See [Set Temporary Key Rules](set-temporary-key-rules.html).

## Check that it works

1. Open the Dashboard. On the **Device** card, check that your devices are **Online**. See [Check the Dashboard](check-the-dashboard.html).

   ![The Dashboard's Device card, with Fleet status showing every device online](ui/set-up-sentritec-one-for-the-first-time/01-device-card.webp)
2. Ask someone in a user group to open one of their doors with their credential.
3. Find their event in the Event Log. An event that ends in **Unlock**, such as **NFC Unlock** for a keycard, let them in. See [Search the Event Log](event-log.html#find-an-event).
