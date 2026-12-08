---
title: Manage schedules
portal: User Admin Portal
section: Doors and access
order: 2
summary: Set how each door behaves through the week, change doors and access levels on selected dates, and keep the holiday calendars those changes can follow.
permission: Schedules
---
The Schedules page sets when your doors are open, when they need a credential and when they stay shut. To open it, click **Schedules** in the side menu. The page has four tabs: **Door Schedules**, **Door Exceptions**, **Access Exceptions** and **Holidays**.

Without a schedule, a door stays locked. Users unlock it with their credential, during the times their access level allows. This is called **Access Controlled**. A door schedule changes that through the week, one time block at a time. Each time block has one access mode:

| Access mode | What the door does |
| --- | --- |
| **Access Controlled** | The door stays locked. A user unlocks it with a valid credential, such as a keycard, a PIN or their face. |
| **Unlocked** | The door is open. Anyone walks through, with no credential. |
| **Locked** | The door stays locked for everyone, even a user whose access level includes the door. |
| **Card + PIN** | The user taps a keycard, then enters their PIN. |
| **Face + PIN** | The user shows their face to the reader, then enters their PIN. |
| **Face + Card** | The user shows their face to the reader, then taps a keycard. |

A door opens for a user only when its schedule and the user's access level both allow it. See [How door access works](how-door-access-works.html).

Apart from [an override](unlock-doors.html#override-a-door-s-schedule), [**Unlock all doors**](unlock-doors.html#unlock-every-door) or [a lockdown](prepare-for-an-incident.html#activate-and-release-a-lockdown), one of these sets what a door does on any date:

1. A **door exception** for that door on that date. Its time blocks replace the door schedule for the whole day.
2. Otherwise, the **door schedule** the door is assigned to, for that day of the week.
3. Otherwise, **Access Controlled** all day.

A user opens a door with a credential only when both of these allow it at that moment:

- the door is in an access mode that needs a credential: **Access Controlled**, **Card + PIN**, **Face + PIN** or **Face + Card**
- the user's access level is **Access Granted**

For example, Ali Rahman is in the Finance group, which has the **Finance & Legal Floor** access level. If the floor's door is **Access Controlled** from 8:00 AM to 8:00 PM, and the access level grants access from 9:00 AM to 6:00 PM, Ali's keycard opens the door from 9:00 AM to 6:00 PM.

An **Unlocked** door opens for anyone, with no credential. A **Locked** door opens for no one.

An **access exception** changes when an access level grants access, on selected dates. A **holiday** changes nothing on its own: it gives a door exception or an access exception the dates to run on.

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign door schedules and door exceptions to them. See [Manage doors and access levels](manage-doors-and-access-levels.html).
