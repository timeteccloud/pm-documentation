---
title: Edit, Sync and Delete Devices
portal: User Admin Portal
section: Configuration
parent: manage-devices
order: 3
summary: Edit, sync, reboot or delete a device.
permission: Devices
checked: live
---

## Edit a device

Edit a device when its name no longer says where it is, or its timezone is wrong. For example, the device has moved to another door. The door keeps its own name.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Devices**. Otherwise **Edit** does not appear.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Edit**.
3. In the **Edit device** dialog:
   1. In **Device name**, enter the new name, for example `Main Lobby Entrance West`. To rename a door, see [Doors](manage-doors-and-access-levels.html).
   2. (Optional) In **Timezone**, select the timezone of the device's site.
4. Click **Save**.

### Troubleshooting

**The dialog reads Device name is required.**
- **Cause:** **Device name** is empty.
- **Solution:** Enter a name in **Device name**, then click **Save** again.

## Sync a device

Sync a device when it has missed changes, for example after it was offline. Syncing sends the latest users and schedules from Sentritec One to the device, and they replace what is on the device.

> **Important:** Prerequisites:
> - Your admin role must include **Sync Device**, under **Devices**. Otherwise **Sync Device** does not appear, and **Syncing** cannot be clicked.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Sync Device**.
3. In the **Sync Device** dialog, click **Sync**.
   *The dialog shows **Requesting current state from device…** while Sentritec One waits for the device. When the sync ends, the dialog reads **Sync commands queued**. Beside **Users**, it gives the result, for example **Sync complete: device matches after 1 round(s)**.*
4. Click **Close**. To close the dialog before the device answers, click **Hide**.
   *If you clicked **Hide**, the sync goes on. The notice **Syncing L12 Finance Entrance…** appears, and the device's **Status** is **Syncing** until it ends. To see the progress again, click **View details** in the notice, or click **Syncing** in the device's row.*

**Syncing** also shows while another admin syncs the device, and after you reload the page.

### Troubleshooting

**Beside Users, the dialog reads Device offline: the sync runs when the device is back online**
- **Cause:** The device is offline.
- **Solution:** Click **Close**. The device applies the sync when it comes back online. If it stays **Offline**, check its power and network connection.

**Beside Users, the dialog reads Sync stopped after …**
- **Cause:** The device still differs from Sentritec One after the sync. The text after the colon names the difference. If you clicked **Hide**, the notice **Sync stopped on L12 Finance Entrance** appears instead.
- **Solution:**
  1. Sync the device again.
  2. If the sync stops again, contact Sentritec support with the message.

**A yellow triangle appears after the device's Status**
- **Cause:** The device did not finish start-up, or a sync did not finish. Point at the triangle to read one of these:
  - **The device did not finish start-up. Restart the device.**
  - **Sync problem. Press Sync or contact support.** <!-- guide-style: ok -->
- **Solution:**
  1. For the first message, reboot the device. See [Reboot a device](#reboot-a-device).
  2. For the second message, sync the device again. If the triangle stays, contact Sentritec support.

**The dialog reads A sync is already in progress**
- **Cause:** The device is still syncing, from your earlier sync or another admin's. Sentritec One does not start a second sync, and the dialog shows the running sync's progress.
- **Solution:** Wait until the dialog reads **The sync in progress has ended**, then click **Close**. Sync the device again if it still needs the latest changes.

## Reboot a device

Reboot a device when it stops responding or behaves oddly. The device reconnects by itself once it has restarted.

> **Important:** Prerequisites:
> - Your admin role must include **Reboot Device**, under **Devices**. Otherwise **Reboot** does not appear.

> **Important:** The device is offline for about 30 to 60 seconds while it restarts. An unlock, intercom call or enrolment in progress on it is interrupted.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Reboot**.
3. In the **Reboot device?** dialog, click **Reboot**.

## Delete a device

Delete a device when it is taken out of service, or moved to another organisation.

To use the device again, add it again. See [Add a device](add-devices.html#add-a-device).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Devices**. Otherwise **Delete** does not appear.

> **Warning:** Deleting a device cannot be undone. If a door uses the device, the door loses its reader, and the dialog reads **This device is still in service.** Replace the device first if people must keep getting through that door.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **Delete**, at the bottom of the menu.
3. In the **Delete device?** dialog, click **Delete**.
