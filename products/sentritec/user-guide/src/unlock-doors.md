---
title: Unlock a Door from Sentritec One
portal: User Admin Portal
section: Access control
order: 4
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
> - **Remote Unlock** must be on for your organisation, the door's site and the door. See [Set Up Mobile Unlock](how-unlock-methods-work.html).
> - Your own **Door Access** must be on, and today must be inside your validity period.
> - The door must not be in a lockdown or in a **Locked** period of its door schedule.

1. Go to **Doors / Access Levels › Doors**, then click the door's row.
   *The door's details appear in the panel on the right.*
2. In the panel, click the **Remote unlock** icon (the padlock), at the top right.
3. In the **Remote Unlock** dialog, click **Unlock for 5s**. The number is the door's **Auto-lock delay**.
   *The panel shows **Unlocking…** until the door's reader confirms the unlock. The door's row then turns green and shows **Unlocked**, with a countdown, until the door locks again.*

### Troubleshooting

**The Access Required dialog appears**
- **Cause:** No access level or user group gives you access to this door.
- **Solution:** Give one of your user groups an access level that covers the door. See [Change an access level's doors or user groups](manage-access-levels.html#change-an-access-level-s-doors-or-user-groups).

**Remote unlock is not enabled for this door.**
- **Cause:** **Remote Unlock** is off for your organisation, the door's site or the door.
- **Solution:** Turn **Remote Unlock** on at each level, or ask an admin who can. See [Unlock a door from Sentritec Pass](#unlock-a-door-from-sentritec-pass) for where to set each one.

**Your door access is not active. Please contact your administrator.** <!-- guide-style: ok -->
- **Cause:** Your own **Door Access** is off, or today is outside your validity period.
- **Solution:** Ask your Full Access Admin to turn on your **Door Access**, or to change your validity period.

**Remote unlock is not possible during a lockdown or a locked period. Use your card, face or PIN at the door.**
- **Cause:** The door is in a lockdown, or in a **Locked** period of its door schedule.
- **Solution:** Release the lockdown, or wait for the **Locked** period to end. See [Activate and release a lockdown](lockdowns.html#activate-and-release-a-lockdown). To open the door now, use a card, face or PIN at the reader.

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

Admins unlock a door from the Sentritec Pass app the same way as everyone else: by tapping its padlock in the door list. See [Unlock a door with Remote Unlock](remote-unlock-with-sentritec-pass.html#unlock-a-door-with-remote-unlock).

For anyone to unlock a door from the Sentritec Pass app, **Remote Unlock** must be on at every level:

- For your organisation. See [Turn an unlock method on or off](how-unlock-methods-work.html#turn-an-unlock-method-on-or-off).
- For the door's site. See [Edit a site](set-up-sites-and-buildings.html#edit-a-site).
- For the door. See [Set a door's access methods](look-after-doors.html#set-a-door-s-access-methods).
- For the person. See [Turn an unlock method on or off](sentritec-pass-app.html#turn-an-unlock-method-on-or-off), on the person's **Credentials** tab.

When one of them is off, the Sentritec Pass app shows the **Access Restricted** dialog with **Remote unlock is not enabled for this door.**
