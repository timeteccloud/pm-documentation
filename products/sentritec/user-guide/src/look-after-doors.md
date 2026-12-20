---
title: Edit and Delete Doors
portal: User Admin Portal
section: Configuration
parent: manage-doors-and-access-levels
order: 2
summary: Find a door, and change its details, its schedules or its access methods, or delete it.
permission: Doors / Access Levels
checked: live
---

## Find a door

Find a door to check its status, open its page or unlock it.

1. Go to **Doors / Access Levels › Doors**.
   *Each row shows whether the door's reader is **Online** or **Offline**, and the door's state, such as **Closed** or **Open**.*

   The icons at the right end of a row are the ways the door can be opened, such as **Keycard**, **PIN** or **Mobile App**. Point at an icon to see its name. A calendar icon means the door has a door schedule.

2. In **Search doors…**, enter part of the door's name, site, building, floor or reader serial number, for example `Finance`.
   ![The Doors tab with three doors online, the Filter icon beside the search box, and the panel of Finance & Legal Entrance](ui/manage-doors-and-access-levels/find-a-door/03-doors-page.webp)
3. (Optional) To narrow the list, click the **Filter** icon beside the search box. Then select values in **Site**, **Building / Floor** and **Door Type**. To remove the filters, click **Clear all**.
4. Click the door's row.
   *The panel on the right shows the door's location, **Reader**, **Device Type**, **Schedule** and **Access Levels**.*
5. To open the door's own page, click the door's name, or click its row again.
   *The door's page opens on the **Overview** tab, with its readers, the **Door Details** card, **Current Schedule**, **Door Status** and **Recent Events**.*

## Edit a door

Edit a door when its name, photo, reader, location or access levels change, or to mark it as an emergency exit.

1. Go to **Doors / Access Levels › Doors**, then click the door's name. To find the door, see [Find a door](#find-a-door).
2. On the **Door Details** card, click the **Edit door** icon (the pencil).

   ![The Finance & Legal Entrance door's page, with the Edit door icon on the Door Details card marked](ui/manage-doors-and-access-levels/edit-a-door/03-edit-door-icon.webp)

> **Warning:** Unchecking an access level stops its user groups opening the door straight away, unless another of their access levels also covers the door.

3. In the **Edit door** dialog, change the details as needed:
   - **Name**
   - the door thumbnail: point at the photo, then click the pencil to replace it or the **x** to remove it
   - the reader: **Device/Reader** for a standard door, or **Entry Reader (In)** and **Exit Reader (Out)** for an in/out door. The lists show only readers that no other door uses.
   - **Emergency exit**: check it to show the door in green on the floor plan
   - **Auto-lock delay**: how many seconds the door stays unlocked after someone opens it, from 1 to 60
   - **Site** (with more than one site) and **Building / Floor**
   - **Assign Access Level**: check each access level that includes the door, and uncheck each one that no longer does. To find a level, enter its name in **Search by name…**.
4. Click **Save**.

## Set a door's schedules

Set a door's schedules when its access mode changes through the week, for example **Unlocked** during office hours. A door can follow more than one door schedule. Without one, the door is **Access Controlled** at all times: locked, and a credential opens it during the times its access level allows.

> **Important:** Prerequisites:
> - The door schedules must already exist. See [Create a door schedule](manage-door-schedules.html#create-a-door-schedule).

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. Click the **Schedule** tab.
3. On the **Door Schedule** card, click the **Edit schedule** icon (the pencil).
4. In the **Edit Door Schedule** dialog, check each schedule the door follows, and uncheck each one it no longer follows. To find a schedule, enter its name in **Search schedules…**. To keep the door **Access Controlled**, uncheck every schedule.
5. Click **Save**.
   ***Calendar View** shows the door's new week.*

The **Door Exceptions** card lists the door exceptions that apply to the door. To change them, click one: the **Door Exceptions** tab of the Schedules page opens. See [Edit a door exception](manage-door-exceptions.html#edit-a-door-exception).

### Troubleshooting

**A schedule is greyed out, with No PIN keypad**
- **Cause:** The schedule uses **Card + PIN** or **PIN + Card**, and the door's entry reader has no PIN keypad.
- **Solution:** Give the door a schedule that uses neither, or change the schedule. See [Edit a door schedule](manage-door-schedules.html#edit-a-door-schedule).

**I click Save and a red message appears in the dialog**
- **Cause:** Two of the checked schedules have time blocks at the same time on the same day, or another schedule on the same reader does. The message names what to change.
- **Solution:**
  1. Uncheck one of the schedules the message names, or change its time blocks. See [Edit a door schedule](manage-door-schedules.html#edit-a-door-schedule).
  2. Click **Save** again.

## Set a door's access methods

Set a door's access methods to decide how users unlock it with the Sentritec Pass app: by Bluetooth near the reader, or remotely from anywhere.

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. At the top right of the page, click the **Access methods** icon.

   ![The Finance & Legal Entrance door's page, with the Access methods icon marked](ui/manage-doors-and-access-levels/set-a-doors-access-methods/02-access-methods-icon.webp)

3. In the **Access Methods** panel:
   1. Turn **Bluetooth Unlock** and **Remote Unlock** on or off.
   2. If **Bluetooth Unlock** is on, select the **Trigger**:
      - **Bring phone to reader**
      - **Approach and wave**, which a Face Core reader does not offer
      - **Approach**: also select the **Proximity**, **1 meter**, **2 meters** or **3 meters**

   ![The Access Methods panel for Finance & Legal Entrance, with Bluetooth Unlock on and its Trigger set to Bring phone to reader, and Remote Unlock on](ui/manage-doors-and-access-levels/set-a-doors-access-methods/03-access-methods-panel.webp)
4. Click **Save changes**. To close the panel without saving, click **Discard**.

### Troubleshooting

**A switch is greyed out**
- **Cause:** One of these:
  - The method is turned off for your whole organisation or for the door's site. Text under the switch names where, for example **Disabled at Global. Enable in Settings → Mobile.**
  - Your admin role does not include **Edit** on **Doors**. Every control in the panel is greyed out, and the panel shows **Close** instead of **Save changes**.
- **Solution:** Turn the method on where the text says, or ask an admin who can. For your whole organisation, see [Turn an unlock method on or off](manage-mobile-restriction.html#turn-an-unlock-method-on-or-off). If every control is greyed out, ask your Full Access Admin to give your role **Edit** on **Doors**.

## Clear a door's alarm

Clear a door's alarm once you have checked the door, for example after it was forced open or its reader was tampered with. The alarm closes when the door's reader reports that it has ended, so it can stay listed for a few moments.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Doors**. Otherwise **Release**, **Release all** and **Release alarm** do not appear.

1. Do one of the following:

   #### Option A: From the Door alarms dialog
   1. In the top bar, click the number of doors on alarm, for example **3 doors on alarm**.
      *The Door alarms dialog lists each door on alarm, with its alarm, such as **Forced open** or **Tampered**, and since when.*
   2. On the door's row, click **Release**. To clear every alarm in the dialog, click **Release all** instead.
   3. In the **Release alarm?** dialog, click **Release**, or in the **Release all alarms?** dialog, click **Release all**.

   #### Option B: From the door's page
   1. Go to **Doors / Access Levels › Doors**, then click the door's name.
      *At the top of the **Overview** tab, **Alarm on this door** lists each alarm, such as **Forced open**, and since when.*
   2. On the entry reader's tile, click **Release alarm**.
   3. In the **Release alarm?** dialog, click **Release**.

## Delete a door

Delete a door when it is removed from the building.

> **Warning:** Deleting a door cannot be undone. Nobody can open the door through Sentritec One any more, and the door is removed from every access level that included it.

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. On the **Door Details** card, click the **Delete door** icon (the bin), beside the **Edit door** icon.

   ![The Finance & Legal Entrance door's page, with the Delete door icon on the Door Details card marked](ui/manage-doors-and-access-levels/delete-a-door/02-delete-door-icon.webp)

3. In the **Delete door?** dialog, click **Delete**.
   *The Doors tab opens.*
