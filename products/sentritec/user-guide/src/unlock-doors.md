---
title: Unlock doors
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 3
summary: "Let someone in without a credential: unlock a door from Sentritec One or from the Sentritec Pass app."
permission: Doors / Access Levels
checked: live
---

## Unlock a door from Sentritec One

Unlock a door from Sentritec One to let someone in who has no credential with them. The door unlocks for its **Auto-lock delay**, 5 seconds unless the door is set otherwise, then returns to its normal schedule. On the door's page, the red padlock button under **Door Status** does the same at once, with no dialog.

> **Important:** Prerequisites:
> - Your admin role must include **Remote Unlock (Web Portal)**, under **Doors / Access Levels**. Otherwise the padlock icon does not appear.
> - The door's reader must be **Online**. For an offline door, the padlock icon is greyed out, and pointing at it shows **Offline — cannot unlock**.
> - You must have access to the door yourself: one of your user groups must have an access level that covers it.

1. Go to **Doors / Access Levels › Doors**, then click the door's row.
   *The door's details appear in the panel on the right.*
2. In the panel, click the **Remote unlock** icon (the padlock), at the top right.
3. In the **Remote Unlock** dialog, click **Unlock for 5s**. The number is the door's **Auto-lock delay**.
   *The panel shows **Unlocking…** until the door's reader confirms the unlock. The door's row then turns green and shows **Unlocked**, with a countdown, until the door locks again.*

### Troubleshooting

**The Access Required dialog appears**
- **Cause:** No access level or user group gives you access to this door.
- **Solution:** Give one of your user groups an access level that covers the door. See [Change an access level's doors or user groups](manage-access-levels.html#change-an-access-level-s-doors-or-user-groups).

**This door is offline.**
- **Cause:** The door's reader has lost contact with Sentritec One, so the unlock was not sent.
- **Solution:** Check the reader's power and network connection, then try again.

**Door did not respond.**
- **Cause:** The door's reader did not receive the unlock in time, so the door stayed locked.
- **Solution:** Try again. If the message comes back, check the reader's network connection.

**A message asks me to check the door before trying again**
- **Cause:** The reader did not confirm the unlock, or the connection dropped, so the door may have opened. The message is one of these:
  - **Could not confirm the door unlocked.**
  - **Connection problem.**
- **Solution:** Check whether the door is unlocked before you unlock it again.

## Unlock a door from Sentritec Pass

Unlock a door from the Sentritec Pass app when you are away from your computer.

> **Important:** Prerequisites:
> - **Remote Unlock** must be on for the door. See [Set a door's access methods](look-after-doors.html#set-a-door-s-access-methods).
> - One of your user groups must have an access level that covers the door.
> - The door's reader must be online. An offline door shows **Offline** under its name, and its padlock is greyed out.

1. In the Sentritec Pass app, tap the home icon at the bottom of the screen.
   *The doors you have access to are listed by floor.*
2. On the door's row, tap the padlock.
   *The door shows **Unlocking…** until its reader confirms the unlock, and **Still trying…** after 3 seconds.*

### Troubleshooting

**The Access Restricted dialog appears**
- **Cause:** Sentritec One refused the unlock, for example because remote unlock is off for the door's site or your organisation. The dialog gives the reason.
- **Solution:** Ask an admin to turn on remote unlock where the dialog says. For your whole organisation, see [Turn an unlock method on or off](manage-mobile-restriction.html#turn-an-unlock-method-on-or-off).

**A message says the door is offline or did not respond**
- **Cause:** The door's reader lost contact with Sentritec One, or did not receive the unlock in time. The door stayed locked. The message is one of these:
  - **This door is offline.**
  - **Door did not respond.**
- **Solution:** Tap the padlock again. If the door now shows **Offline**, ask an admin to check its reader.

**A message asks me to check the door before trying again**
- **Cause:** The reader did not confirm the unlock, or the connection dropped, so the door may have opened. The message is one of these:
  - **Could not confirm the door unlocked.**
  - **Connection problem.**
- **Solution:** Check whether the door is unlocked before you tap the padlock again.
