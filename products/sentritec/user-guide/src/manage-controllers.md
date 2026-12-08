---
title: Manage controllers
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 5
summary: Change a controller's settings, and add AUX inputs and outputs.
permission: Doors / Access Levels
---

## Change a controller's settings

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

### Good to know

- **Identify** makes the controller flash its LED for 30 seconds, so you can find it on the wall.
- **Restart** sends a restart to the controller.
- **Decommission** removes the controller for good. See [Decommission a device](look-after-devices.html#decommission-a-device).

## Add an AUX input or output

An AUX input is a contact wired to the controller, such as a panic button. An AUX output is a relay the controller switches on, such as a siren.

1. Click **Doors / Access Levels › Controllers**.
2. On the controller's row, click the **Add Entity** icon (+).
   *The Add Entity dialog opens.*
3. Do one of the following:

   ### Option A: Add an AUX input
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

   ### Option B: Add an AUX output
   1. Click **AUX output**.
      *The Add AUX Output dialog opens at **General**.*
   2. Enter the **Name**, then select the **Port** (relay) and its **Connection Type**.
   3. Select the **Site** and **Building / floor**, then click **Next**.
   4. Under **The AUX output turns on when…**, select the **Event**: **Door forced open**, **Door held open**, **AUX input triggered** or **Lockdown activated**. Leave the doors, inputs or scenario below it empty to react to any in the site.
   5. Under **The AUX output turns off when…**, select the **Event**, for example **After a set time**, then set the **Duration** (30 sec by default).
   6. Click **Add AUX Output**.
      *The message **AUX output "Lobby siren" added** appears.*

Every field marked * is required. A required field left empty is outlined in red when you click **Next** or the last button.

### Good to know

- To change or remove an AUX entity, open the controller's page and click the entity on the **Ports & Entities** card. To remove it, click **Remove**, type the entity's name and click **Remove**. Its relay or input becomes free.
