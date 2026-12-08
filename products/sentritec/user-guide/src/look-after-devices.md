---
title: Look after devices
portal: User Admin Portal
section: Sites and devices
parent: manage-devices
order: 3
summary: Rename, sync, reboot or decommission a device.
permission: Devices
---

## Rename a device

Rename a device when its name no longer says where it is, for example after the device moves to another door.

1. Click **Devices**.
   *The Devices page opens.*
2. On the device's row, click the three dots at the right end of the row.
   *A menu opens.*
3. Click **Edit**.
   *The Edit device dialog opens. **Serial** and **Model** are shown but cannot be changed.*

   ![The Edit device dialog for Reception Reader](ui/manage-devices/rename-a-device/03-edit-device-dialog.webp)

4. In **Device name**, enter the new name, for example `Reception Reader West`.
   **Device name** is required. While it is empty, it is outlined in red and **Save** is greyed out.
5. Click **Save**.
   *The dialog closes and the message **Device renamed to "Reception Reader West"** appears. The new name appears in the **Device** column.*

### Good to know

- Renaming a device does not rename its door. To rename a door, see [Manage doors and access levels](manage-doors-and-access-levels.html).

## Sync a device

Sync a device when it has missed changes, for example after it was offline. Syncing sends the latest users and schedules from Sentritec One to the device.

1. Click **Devices**.
   *The Devices page opens.*
2. On the device's row, click the three dots at the right end of the row.
   *A menu opens.*
3. Click **Sync Device**.
   *The Sync Device dialog opens, with the device's name under the title. **Users** and **Schedules** are both checked.*

   ![The Sync Device dialog for Reception Reader, with Users and Schedules checked](ui/manage-devices/sync-a-device/03-sync-device-dialog.webp)

4. (Optional) Uncheck what you do not want to send:
   - **Users**: the users allowed through the device's door, and their details
   - **Schedules**: the access schedules and the door exceptions

   **Sync** is greyed out while nothing is checked.
5. Click **Sync**.
   *The message **Syncing device…** appears in the dialog. Then the dialog closes and a message names what was sent, for example **Synced users and schedules to "Reception Reader"**.*

## Reboot a device

Reboot a device when it stops responding or behaves oddly.

> **Important:** The device is offline for about 30 seconds while it restarts. Anyone who uses its reader during that time is refused.

1. Click **Devices**.
   *The Devices page opens.*
2. On the device's row, click the three dots at the right end of the row.
   *A menu opens.*

   ![The menu of a device's row, with Reboot marked](ui/manage-devices/reboot-a-device/02-row-menu-reboot.webp)

3. Click **Reboot**.
   *The Reboot device? dialog opens and names the device.*
4. Click **Reboot**.
   *The message **Sending reboot command…** appears in the dialog. Then the dialog closes and the message **Reboot command sent to "Reception Reader"** appears.*

The device reconnects by itself once it has restarted.

## Decommission a device

Decommission a device when it is taken out of service, or moved to another site. Decommissioning removes the device from your organisation and resets it to factory settings.

> **Warning:** Decommissioning cannot be undone. The device's doors, readers, AUX inputs and AUX outputs are removed with it, and access through those doors stops straight away. A lockdown scenario, AUX input or AUX output that used them loses that trigger or output. Under **Rules that lose a trigger or an output:**, the dialog lists each one.

1. Click **Devices**.
   *The Devices page opens.*
2. On the device's row, click the three dots at the right end of the row.
   *A menu opens.*

   ![The menu of a device's row, with Decommission marked at the bottom](ui/manage-devices/decommission-a-device/02-row-menu-decommission.webp)

3. Click **Decommission**, at the bottom of the menu.
   *The Decommission controller Reception Reader? dialog opens (the dialog says controller for every device). It lists the doors and readers removed with the device, and any rules that lose a trigger or an output.*
4. In **Type Reception Reader to confirm**, enter the device's name exactly as the box label shows it.
   *The **Decommission controller** button becomes available.*
5. Click **Decommission controller**.
   *The dialog closes and the message **"Reception Reader" decommissioned** appears. The device is no longer in the list.*

### Good to know

- The device's event history is kept.
- For a device with no name, the box label asks for its serial number.
- To use the device again, at the same site or another, add it again. See [Add a device](add-devices.html#add-a-device).
