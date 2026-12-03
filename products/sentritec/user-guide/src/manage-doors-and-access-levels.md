---
title: Manage doors and access levels
portal: User Admin Portal
section: Doors and access
order: 1
summary: Add doors on their controllers, decide which user groups can open them and when, unlock doors from Sentritec One and prepare lockdowns for an incident.
---

A door is one entry point and the reader that controls it. An access level is a set of doors and the times its user groups can open them. A lockdown scenario is a list of doors prepared in advance, so that locking them in an incident is one action.

This guide covers every task on the Doors / Access Levels page. To open the page, click **Doors / Access Levels** in the side menu. The page is headed **Access Control** and has four tabs:

- **Doors** for every door placed on a floor
- **Controllers** for the devices the doors are wired to
- **Access Levels** for who can open which doors, and when
- **Lockdowns** for the lockdown scenarios

#### How access levels and door schedules work together

Two settings decide whether a credential opens a door at a given time:

- The door's schedule sets the door's access mode through the week. A door with no schedule is **Access Controlled** at all times: it stays locked, and a credential unlocks it. See [Manage schedules](manage-schedules.html).
- The access level sets when its user groups can use their credentials at its doors: **Access Granted** or **No Access**.

A credential opens the door only when both allow it. For example, the Finance & Legal Entry door has no schedule, so it is Access Controlled all day. The Finance & Legal Floor access level grants 9 AM to 6 PM on weekdays. Ali Rahman, in the Finance group, opens the door with his keycard from 9 AM to 6 PM on weekdays, and at no other time.

## Before you begin

You need:

- **Full Access Admin**, or a role that includes permission on **Doors / Access Levels**. If you are not sure, ask your Full Access Admin.
- your sites, buildings and floors, because every door goes on a floor. See [Manage sites, buildings and floors](manage-sites-buildings-and-floors.html).
- your controllers added to Sentritec One. A controller appears on the **Controllers** tab once it is added on the Devices page. See [Manage devices](manage-devices.html).

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Add doors

### Add a door

Add a door on the controller it is wired to. A **Door** uses the controller's built-in reader. An **In/Out door** also uses a second reader wired to the controller, so people badge in on one side and out on the other.

> **Important:** Before you begin:
> - The controller must have a free relay and a free port. A controller with no room has its **Add Entity** icon greyed out. Point at the icon to see the reason, for example **No available relay or input**.

1. Click **Doors / Access Levels › Controllers**.
   *The list of controllers appears. Each row shows the controller's status and the doors and AUX inputs on it.*
2. On the controller's row, click the **Add Entity** icon (+), at the right end of the row.
   *The Add Entity dialog opens with four types: **Door**, **In/Out door**, **AUX input** and **AUX output**. A type that cannot be added on this controller is greyed out and shows the reason, for example **No free relay.***

   ![The Controllers tab, with the Add Entity icon on the first controller marked](ui/manage-doors-and-access-levels/add-a-door/02-add-entity-icon.webp)

3. Click **Door** or **In/Out door**.
   *The Add Door dialog opens at **Settings**, the first of three steps: **Settings**, **Installer setup** and **Access**.*
4. In **Door name**, enter the door's name, for example `Finance Office`.
5. For an In/Out door only: under **Controller ports**, in **Exit reader**, select the port the exit reader is wired to. A port already in use is greyed out.
6. In **Site**, select the site, then in **Building / floor**, select the floor the door is on.
   **Door name**, **Site** and **Building / floor** are required. A required field left empty is outlined in red when you click **Next**.
   If the controller already has a door or AUX input, **Site** is filled in and cannot be changed: every entity on a controller is in the same site.
7. (Optional) To show a photo of the door, click the door thumbnail and select an image.
8. Click **Next**.
   *The **Installer setup** step appears.*
9. Check the settings below against the hardware at the door. Each has a default that suits most doors.

   | Setting | What it does | Default |
   | --- | --- | --- |
   | **Unlock Time** | How long the door stays unlocked before it locks again, 1 to 30 seconds | 5 sec |
   | **Lock Type** | **Fail-safe (NC)** opens when the power is cut, for a magnetic lock. **Fail-secure (NO)** stays locked, for an electric strike. | Fail-safe |
   | **DPI** | Turn on if a door position sensor is installed | On, if the controller has a free input |
   | **REX** | Turn on if a request-to-exit button is installed | Off |
   | **REX Unlocks Door** | Appears when **REX** is on. Pressing the exit button releases the lock. | On |
   | **Monitor DHO** | Records an event when the door is held open. Needs **DPI**. | Off |
   | **DHO Threshold** | Appears when **Monitor DHO** is on. How long the door can stay open before the event. | 60 sec |
   | **Monitor DFO** | Records an event when the door is forced open. Needs **DPI**. | On |
   | **Remote Unlock (Sentritec Pass)** | Lets users unlock the door from the Sentritec Pass app | On |

10. Click **Next**.
    *The **Access** step appears. It lists the access levels that already cover a door in the same site.*
11. (Optional) Check each access level that includes the door, for example **Finance & Legal Floor**.
    If the site has no access level yet, the step shows **No access level found in this site.** Add the door to an access level later. See [Create an access level](#create-an-access-level).
12. Click **Done**.
    *The dialog closes and the message **Door "Finance Office" added** appears. For an In/Out door, the message reads **In/Out door "Finance Office" added**. The door appears on the **Doors** tab.*

#### Troubleshooting

**I click Done and a red message appears at the top of the dialog**
- **Cause:** Sentritec One cannot add the door to the controller, for example because the floor is in another site from the controller's other entities. The message gives the reason.
- **Solution:** Click **Back** to the step the message names, correct it and click **Done** again.

**Building / floor is greyed out**
- **Cause:** No site is selected yet.
- **Solution:** Select the **Site** first.

#### Good to know

- A new door opens for nobody until it is in an access level that a user group is assigned to. See [Create an access level](#create-an-access-level).
- Every type in the Add Entity dialog is greyed out with **Add a floor in Sites first** while your organisation has no floor.
- In the panel beside the list, under **Entities**, each type the controller still has room for is listed with a + sign, for example **Door**. Clicking it opens the same dialog at **Settings**.

## Look after doors

### Find a door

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

#### Good to know

- To return to the Doors tab from a door's page, click the back arrow beside the door's name.
- A door's reader that is offline shows **Offline | —**. The door cannot be unlocked from Sentritec One until the reader is back online.

### Edit a door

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
   - **Auto-lock delay**, from 1 to 30 seconds: the same setting as **Unlock Time** in [Add a door](#add-a-door)
   - **Site** and **Building / Floor**
   - **Emergency exit**: check it to show the door in green on the floor plan
   - **Assign Access Level**: check each access level that includes the door, and uncheck each one that no longer does. To find a level, enter its name in **Search by name…**.

   **Name**, **Site** and **Building / Floor** are required. A required field left empty is outlined in red when you click **Save**.

   ![The Edit door dialog for Finance & Legal Entry](ui/manage-doors-and-access-levels/edit-a-door/04-edit-door-dialog.webp)

5. Click **Save**.
   *The dialog closes and the message **Door "Finance & Legal Entry" updated** appears.*

> **Warning:** Unchecking an access level stops its user groups opening the door straight away, unless another of their access levels also covers the door.

#### Change the door's installer setup

The lock type, sensors and monitoring are set on the door's controller:

1. Click **Doors / Access Levels › Controllers**, then click the controller's name.
   *The controller's page opens. The **Ports & Entities** card lists the doors and AUX entities on it.*
2. On the **Ports & Entities** card, click the door.
   *The Edit Door dialog opens at **Settings** (Edit In/Out Door for an in/out door), with the same three steps as [Add a door](#add-a-door).*
3. Click **Next** to reach **Installer setup**, change the settings and click **Next**.

   ![The Edit In/Out Door dialog for Finance & Legal Entry at the Installer setup step](ui/manage-doors-and-access-levels/edit-a-door/03-installer-setup-step.webp)

4. On the **Access** step, click **Save**.
   *The message **Door "Finance & Legal Entry" saved** appears.*

### Set a door's schedule and exceptions

A door schedule sets the door's access mode through the week, for example **Unlocked** during office hours. A door exception changes the usual week on set dates. Select them on the door's Schedule tab, and create them on the Schedules page. See [Manage schedules](manage-schedules.html).

> **Important:** Before you begin:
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

#### Good to know

- With **None**, the door is **Access Controlled** at all times: locked, and a credential opens it during the times its access level allows. **Current Schedule** on the **Overview** tab shows **Access Controlled indefinitely**.
- To see another week in **Calendar View**, click the arrows beside the dates. **Today** returns to the current week.

### Set a door's access methods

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

#### Troubleshooting

**A switch is greyed out**
- **Cause:** The method is turned off for your whole organisation or for the door's site, or the door is used in an area (Bluetooth Unlock only). Text under the switch names where, for example **Disabled at Global. Enable in Settings → General.**
- **Solution:** Turn the method on where the text says, or ask an admin who can.

#### Good to know

- **Save changes** and **Discard** are greyed out until you change something. **Discard** puts back the saved settings.

### Delete a door

Delete a door when it is removed from the building.

> **Warning:** Deleting a door cannot be undone. Nobody can open the door through Sentritec One any more, and the door is removed from every access level that included it.

1. Click **Doors / Access Levels**, then click the door's name.
   *The door's page opens on the **Overview** tab.*
2. On the **Door Details** card, click the **Delete door** icon (the bin), beside the **Edit door** icon.
   *The Delete door? dialog opens and names the door.*

   ![The Finance & Legal Entry door's page, with the Delete door icon on the Door Details card marked](ui/manage-doors-and-access-levels/delete-a-door/02-delete-door-icon.webp)

3. Click **Delete**.
   *The Doors tab opens with the message **Door "Finance & Legal Entry" deleted**.*

## Unlock doors

### Unlock one door

Unlock a door from Sentritec One to let someone in who has no credential with them. The door unlocks for 5 seconds, then returns to its normal schedule.

> **Important:** Before you begin:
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

#### Good to know

- On the door's page, the red padlock button under **Door Status** unlocks the door for 5 seconds at once, with no dialog.

### Override a door's schedule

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

### Unlock every door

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

#### Good to know

- To unlock doors on set dates, use a door exception instead. See [Create a door exception](manage-schedules.html#create-a-door-exception).

## Manage access levels

### Create an access level

An access level gives its user groups the doors it covers, at the times it allows. Most organisations need three or four, for example All Staff, After Hours, Contractors and Facilities.

> **Important:** Before you begin:
> - The doors must already be on a floor. See [Add a door](#add-a-door).
> - To assign user groups now, the groups must already exist. See [Create a user group](manage-users-and-user-groups.html#create-a-user-group).

1. Click **Doors / Access Levels › Access Levels**.
   *The list of access levels appears.*
2. Click **New Level**.
   *The New Access Level dialog opens. Every hour of every day starts as **No Access**.*
3. In **Name**, enter a name for the level, for example `Finance Office Hours`.
4. Drag across a day's row from the start time to the end time, for example Mon from 9 AM to 6 PM.
   *The time block appears in green as **Access Granted**. To give several days the same hours, drag down across their rows, for example from Mon to Fri.*
5. (Optional) To set exact times, click the time block, then change **From** and **To** under **Edit Time Block**, or click **Office Hours (8-5)** or **All Day**. To copy the block to other days, click them under **Repeat on these days**. Click **Apply**.
6. Click **Assign Doors**, then check each door the level covers.
   To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**, or click a site to see its doors.

   ![The New Access Level dialog: Finance Office Hours with Access Granted from 9 AM to 6 PM on Mon to Fri, and Finance & Legal Entry checked under Assign Doors](ui/manage-doors-and-access-levels/create-an-access-level/06-new-access-level.webp)

7. (Optional) Click **Assign User Groups**, then check each user group that gets this level, for example **Finance**.
8. Click **Create**.
   *The dialog closes and the message **Access Level "Finance Office Hours" added — bound to 1 group** appears. The level appears in the Access Levels list.*

**Name** and at least one door are required. If one is missing, the field or the **Assign Doors** card is outlined in red and the level is not created.

> **Note:** A level with no time block opens no door at any hour. A level with no user group shows **Unused** in the **User Groups** column and opens no door for anyone.

#### Good to know

- To remove a time block, click it, then click **Remove** under **Edit Time Block**.
- A new drag on a day replaces that day's time block.
- Drag edges move in half-hour steps. Hold Alt while you drag for 15-minute steps.
- In the Access Levels list, point at a number in the **Doors** column to see the door names. To find a level, enter its name in **Search access levels…**.

### Change an access level's doors or user groups

An access level cannot be edited or deleted once it is created. Instead, change a level's doors from each door, and its user groups from each group.

1. Do one of the following:

   #### Option A: Add a door to an access level, or take it out
   1. Click **Doors / Access Levels**, then click the door's name.
      *The door's page opens.*
   2. On the **Door Details** card, click the **Edit door** icon (the pencil).
      *The Edit door dialog opens.*
   3. Under **Assign Access Level**, check the level to add the door to it, or uncheck it to take the door out.

      ![The Edit door dialog for Finance & Legal Entry, with the Assign Access Level card marked](ui/manage-doors-and-access-levels/change-an-access-levels-doors-or-user-groups/03-assign-access-level.webp)

   4. Click **Save**.
      *The message **Door "Finance & Legal Entry" updated** appears. The level's count in the **Doors** column changes.*

   #### Option B: Give a user group an access level, or take it away
   1. Click **Users › Group**, then click the **Edit group members** icon (the pencil) on the group's row.
      *The Edit Group dialog opens.*
   2. Under **Assign Access Levels**, check or uncheck the level.
   3. Click **Save**.
      *The group's members can open the level's doors at its times, or can no longer.*

   For the full steps, see [Edit a user group](manage-users-and-user-groups.html#edit-a-user-group).

> **Warning:** Taking a door out of a level, or a level away from a group, stops those users opening the door straight away, unless another of their access levels also covers it.

## Manage controllers

### Change a controller's settings

Change a controller's name, timezone or location, turn its tamper alarm on, or find it on the wall.

1. Click **Doors / Access Levels › Controllers**.
   *The list of controllers appears.*
2. Click the controller's name.
   *The controller's page opens, with the **Ports & Entities**, **Controller Details** and **Readers** cards.*
3. At the top right of the page, click the **Controller settings** icon.
   *The Controller settings panel opens on the right.*

   ![The page of the controller SNTC-QF-100205, with the Controller settings icon marked](ui/manage-doors-and-access-levels/change-a-controllers-settings/03-controller-settings-icon.webp)

4. Change the settings as needed:
   - **Name**
   - **Timezone**: the schedules of the controller's doors run in this timezone
   - **Site** and **Building / floor**
   - **Tamper Alarm**: turn on to raise an alarm when the unit is removed from the wall
5. Click **Save changes**.
   *The panel closes and the message **Settings saved for** appears, followed by the controller's name.*
   If you changed **Site** on a controller that has doors or AUX entities, a dialog titled **Move to** followed by the site's name opens first. Click **Move**: the doors and AUX entities move to the floor you selected in **Building / floor** and lose their floor-plan pins.

#### Good to know

- **Identify** makes the controller flash its LED for 30 seconds, so you can find it on the wall.
- **Restart** sends a restart to the controller.
- **Decommission** removes the controller for good. See [Decommission a device](manage-devices.html#decommission-a-device).

### Add an AUX input or output

An AUX input is a contact wired to the controller, such as a panic button. An AUX output is a relay the controller switches on, such as a siren.

1. Click **Doors / Access Levels › Controllers**.
2. On the controller's row, click the **Add Entity** icon (+).
   *The Add Entity dialog opens.*
3. Do one of the following:

   #### Option A: Add an AUX input
   1. Click **AUX input**.
      *The Add AUX Input dialog opens at **Settings**.*
   2. Enter the **Name**, then select the **Input** it is wired to and its **Connection Type**: **Normally Open (NO)** or **Normally Closed (NC)**.

      ![The Add AUX Input dialog at Settings, with Lobby panic button entered in Name](ui/manage-doors-and-access-levels/add-an-aux-input-or-output/03-add-aux-input-dialog.webp)

   3. Select the **Site** and **Building / floor**, then click **Next**.
   4. In **Input Type**, select what the input does:

      | Input Type | What it does | Then set |
      | --- | --- | --- |
      | **AUX Unlock** | Unlocks doors in the site for a set time | **Unlock Duration** (5 sec by default) and the doors under **Unlock Doors** |
      | **Schedule Override** | Keeps doors unlocked until the input is triggered again | The doors under **Unlock Doors** |
      | **Lockdown Trigger** | Activates a lockdown scenario | **Lockdown scenario** |
      | **AUX Monitor** | Records an event | **Notify Admins**, to send a notification as well |

   5. Click **Add AUX Input**.
      *The message **AUX input "Lobby panic button" added** appears.*

   #### Option B: Add an AUX output
   1. Click **AUX output**.
      *The Add AUX Output dialog opens at **General**.*
   2. Enter the **Name**, then select the **Port** (relay) and its **Connection Type**.
   3. Select the **Site** and **Building / floor**, then click **Next**.
   4. Under **The AUX output turns on when…**, select the **Event**: **Door forced open**, **Door held open**, **AUX input triggered** or **Lockdown activated**. Leave the doors, inputs or scenario below it empty to react to any in the site.
   5. Under **The AUX output turns off when…**, select the **Event**, for example **After a set time**, then set the **Duration** (30 sec by default).
   6. Click **Add AUX Output**.
      *The message **AUX output "Lobby siren" added** appears.*

Every field marked * is required. A required field left empty is outlined in red when you click **Next** or the last button.

#### Good to know

- To change or remove an AUX entity, open the controller's page and click the entity on the **Ports & Entities** card. To remove it, click **Remove**, type the entity's name and click **Remove**. Its relay or input becomes free.

## Prepare for an incident

### Create a lockdown scenario

A lockdown scenario is decided in advance, so nobody has to decide in an incident. It names the doors and the user groups allowed to activate and release it.

> **Important:** Before you begin:
> - The doors must already be on a floor, and the user groups must already exist.

1. Click **Doors / Access Levels › Lockdowns**.
   *The list of lockdown scenarios appears.*
2. Click **New Lockdown**.
   *The Create Lockdown Scenario dialog opens.*
3. In **Lockdown Name**, enter a name, for example `Finance Floor Lockdown`.
4. (Optional) In **Emergency Message**, enter the message for people at the site, up to 250 characters.

   ![The Create Lockdown Scenario dialog, with a name and an emergency message entered](ui/manage-doors-and-access-levels/create-a-lockdown-scenario/04-create-lockdown-scenario.webp)

5. Under **Assign Doors**, check each door to lock. To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**, or click the **Filter doors** icon.
6. Click **Permissions**, then select the user groups in each field:
   - **Can activate lockdown** (required)
   - **Can deactivate lockdown** (required)
   - **Can unlock doors** (optional)

   To give a field the same groups as **Can activate lockdown**, click the copy icon beside it.
7. Click **Create**.
   *The dialog closes and the message **Lockdown created.** appears. The scenario is selected in the list, and is not active.*

If **Lockdown Name** is empty, no door is checked, or **Can activate lockdown** or **Can deactivate lockdown** has no group, that field or card is outlined in red and the scenario is not created.

### Activate and release a lockdown

> **Warning:** Only one lockdown is active at a time. Activating a scenario while another is active releases the other, with no separate dialog.

1. Click **Doors / Access Levels › Lockdowns**, then click the scenario's row.
   *The scenario's doors appear in the panel on the right.*
2. In the panel, click **Activate**.
   *The Activate Lockdown dialog opens and lists each site with its number of doors.*

   ![The Lockdowns tab, with the Activate button in the panel marked](ui/manage-doors-and-access-levels/activate-and-release-a-lockdown/02-activate-button.webp)

3. Click **Activate**.
   *The message **Lockdown "Finance Floor Lockdown" activated.** appears. The header at the top of every page turns red and shows **LOCKDOWN**, the scenario's name, its sites and **Release**. The row and the panel show **Lockdown Active**, with who activated it and when.*

To end the lockdown, click **Release** in the panel or in the header, then click **Release** in the Release Lockdown dialog. The header returns to normal.

#### Good to know

- In an emergency, start from any page: click the **Activate lockdown** icon in the header, click the scenario in **Select Lockdown to Activate**, then click **Activate**. The icon is hidden while a lockdown is active.

### Edit, duplicate or delete a lockdown scenario

1. Click **Doors / Access Levels › Lockdowns**, then click the scenario's row.
   *The scenario appears in the panel on the right.*
2. In the panel, click the **More actions** icon (the three dots), beside **Activate**.
   *A menu opens with **Edit**, **Duplicate** and **Delete**.*

   ![The Lockdowns tab, with the More actions icon in the panel marked](ui/manage-doors-and-access-levels/edit-duplicate-or-delete-a-lockdown-scenario/02-more-actions-icon.webp)

3. Do one of the following:
   - Click **Edit**, change the scenario as in [Create a lockdown scenario](#create-a-lockdown-scenario), and click **Save**. *The message **Lockdown "Finance Floor Lockdown" updated.** appears.* **Edit** is greyed out while the scenario is active.
   - Click **Duplicate**. *A copy named **Finance Floor Lockdown (copy)** appears and is selected. It is not active.*
   - Click **Delete**, then click **Delete** in the Delete Lockdown dialog. *The message **Lockdown "Finance Floor Lockdown" deleted.** appears.*

> **Warning:** Deleting a scenario cannot be undone. Deleting an active scenario also ends the lockdown.
