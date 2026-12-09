---
title: Unlock doors
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 3
summary: "Let someone in from Sentritec One: unlock one door, override its schedule or unlock every door."
permission: Doors / Access Levels
---

## Unlock one door

Unlock a door from Sentritec One to let someone in who has no credential with them. The door unlocks for 5 seconds, then returns to its normal schedule. On the door's page, the red padlock button under **Door Status** does the same at once, with no dialog.

> **Important:** Prerequisites:
> - The door's reader must be **Online**. For an offline door, the lock icon is greyed out.

1. Go to **Doors / Access Levels › Doors**, then click the door's row.
   *The door's details appear in the panel on the right.*
2. In the panel, click the **Remote unlock** icon (the padlock), at the top right.

   ![The Doors tab, with the Remote unlock icon in the panel marked](ui/manage-doors-and-access-levels/unlock-one-door/03-remote-unlock-icon.webp)

3. In the **Remote Unlock** dialog, click **Unlock for 5s**.
   *The door's row turns green and shows **Unlocked**, with a countdown, until the door locks again.*

## Override a door's schedule

Override a door's schedule to keep the door **Unlocked**, **Locked** or **Access Controlled** for a set time, for example during a delivery. When the time ends, the door returns to its schedule. To end the override early, click **Cancel override**; no dialog opens.

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. Under **Current Schedule**, click **Override**.

   ![The Override Door Schedule dialog for Finance & Legal Entry](ui/manage-doors-and-access-levels/override-a-doors-schedule/02-override-door-schedule.webp)

> **Warning:** **Locked** keeps everyone out, including users whose access levels allow the door, until the override ends.

3. In the **Override Door Schedule** dialog:
   1. Under **Override Schedule**, select the access mode: **Unlocked**, **Locked** or **Access Controlled**.
   2. Select how long: **15 minutes**, **30 minutes**, **1 hour**, **2 hours**, **4 hours**, **8 hours** or **24 hours**.
4. Click **Override**.
   *In place of **Current Schedule**, the page shows **Active Override**, the access mode and the time left, for example **Ends in 29 min 59 sec**.*

## Unlock every door

Unlock every door at once, for example to let a crowd through. When the time you set ends, the doors return to their schedules. **Revert**, in the header, locks the doors at once, with no dialog.

To unlock doors on set dates instead, use a door exception. See [Create a door exception](manage-door-exceptions.html#create-a-door-exception).

> **Warning:** Unlock all opens every online door in your organisation, whatever the search and filters on the Doors tab show.

1. Go to **Doors / Access Levels › Doors**, then click the **Unlock all doors** icon (the open padlock), beside **Search doors…**.

   ![The Doors tab, with the Unlock all doors icon marked](ui/manage-doors-and-access-levels/unlock-every-door/02-unlock-all-doors-icon.webp)

2. In the **Unlock all doors?** dialog, in **Unlocked for**, select how long: **5 seconds**, **5 minutes**, **15 minutes**, **30 minutes** or **Indefinitely**. With **Indefinitely**, the doors stay unlocked until you click **Revert**.
3. Click **Unlock**.
   *The header at the top of every page turns green and shows **ALL DOORS UNLOCKED**, the time left and **Revert**.*
