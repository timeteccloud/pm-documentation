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

Find a device when you need to check one device's status or act on it. The list filters by door, status, firmware, site and floor.

1. Click **Devices**.
   *The Devices page opens. The list shows 10 devices to a page.*
2. (Optional) To show one kind of device, click a card above the list, for example **Offline**.
   *The card is highlighted, and the list shows only those devices. Click the card again to show every device.*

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
   | **Firmware** | **Latest**, followed by the latest version number, or **Outdated** |
   | **Site** | Unassigned, or a site's name |
   | **Building / Floor** | Part of the building's or floor's name |

   ![The Devices page, with the four cards above the list and the filter boxes under the column headings](ui/manage-devices/find-a-device/03-devices-page.webp)

4. Click the device's row.
   *The device's details dialog opens. See [View a device's details](#view-a-device-s-details).*

### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no device matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Click the **Total** card.

### Good to know

- To sort the list, click a column heading. Click it again to reverse the order.
- A firmware version in orange is older than the latest release.
- **Users**, **Faces**, **Fingerprints** and **Transactions** count what the device holds: the users allowed through its door, their faces and fingerprints, and the access records at its door. A dash means the device's model cannot store that item.
- To save rows as a file, check the box at the start of each row, then click the download icon in the bar above the list. Its tooltip gives the number of rows, for example **Export 3 rows to Excel**.

## View a device's details

View a device's details to check where it is installed, its firmware and its license.

1. Click **Devices**.
   *The Devices page opens.*
2. Click the device's row, for example **Reception Reader**. To find the device, see [Find a device](#find-a-device).
   *The device's details dialog opens, with the device's name and model as its title.*

   ![The details dialog for Reception Reader](ui/manage-devices/view-a-devices-details/02-device-details.webp)

The dialog shows:

- **Online** or **Offline**, with the time the device last reported, for example **Last seen 3 min ago**
- where the device is, as site › building › floor, or **In catalog — not yet installed** for a device not placed on a floor yet (a device the **Unassigned** card counts)
- under **Hardware**: **Door**, **Device name**, **Model**, **Serial number** and **Firmware**. **Update available** appears beside a firmware version older than the latest release.
- under **License**: **License key**, **Status** and **Expires**, or **No license on file**
- under **Accepts**: the credentials the device's reader accepts, for example **Keycard** and **Mobile App**

### Good to know

- To copy the serial number or the license key, click the copy icon beside it. A message confirms the copy.
- The buttons at the bottom of the dialog open the same dialogs as the row menu: **Edit** ([Rename a device](look-after-devices.html#rename-a-device)), **View Config** ([View a device's configuration](#view-a-device-s-configuration)), **Reboot** ([Reboot a device](look-after-devices.html#reboot-a-device)), **Sync** ([Sync a device](look-after-devices.html#sync-a-device)) and **Decommission** ([Decommission a device](look-after-devices.html#decommission-a-device)).

## View a device's configuration

View a device's configuration when you or your installer need its network details or the settings stored on it.

1. Click **Devices**.
   *The Devices page opens.*
2. On the device's row, click the three dots at the right end of the row.
   *A menu opens.*

   ![The menu of a device's row, with View Config marked](ui/manage-devices/view-a-devices-configuration/02-row-menu.webp)

3. Click **View Config**.
   *The Device Config dialog opens. It shows **Device Name**, **Serial**, **Model**, **Firmware**, **MAC Address**, **IP Address**, **Status** and **Last Seen**.*
4. Click **Get Config**.
   *The message **Fetching config from device…** appears. Then the settings stored on the device appear under **Raw Configuration**.*

   ![The Device Config dialog for Reception Reader, with its settings under Raw Configuration](ui/manage-devices/view-a-devices-configuration/04-device-config-dialog.webp)

5. (Optional) To paste the settings somewhere else, click **Copy JSON**.
   *The message **Configuration copied to clipboard** appears.*
6. Click **Close**.

### Good to know

- To read the settings from the device again, click **Refresh** beside **Raw Configuration**.
- **Copy JSON** is greyed out until the settings appear.
