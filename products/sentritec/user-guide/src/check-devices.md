---
title: Check devices
portal: User Admin Portal
section: Sites and devices
parent: manage-devices
order: 2
summary: Find a device and check its status, details and configuration.
permission: Devices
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
   | **Unassigned** | Devices not placed on a floor yet. Their details dialog reads **In catalog — not yet installed**. |

3. (Optional) To narrow the list further, use the box under a column heading. Enter part of a name, or check each value to show.
   *The list shows only the rows that match every filter you set.*

   | Column | What to enter or check |
   | --- | --- |
   | **Door** | Part of the door's name |
   | **Status** | Online, Offline |
   | **Firmware** | **Latest**, followed by the latest version number, or **Outdated**. An outdated version is shown in orange. |
   | **Site** | Unassigned, or a site's name |
   | **Building / Floor** | Part of the building's or floor's name |

   ![The Devices page, with the four cards above the list and the filter boxes under the column headings](ui/manage-devices/find-a-device/03-devices-page.webp)

4. (Optional) To save rows as a file, check the box at the start of each row. Then click the download icon in the bar above the list. Its tooltip gives the number of rows, for example **Export 3 rows to Excel**.
5. Click the device's row.
   *The device's details dialog opens. See [View a device's details](#view-a-device-s-details).*

### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no device matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Click the **Total** card.

## View a device's details

View a device's details to check where it is installed, its firmware and its license.

1. Go to **Devices**, then click the device's row, for example **Reception Reader**. To find the device, see [Find a device](#find-a-device).
   *The device's details dialog opens, with the device's name and model as its title.*

   ![The details dialog for Reception Reader](ui/manage-devices/view-a-devices-details/02-device-details.webp)

The dialog shows:

- **Online** or **Offline**, with the time the device last reported, for example **Last seen 3 min ago**
- where the device is, as site › building › floor. A device not placed on a floor yet shows **In catalog — not yet installed**; the **Unassigned** card counts it.
- under **Hardware**: **Door**, **Device name**, **Model**, **Serial number** and **Firmware**. **Update available** appears beside a firmware version older than the latest release. To copy the serial number, click the copy icon beside it.
- under **License**: **License key**, **Status** and **Expires**, or **No license on file**. To copy the license key, click the copy icon beside it.
- under **Accepts**: the credentials the device's reader accepts, for example **Keycard** and **Mobile App**
- at the bottom, the same actions as the row menu:
  - **Edit**: see [Rename a device](look-after-devices.html#rename-a-device)
  - **View Config**: see [View a device's configuration](#view-a-device-s-configuration)
  - **Reboot**: see [Reboot a device](look-after-devices.html#reboot-a-device)
  - **Sync**: see [Sync a device](look-after-devices.html#sync-a-device)
  - **Decommission**: see [Decommission a device](look-after-devices.html#decommission-a-device)

## View a device's configuration

View a device's configuration when you or your installer need its network details or the settings stored on it.

1. Go to **Devices**, then click the three dots at the right end of the device's row.

   ![The menu of a device's row, with View Config marked](ui/manage-devices/view-a-devices-configuration/02-row-menu.webp)

2. Click **View Config**.
   *The Device Config dialog opens, with network details such as **MAC Address** and **IP Address**.*
3. Click **Get Config**.
   *The settings stored on the device appear under **Raw Configuration**.*

   ![The Device Config dialog for Reception Reader, with its settings under Raw Configuration](ui/manage-devices/view-a-devices-configuration/04-device-config-dialog.webp)

4. (Optional) To read the settings from the device again, click **Refresh** beside **Raw Configuration**.
5. (Optional) To paste the settings somewhere else, click **Copy JSON**.
6. Click **Close**.
