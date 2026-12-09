---
title: Look after doors
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 2
summary: Find a door, and change its details, its schedule or its access methods, or delete it.
permission: Doors / Access Levels
---

## Find a door

Find a door to check its status, open its page or unlock it. The Doors tab lists every door that is on a floor, ordered by site, building, floor and name.

1. Go to **Doors / Access Levels › Doors**.
   *Each row shows whether the door's reader is **Online** or **Offline**, and whether the door is **Closed** or **Unlocked**.*

   The icons at the right end of a row are the credentials the door accepts; point at an icon to see its name. A calendar icon means the door has a door schedule.

2. In **Search doors…**, enter part of the door's name, site, building, floor or serial number, for example `Finance`.
3. (Optional) To narrow the list, click the **Filter** icon beside the search box. Then select values in **Site**, **Building / Floor** and **Door Type**. To remove the filters, click **Clear all**.

   ![The Doors tab with Finance entered in Search doors…, and the Filter icon beside it marked](ui/manage-doors-and-access-levels/find-a-door/03-filter-icon.webp)

4. Click the door's row.
   *The panel on the right shows the door's location, **Reader**, **Device Type**, **Schedule** and **Access Levels**.*
5. To open the door's own page, click the door's name.
   *The door's page opens on the **Overview** tab, with the reader, the **Door Details** card, **Current Schedule**, **Door Status** and **Recent Events**.*

## Edit a door

Edit a door when its name, photo, location or access levels change, or to mark it as an emergency exit.

1. Go to **Doors / Access Levels › Doors**, then click the door's name. To find the door, see [Find a door](#find-a-door).
2. On the **Door Details** card, click the **Edit door** icon (the pencil).

   ![The Finance & Legal Entry door's page, with the Edit door icon on the Door Details card marked](ui/manage-doors-and-access-levels/edit-a-door/03-edit-door-icon.webp)

> **Warning:** Unchecking an access level stops its user groups opening the door straight away, unless another of their access levels also covers the door.

3. In the **Edit door** dialog, change the details as needed:
   - **Name**
   - the door thumbnail: point at the photo and click **Change image** or **Remove image**
   - **Device/Reader**, to move the door to another controller with a free relay. An In/Out door cannot change controller.
   - **Auto-lock delay**, from 1 to 30 seconds: the same setting as **Unlock Time** in [Add a door](add-doors.html#add-a-door)
   - **Site** and **Building / Floor**
   - **Emergency exit**: check it to show the door in green on the floor plan
   - **Assign Access Level**: check each access level that includes the door, and uncheck each one that no longer does. To find a level, enter its name in **Search by name…**.

   ![The Edit door dialog for Finance & Legal Entry](ui/manage-doors-and-access-levels/edit-a-door/04-edit-door-dialog.webp)

4. Click **Save**.

### Change the door's installer setup

Change a door's lock type, sensors and monitoring on the door's controller.

1. Go to **Doors / Access Levels › Controllers**, then click the controller's name.
2. On the **Ports & Entities** card, click the door.
   *The Edit Door dialog opens at **Settings** (Edit In/Out Door for an in/out door), with the same three steps as [Add a door](add-doors.html#add-a-door).*
3. Click **Next**, then change the settings on the **Installer setup** step.

   ![The Edit In/Out Door dialog for Finance & Legal Entry at the Installer setup step](ui/manage-doors-and-access-levels/edit-a-door/03-installer-setup-step.webp)

4. Click **Next**, then click **Save** on the **Access** step.

## Set a door's schedule and exceptions

Set a door's schedule when its access mode changes through the week, for example **Unlocked** during office hours. Door exceptions change that week on set dates. Without a schedule, the door is **Access Controlled** at all times: locked, and a credential opens it during the times its access level allows.

> **Important:** Prerequisites:
> - The schedule and the exceptions must already exist. See [Manage schedules](manage-schedules.html). You can also create a schedule from the dialog with **New schedule**.

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. Click the **Schedule** tab.
3. On the **Door Schedule** card, click the **Edit schedule** icon (the pencil).

   ![The Schedule tab of the Finance & Legal Entry door, with the Edit schedule icon marked](ui/manage-doors-and-access-levels/set-a-doors-schedule-and-exceptions/03-edit-schedule-icon.webp)

4. In **Schedule**, select the schedule, or **None** to remove the door's schedule.
5. Click **Save**.
   *The **Door Schedule** card shows the schedule, and **Calendar View** shows the new week.*
6. (Optional) On the **Door Exception Calendars** card, click the **Edit exceptions** icon (the pencil), then in the **Edit Door Exceptions** dialog:
   1. Check each exception that applies to the door, and uncheck each one that does not. To find one, enter its name in **Search exceptions…**.
   2. Click **Save**.
      *The exceptions appear on the card and in **Calendar View**.*

## Set a door's access methods

Set a door's access methods to decide how users unlock it with the Sentritec Pass app: by Bluetooth near the reader, or remotely from anywhere.

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. At the top right of the page, click the **Access methods** icon.

   ![The Finance & Legal Entry door's page, with the Access methods icon marked](ui/manage-doors-and-access-levels/set-a-doors-access-methods/02-access-methods-icon.webp)

3. In the **Access methods** panel:
   1. Turn **Bluetooth Unlock** and **Remote Unlock** on or off.
   2. If **Bluetooth Unlock** is on, select the **Trigger**:
      - **Bring phone to reader**
      - **Approach and wave**
      - **Approach**: also select the **Proximity**, **1 meter**, **2 meters** or **3 meters**
4. Click **Save changes**, or **Discard** to put back the saved settings.

### Troubleshooting

**A switch is greyed out**
- **Cause:** The method is turned off for your whole organisation or for the door's site. For **Bluetooth Unlock**, the door may be used in an area. Text under the switch names where, for example **Disabled at Global. Enable in Settings → General.**
- **Solution:** Turn the method on where the text says, or ask an admin who can.

## Delete a door

Delete a door when it is removed from the building.

> **Warning:** Deleting a door cannot be undone. Nobody can open the door through Sentritec One any more, and the door is removed from every access level that included it.

1. Go to **Doors / Access Levels › Doors**, then click the door's name.
2. On the **Door Details** card, click the **Delete door** icon (the bin), beside the **Edit door** icon.

   ![The Finance & Legal Entry door's page, with the Delete door icon on the Door Details card marked](ui/manage-doors-and-access-levels/delete-a-door/02-delete-door-icon.webp)

3. In the **Delete door?** dialog, click **Delete**.
   *The Doors tab opens.*
