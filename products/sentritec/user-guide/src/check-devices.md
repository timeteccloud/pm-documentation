---
title: Check Device Status and Details
portal: User Admin Portal
section: Configuration
parent: manage-devices
order: 2
summary: Find a device and check its status, details, configuration and users.
permission: Devices
checked: live
---

## Find a device

Find a device when you need to check one device's status or act on it.

1. Go to **Devices**.
2. (Optional) To show one kind of device, click a card above the list, for example **Offline**. Click the card again to show every device.

   | Card | The list shows |
   | --- | --- |
   | **Total** | Every device |
   | **Online** | Devices reporting to Sentritec One now |
   | **Offline** | Devices not reporting to Sentritec One |
   | **Unassigned** | Devices that no door uses yet |

3. (Optional) To narrow the list further, use the box under a column heading. Enter part of a value, or select one value from the list.

   | Column | What to enter or select |
   | --- | --- |
   | **Device** | Part of the device's name or model |
   | **Door** | Part of the door's name |
   | **Serial No.** | Part of the serial number |
   | **Status** | **Online** or **Offline** |
   | **Firmware** | A firmware version |
   | **Site** | **Unassigned**, or a site's name |
   | **Building / Floor** | Part of the building's or floor's name |

   A yellow triangle after a device's **Status** means the device did not finish start-up or a sync. Point at it to read what to do. See [Sync a device](look-after-devices.html#sync-a-device).

   ![The Devices page with three devices online, the cards above the list and a filter box under each column heading](ui/manage-devices/find-a-device/03-devices-page.webp)

4. (Optional) To save rows as a file, check the box at the start of each row. Then click the **Export to CSV** icon in the bar above the list.
   *The file devices.csv downloads, with one line per row you checked.*
5. Click the device's row.
   *The device's details dialog opens, with the device's name and model as its title.*

   ![The details dialog of L12 Finance Entrance, an Access Core Pro: online, its hardware and details, and the actions at the bottom](ui/manage-devices/view-a-devices-details/02-device-details.webp)

The dialog shows:

- **Online** or **Offline**, with the time the device last reported, for example **Last seen 3 min ago**, and the time it last synced (**Last synced:**)
- where the device is, as site › building › floor. A device with no location shows **In catalog — not yet installed**.
- under **Hardware**: **Door**, **Device name**, **Model**, **Type**, **Serial number** and **Firmware**. To copy the serial number, click the **Copy serial number** icon beside it.
- under **Details**: **Timezone**, **MAC address**, **IP address**, **Floor**, **Location** and **Installed**
- under **Device Capacity**, once the device has reported them: the number of **Users** and **Schedules** stored on the device, with the device's limit. To ask the device for them, see [Ask a device for its current settings](#ask-a-device-for-its-current-settings).
- at the bottom, the same actions as the row menu:
  - **Edit**: see [Edit a device](look-after-devices.html#edit-a-device)
  - **View Config**: see [Ask a device for its current settings](#ask-a-device-for-its-current-settings)
  - **Reboot**: see [Reboot a device](look-after-devices.html#reboot-a-device)
  - **Sync**: see [Sync a device](look-after-devices.html#sync-a-device)
  - **Delete**: see [Delete a device](look-after-devices.html#delete-a-device)


### Troubleshooting

**The list shows No devices match your filters.**
- **Cause:** A filter from an earlier search is still set, or no device matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Click the **Total** card.

## Ask a device for its current settings

Ask a device for its settings when you or your installer need its network details, or to ask the device for its current counts.

> **Important:** Prerequisites:
> - Your admin role must include **View Device Config**, under **Devices**. Otherwise **View Config** does not appear.

1. Go to **Devices**, then click the three dots at the right end of the device's row.

   ![The row menu of L12 Finance Entrance: Edit, View Config, Reboot, Sync Device, Hardware Settings, View Users and Delete](ui/manage-devices/view-a-devices-configuration/02-row-menu.webp)
2. Click **View Config**.
   *The Device Config dialog opens, with the device's network details.*
3. (Optional) To ask the device for its current counts of users, schedules and holidays, click **Get Config**.
   *The dialog closes. The device answers the next time it reports, and its details dialog updates.*
4. (Optional) To paste the settings stored on the device somewhere else, click **Copy JSON**. It appears once the device has reported its settings.
5. Click **Close**.

## See who a device lets in

See a device's users when you need to check that the right people can use its door.

1. Go to **Devices**, then click the three dots at the right end of the device's row.
2. Click **View Users**.
   *The Device Users dialog opens, with the device's name, serial number and door under its title. It lists each user's **User ID**, **Name** and **Department**, and under **Credentials** whether they have a **Face**, **Card** or **PIN**.*

### Troubleshooting

**The dialog reads No users assigned to this device**
- **Cause:** The device is not used by a door, or no access level gives anyone that door.
- **Solution:** Add a door that uses the device, then give a user group an access level with that door. See [Add a door](add-doors.html#add-a-door).

**I can't see the Credentials column**
- **Cause:** Your role cannot view **Access credential (PIN, Keycard, Face)** on its **Privacy** tab.
- **Solution:** Ask your Full Access Admin to add it to your role.
