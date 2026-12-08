---
title: Unlock doors
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 3
summary: Let someone in from Sentritec One: unlock one door, override its schedule or unlock every door.
permission: Doors / Access Levels
---

## Unlock one door

Unlock a door from Sentritec One to let someone in who has no credential with them. The door unlocks for 5 seconds, then returns to its normal schedule.

> **Important:** Prerequisites:
> - The door's reader must be **Online**. For an offline door, the lock icon is greyed out.

1. Click **Doors / Access Levels**.
   *The page opens on the **Doors** tab.*
2. Click the door's row.
   *The door's details appear in the panel on the right.*
3. In the panel, click the **Remote unlock** icon (the padlock), at the top right.
   *The Remote Unlock dialog opens and names the door and its location.*

   ![The Doors tab, with the Remote unlock icon in the panel marked](ui/manage-doors-and-access-levels/unlock-one-door/03-remote-unlock-icon.webp)

4. Click **Unlock for 5s**.
   *The message **Unlock command sent to "Main Lobby Entrance"** appears. The door's row turns green and shows **Unlocked**, with a countdown, until the door locks again.*

### Good to know

- On the door's page, the red padlock button under **Door Status** unlocks the door for 5 seconds at once, with no dialog.

## Override a door's schedule

Override a door's schedule to keep the door **Unlocked**, **Locked** or **Access Controlled** for a set time, for example during a delivery.

1. Click **Doors / Access Levels**, then click the door's name.
   *The door's page opens on the **Overview** tab.*
2. Under **Current Schedule**, click **Override**.
   *The Override Door Schedule dialog opens. It shows the door's current schedule.*

   ![The Override Door Schedule dialog for Finance & Legal Entry](ui/manage-doors-and-access-levels/override-a-doors-schedule/02-override-door-schedule.webp)

3. Under **Override Schedule**, select the access mode: **Unlocked**, **Locked** or **Access Controlled**. **Unlocked** is selected first.
4. Select how long: **15 minutes**, **30 minutes**, **1 hour**, **2 hours**, **4 hours**, **8 hours** or **24 hours**. **30 minutes** is selected first.
5. Click **Override**.
   *The message **Override applied — Unlocked for 30 min** appears. The card shows **Active Override**, the access mode and the time left, for example **Ends in 29 min 59 sec**. When the time ends, the door returns to its schedule.*

To end the override early, click **Cancel override**. No dialog opens, and the message **Override cancelled** appears.

> **Warning:** **Locked** keeps everyone out, including users whose access levels allow the door, until the override ends.

## Unlock every door

Unlock every door at once, for example to let a crowd through. Every door whose reader is online unlocks.

> **Warning:** Unlock all opens every online door in your organisation, whatever the search and filters on the Doors tab show.

1. Click **Doors / Access Levels**.
   *The page opens on the **Doors** tab.*
2. Click the **Unlock all doors** icon (the open padlock), beside **Search doors…**.
   *The Unlock all doors? dialog opens and gives the number of online doors.*

   ![The Doors tab, with the Unlock all doors icon marked](ui/manage-doors-and-access-levels/unlock-every-door/02-unlock-all-doors-icon.webp)

3. In **Unlocked for**, select how long: **5 seconds**, **5 minutes**, **15 minutes**, **30 minutes** or **Indefinitely**. **5 minutes** is selected first.
4. Click **Unlock**.
   *The header at the top of every page turns green and shows **ALL DOORS UNLOCKED**, the time left as **reverts in …**, and **Revert**. When the time ends, the doors return to their schedules.*

With **Indefinitely**, the header shows **until reverted**, and the doors stay unlocked until you click **Revert**. **Revert** locks the doors at once, with no dialog.

### Good to know

- To unlock doors on set dates, use a door exception instead. See [Create a door exception](manage-door-exceptions.html#create-a-door-exception).
