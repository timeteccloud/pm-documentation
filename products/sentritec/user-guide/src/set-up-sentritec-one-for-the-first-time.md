---
title: Set Up Sentritec One
portal: User Admin Portal
section: Getting started
order: 4
summary: "Learn the order to set up a new organisation in: sites, devices, users and user groups, doors and access levels, then door schedules."
checked: live
permission: "**Organization**, **Devices**, **Users**, **Doors / Access Levels** and **Schedules**"
---

Set up a new organisation in this order: it starts empty, and each step needs the one before it. By the end, the people in your user groups can open the doors their access levels give them, at the times you set.

> **Important:** Prerequisites:
> - Each device must be powered on and connected, with the serial number on its label to hand.
> - You must have the name and work email of everyone who needs access to your doors.
> - You must know which doors each team needs, and at what times.

## The steps, in order

1. **Add your sites, buildings and floors.** Every door goes on a floor. See [Set Up Sites and Buildings](set-up-sites-and-buildings.html).
2. **Add your devices.** Every door needs a reader. See [Add Devices](add-devices.html).
3. **Add your users and user groups.** Access is given to groups, not to each person. See [Add Users](add-users.html) and [Add and Modify User Groups](manage-user-groups.html).
4. **Give your users credentials.** A person opens a door with a credential, such as a keycard, a PIN or their face. See [Credentials](give-users-credentials.html).
5. **Add your doors and access levels.** A door uses a reader, and an access level says which groups can open it, and when. See [Add Doors](add-doors.html) and [Add and Modify Access Levels](manage-access-levels.html).
6. **(Optional) Set door schedules**, for example to keep a door unlocked during office hours. See [Set Door Schedules](manage-door-schedules.html).
7. **(Optional) Turn on temporary keys**, if you give guests access. They start off. See [Set Temporary Key Rules](set-temporary-key-rules.html).

## Check that it works

1. Open the Dashboard. On the **Device** card, check that your devices are **Online**. See [Check the Dashboard](check-the-dashboard.html).
2. Ask someone in a user group to open one of their doors with their credential.
3. Find their event in the Event Log. An event that ends in **Unlock**, such as **NFC Unlock** for a keycard, let them in. See [Search the Event Log](event-log.html#find-an-event).

**Next:** to let guests in without adding them as users, see [Give Guests Temporary Keys](manage-temporary-keys.html).
