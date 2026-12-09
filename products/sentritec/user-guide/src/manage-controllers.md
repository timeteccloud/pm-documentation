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

Change a controller's settings when its name, timezone or location changes, or to turn on its tamper alarm. To remove a controller for good, see [Decommission a device](look-after-devices.html#decommission-a-device).

1. Go to **Doors / Access Levels › Controllers**, then click the controller's name.
2. At the top right of the page, click the **Controller settings** icon.

   ![The page of the controller SNTC-QF-100205, with the Controller settings icon marked](ui/manage-doors-and-access-levels/change-a-controllers-settings/03-controller-settings-icon.webp)

3. In the **Controller settings** panel, change the settings as needed:
   - **Name**
   - **Timezone**: the schedules of the controller's doors run in this timezone
   - **Site** and **Building / floor**
   - **Tamper Alarm**: turn on to raise an alarm when the unit is removed from the wall

   To find the controller on the wall, click **Identify**: its LED flashes for 30 seconds.

4. Click **Save changes**.
5. If you changed **Site** on a controller that has doors or AUX entities, click **Move** in the dialog titled **Move to** and the site's name.
   *The doors and AUX entities move to the floor you selected in **Building / floor**, and lose their floor-plan pins.*

## Add an AUX input or output

Add an AUX input when a contact, such as a panic button, is wired to the controller. Add an AUX output when the controller switches a relay, such as a siren.

To change or remove an AUX entity later, open the controller's page and click the entity on the **Ports & Entities** card. To remove it, click **Remove**, type the entity's name and click **Remove**. Its relay or input becomes free.

1. Go to **Doors / Access Levels › Controllers**, then click the **Add Entity** icon (+) on the controller's row.
2. Do one of the following:

   ### Option A: Add an AUX input
   1. Click **AUX input**.
   2. In the **Add AUX Input** dialog, enter the **Name**, then select the **Input** it is wired to. In **Connection Type**, select **Normally Open (NO)** or **Normally Closed (NC)**.

      ![The Add AUX Input dialog at Settings, with Lobby panic button entered in Name](ui/manage-doors-and-access-levels/add-an-aux-input-or-output/03-add-aux-input-dialog.webp)

   3. Select the **Site** and **Building / floor**, then click **Next**.
   4. In **Input Type**, select what the input does:

      | Input Type | What it does | Then set |
      | --- | --- | --- |
      | **AUX Unlock** | Unlocks doors in the site for a set time | **Unlock Duration** and the doors under **Unlock Doors** |
      | **Schedule Override** | Keeps doors unlocked until the input is triggered again | The doors under **Unlock Doors** |
      | **Lockdown Trigger** | Activates a lockdown scenario | **Lockdown scenario** |
      | **AUX Monitor** | Records an event | **Notify Admins**, to send a notification as well |

   5. Click **Add AUX Input**.

   ### Option B: Add an AUX output
   1. Click **AUX output**.
   2. In the **Add AUX Output** dialog, enter the **Name**, then select the **Port** (relay) and its **Connection Type**.
   3. Select the **Site** and **Building / floor**, then click **Next**.
   4. Under **The AUX output turns on when…**, select the **Event**: **Door forced open**, **Door held open**, **AUX input triggered** or **Lockdown activated**. Leave the doors, inputs or scenario below it empty to react to any in the site.
   5. Under **The AUX output turns off when…**, select the **Event**, for example **After a set time**, then set the **Duration**.
   6. Click **Add AUX Output**.
