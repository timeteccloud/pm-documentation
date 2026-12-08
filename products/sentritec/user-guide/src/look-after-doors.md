---
title: Look after doors
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 2
summary: Find a door, edit a door, set a door's schedule and exceptions, set a door's access methods and delete a door.
permission: Doors / Access Levels
---

## Find a door

Find a door to check its status, open its page or unlock it. The Doors tab lists every door that is on a floor, ordered by site, building, floor and name.

1. Click **Doors / Access Levels**.
   *The page opens on the **Doors** tab. One door is selected, and its details appear in the panel on the right.*
2. In **Search doors…**, enter part of the door's name, for example `Finance`.
   *The list shows only the doors whose name, site, building, floor or serial number contains what you entered.*
3. (Optional) To narrow the list further, click the **Filter** icon beside the search box, then select one or more values in **Site**, **Building / Floor** and **Door Type**.
   *The list changes as you select. The number on the **Filter** icon counts the filters in use. To remove them, click **Clear all**.*

   ![The Doors tab with Finance entered in Search doors…, and the Filter icon beside it marked](ui/manage-doors-and-access-levels/find-a-door/03-filter-icon.webp)

4. Click the door's row.
   *The panel on the right shows the door's location, **Reader**, **Device Type**, **Schedule** and **Access Levels**.*
5. To open the door's own page, click the door's name.
   *The door's page opens on the **Overview** tab, with the reader, the **Door Details** card, **Current Schedule**, **Door Status** and **Recent Events**.*

Each row shows whether the door's reader is **Online** or **Offline**, and whether the door is **Closed** or **Unlocked**. The icons at the right end of the row are the credentials the door accepts; point at an icon to see its name. A calendar icon means the door has a door schedule.

### Good to know

- To return to the Doors tab from a door's page, click the back arrow beside the door's name.
- A door's reader that is offline shows **Offline | —**. The door cannot be unlocked from Sentritec One until the reader is back online.

## Edit a door

Edit a door when its name, photo, location or access levels change, or to mark it as an emergency exit.

1. Click **Doors / Access Levels**.
   *The page opens on the **Doors** tab.*
2. Click the door's name. To find the door, see [Find a door](#find-a-door).
   *The door's page opens on the **Overview** tab.*
3. On the **Door Details** card, click the **Edit door** icon (the pencil).
   *The Edit door dialog opens, filled in with the door's details.*

   ![The Finance & Legal Entry door's page, with the Edit door icon on the Door Details card marked](ui/manage-doors-and-access-levels/edit-a-door/03-edit-door-icon.webp)

4. Change the details as needed:
   - **Name**
   - the door thumbnail: point at the photo and click **Change image** or **Remove image**
   - **Device/Reader**, to move the door to another controller with a free relay. An In/Out door cannot change controller.
   - **Auto-lock delay**, from 1 to 30 seconds: the same setting as **Unlock Time** in [Add a door](add-doors.html#add-a-door)
   - **Site** and **Building / Floor**
   - **Emergency exit**: check it to show the door in green on the floor plan
   - **Assign Access Level**: check each access level that includes the door, and uncheck each one that no longer does. To find a level, enter its name in **Search by name…**.

   **Name**, **Site** and **Building / Floor** are required. A required field left empty is outlined in red when you click **Save**.

   ![The Edit door dialog for Finance & Legal Entry](ui/manage-doors-and-access-levels/edit-a-door/04-edit-door-dialog.webp)

5. Click **Save**.
   *The dialog closes and the message **Door "Finance & Legal Entry" updated** appears.*

> **Warning:** Unchecking an access level stops its user groups opening the door straight away, unless another of their access levels also covers the door.

### Change the door's installer setup

The lock type, sensors and monitoring are set on the door's controller:

1. Click **Doors / Access Levels › Controllers**, then click the controller's name.
   *The controller's page opens. The **Ports & Entities** card lists the doors and AUX entities on it.*
2. On the **Ports & Entities** card, click the door.
   *The Edit Door dialog opens at **Settings** (Edit In/Out Door for an in/out door), with the same three steps as [Add a door](add-doors.html#add-a-door).*
3. Click **Next** to reach **Installer setup**, change the settings and click **Next**.

   ![The Edit In/Out Door dialog for Finance & Legal Entry at the Installer setup step](ui/manage-doors-and-access-levels/edit-a-door/03-installer-setup-step.webp)

4. On the **Access** step, click **Save**.
   *The message **Door "Finance & Legal Entry" saved** appears.*

## Set a door's schedule and exceptions

A door schedule sets the door's access mode through the week, for example **Unlocked** during office hours. A door exception changes the usual week on set dates. Select them on the door's Schedule tab, and create them on the Schedules page. See [Manage schedules](manage-schedules.html).

> **Important:** Prerequisites:
> - The schedule and the exceptions must already exist, or create a schedule from the dialog with **New schedule**.

1. Click **Doors / Access Levels**, then click the door's name.
   *The door's page opens on the **Overview** tab.*
2. Click the **Schedule** tab.
   *The **Door Schedule** and **Door Exception Calendars** cards appear on the left, and **Calendar View** shows the door's week.*
3. On the **Door Schedule** card, click the **Edit schedule** icon (the pencil).
   *The Edit Door Schedule dialog opens.*

   ![The Schedule tab of the Finance & Legal Entry door, with the Edit schedule icon marked](ui/manage-doors-and-access-levels/set-a-doors-schedule-and-exceptions/03-edit-schedule-icon.webp)

4. In **Schedule**, select the schedule, or **None** to remove the door's schedule.
   *A preview of the selected schedule's week appears.*
5. Click **Save**.
   *The **Door Schedule** card shows the schedule, and **Calendar View** shows the new week.*
6. (Optional) On the **Door Exception Calendars** card, click the **Edit exceptions** icon (the pencil).
   *The Edit Door Exceptions dialog opens.*
   1. Check each exception that applies to the door, and uncheck each one that does not. To find one, enter its name in **Search exceptions…**.
   2. Click **Save**.
      *The exceptions appear on the card and in **Calendar View**.*

### Good to know

- With **None**, the door is **Access Controlled** at all times: locked, and a credential opens it during the times its access level allows. **Current Schedule** on the **Overview** tab shows **Access Controlled indefinitely**.
- To see another week in **Calendar View**, click the arrows beside the dates. **Today** returns to the current week.

## Set a door's access methods

Access methods decide how users can unlock the door with the Sentritec Pass app: by Bluetooth near the reader, or remotely from anywhere.

1. Click **Doors / Access Levels**, then click the door's name.
   *The door's page opens.*
2. At the top right of the page, click the **Access methods** icon.
   *The Access methods panel opens on the right.*

   ![The Finance & Legal Entry door's page, with the Access methods icon marked](ui/manage-doors-and-access-levels/set-a-doors-access-methods/02-access-methods-icon.webp)

3. Turn **Bluetooth Unlock** and **Remote Unlock** on or off.
4. If **Bluetooth Unlock** is on, select the **Trigger**:
   - **Bring phone to reader**
   - **Approach and wave**
   - **Approach**: also select the **Proximity**, **1 meter**, **2 meters** or **3 meters**
5. Click **Save changes**.
   *The panel closes and the message **Unlock methods updated for "Finance & Legal Entry"** appears.*

### Troubleshooting

**A switch is greyed out**
- **Cause:** The method is turned off for your whole organisation or for the door's site, or the door is used in an area (Bluetooth Unlock only). Text under the switch names where, for example **Disabled at Global. Enable in Settings → General.**
- **Solution:** Turn the method on where the text says, or ask an admin who can.

### Good to know

- **Save changes** and **Discard** are greyed out until you change something. **Discard** puts back the saved settings.

## Delete a door

Delete a door when it is removed from the building.

> **Warning:** Deleting a door cannot be undone. Nobody can open the door through Sentritec One any more, and the door is removed from every access level that included it.

1. Click **Doors / Access Levels**, then click the door's name.
   *The door's page opens on the **Overview** tab.*
2. On the **Door Details** card, click the **Delete door** icon (the bin), beside the **Edit door** icon.
   *The Delete door? dialog opens and names the door.*

   ![The Finance & Legal Entry door's page, with the Delete door icon on the Door Details card marked](ui/manage-doors-and-access-levels/delete-a-door/02-delete-door-icon.webp)

3. Click **Delete**.
   *The Doors tab opens with the message **Door "Finance & Legal Entry" deleted**.*
