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

Rename a device when its name no longer says where it is, for example after the device moves to another door. The door keeps its own name. To rename a door, see [Manage doors and access levels](manage-doors-and-access-levels.html).

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Edit**.
3. In **Device name**, enter the new name, for example `Reception Reader West`.
4. Click **Save**.
   *The new name appears in the **Device** column.*

### Troubleshooting

**Save is greyed out**
- **Cause:** **Device name** is empty, and is outlined in red.
- **Solution:** Enter a name in **Device name**.

## Sync a device

Sync a device when it has missed changes, for example after it was offline. Syncing sends the latest users and schedules from Sentritec One to the device.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Sync Device**.
3. (Optional) Uncheck what you do not want to send, keeping at least one checked:
   - **Users**: the users allowed through the device's door, and their details
   - **Schedules**: the access schedules and the door exceptions
4. Click **Sync**.

## Reboot a device

Reboot a device when it stops responding or behaves oddly. The device reconnects by itself once it has restarted.

> **Important:** The device is offline for about 30 seconds while it restarts. Anyone who uses its reader during that time is refused.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Reboot**.
3. In the **Reboot device?** dialog, click **Reboot**.

## Decommission a device

Decommission a device when it is taken out of service, or moved to another site. Decommissioning removes the device from your organisation and resets it to factory settings. The device's event history is kept.

To use the device again, at the same site or another, add it again. See [Add a device](add-devices.html#add-a-device).

> **Warning:** Decommissioning cannot be undone. The device's doors, readers, AUX inputs and AUX outputs are removed with it, and access through those doors stops straight away. A lockdown scenario, AUX input or AUX output that used them loses that trigger or output. Under **Rules that lose a trigger or an output:**, the dialog lists each one.

1. Go to **Devices**, then click the three dots at the right end of the device's row.

   ![The menu of a device's row, with Decommission marked at the bottom](ui/manage-devices/decommission-a-device/02-row-menu-decommission.webp)

2. Click **Decommission**, at the bottom of the menu.
   *The **Decommission controller Reception Reader?** dialog opens, whatever the kind of device.*
3. In **Type Reception Reader to confirm**, enter the device's name exactly as the box label shows it. For a device with no name, the label asks for its serial number.
4. Click **Decommission controller**.
   *The device is no longer in the list.*
