---
title: Door Schedules and Exceptions
portal: User Admin Portal
section: Access control
order: 2
summary: Set how each door behaves through the week, change doors on selected dates, and keep the holiday calendars those changes can follow.
permission: Schedules
checked: live
---
The **Schedules** page sets when your doors are open, when they need a credential and when they stay shut. It has three tabs:

- **Door Schedules**: sets how doors behave on each day of the week.
- **Door Exceptions**: sets how doors behave on particular dates, such as a public holiday.
- **Holidays**: holds the dates that door exceptions can follow.

> **Note:** Not sure who can access a door, or when? See [How Door Access Works](how-door-access-works.html).

> **Important:** Prerequisites:
> - Your doors must be added to Sentritec One. You assign door schedules and door exceptions to them. See [Doors](manage-doors-and-access-levels.html).

## Access modes

A door with no schedule is **Access Controlled**: users unlock it with their credential, during the times their access level allows. A door schedule changes that through the week, one time block at a time. Each time block has one access mode:

| Access mode | What the door does |
| --- | --- |
| **Access Controlled** | The door stays locked. A user unlocks it with a valid credential, such as a keycard, a PIN or their face. |
| **Unlocked** | The door is open. Anyone walks through, with no credential. |
| **Locked** | The door stays locked, even for a user whose access level includes the door. Only members of a **Can unlock doors** group of a lockdown scenario that includes the door can open it, with their card, face or PIN. Remote unlock is refused. |
| **Card + PIN** | The user taps a keycard, then enters their PIN. |
| **PIN + Card** | The user enters their PIN, then taps a keycard. |

## Which access mode applies

Apart from [a remote unlock](unlock-doors.html#unlock-a-door-from-sentritec-one) or [a lockdown](prepare-for-an-incident.html#activate-and-release-a-lockdown), one of these sets what a door does on any date:

1. A **door exception** for that door on that date. Its time blocks replace the door's schedules for the whole day.
2. Otherwise, the **door schedules** the door follows, for that day of the week. A door can follow several, as long as their time blocks do not overlap.
3. Otherwise, **Access Controlled**.

A user's credential gives access to a door only when both of these allow it at that moment:

- the door is in an access mode that needs a credential: **Access Controlled**, **Card + PIN** or **PIN + Card**
- the user's access level is **Access Granted**

For example, Ali Rahman is in the Finance group, which has the **Finance & Legal Floor** access level. The floor's door, **Finance & Legal Entrance**, is **Access Controlled** during the day. Its **Finance After-Hours** schedule makes it **Card + PIN** from 7:00 PM to midnight on weekdays. The access level grants access from 8:00 AM to 7:00 PM. So Ali's keycard opens the door from 8:00 AM to 7:00 PM on weekdays, and not after.

A **holiday** changes nothing on its own: it gives a door exception the dates to run on.
