---
title: Manage devices
portal: User Admin Portal
section: Sites and devices
order: 2
summary: Add devices to your organisation, check their status and details, and rename, sync, reboot or decommission them.
---

A device is any hardware you connect to Sentritec One, such as a controller or a reader. Adding a device links it to your organisation. You then add its doors on the **Doors / Access Levels** page.

This guide covers every task on the Devices page. To open the page, click **Devices** in the side menu. The page lists one row per device, with four cards above the list: **Total**, **Online**, **Offline** and **Unassigned**.

## Before you begin

You need **Full Access Admin**, or a role that includes permission on **Devices**. If you are not sure, ask your Full Access Admin.

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Add devices

### Add a device

Add a device when new hardware is installed at one of your sites. You enter the serial number printed on the device's label.

> **Important:** Before you begin, you need:
> - the device powered on and connected
> - the serial number on the device's label

1. Click **Devices › Add Device**.
   *The Add Device dialog opens on the **Manual Entry** tab.*
2. In **Serial number**, enter the serial number exactly as the label shows it, for example `SNTC-CR-100310`.
3. In **Device name**, enter a name that says where the device is, for example `Level 12 Lift Lobby`.
4. In **Timezone**, select the timezone of the device's site. **Asia/Kuala_Lumpur (GMT+8)** is selected by default.
   The device's door schedules run in this timezone.

   ![The Add Device dialog on the Manual Entry tab, with Serial number, Device name and Timezone filled in](ui/manage-devices/add-a-device/04-add-device-dialog.webp)

5. Click **Create**.
   *The dialog closes and the message **Device "SNTC-CR-100310" claimed** appears. The device is added to the list and counted under **Unassigned** until you add a door that uses it, on the **Doors / Access Levels** page.*

**Serial number**, **Device name** and **Timezone** are required. A required field left empty is outlined in red when you click **Create**.

#### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** **Serial number** or **Device name** is empty, or Sentritec One refuses the serial number. A refused serial number shows one of these messages:
  - **SNTC-CR-100310 does not match a known device model.** Sentritec One reads the device's model from its serial number, and this one matches no model.
  - **SNTC-CR-100310 is already claimed.** The device is already in your organisation's list.
- **Solution:**
  1. Check the serial number against the device's label, and correct **Serial number**.
  2. If the device is already added, look for it in the list. See [Find a device](#find-a-device).

#### Good to know

- The model, such as **Access Core** or **Face Core**, comes from the serial number. You do not select it.
- To change a device's timezone later, click **Controller settings** in the device's row menu (the three dots). The device's settings open on the **Doors / Access Levels** page. See [Manage doors and access levels](manage-doors-and-access-levels.html).
- To place the device on a floor, add a door that uses it, on the **Doors / Access Levels** page. See [Manage doors and access levels](manage-doors-and-access-levels.html).

### Import devices from a CSV file

Import devices when you have many to add at once, for example when an installer hands over a list of serial numbers. Each row of the file becomes one device.

> **Important:** Before you begin, you need:
> - every device in the file powered on and connected
> - a spreadsheet program that can save a file as CSV

- [claim-devices-template.csv](files/claim-devices-template.csv) - The same file as **Download CSV template** in the dialog

1. Click **Devices › Add Device**.
   *The Add Device dialog opens on the **Manual Entry** tab.*
2. Click **Import CSV**.
3. Click **Download CSV template**.
   *The file claim-devices-template.csv downloads. It holds the column names and two example rows.*
4. In the template, replace the example rows with one row per device, then save the file as CSV.
   `serial` is required in every row. The columns are:

   | Column | What to enter | Example |
   | --- | --- | --- |
   | `serial` | The serial number on the device's label. Required. | `SNTC-QF-100301` |
   | `name` | A name that says where the device is. Leave it empty to show the serial number in its place. | `Level 12 Main Entrance` |
   | `timezone` | The timezone of the device's site, written as in the **Timezone** list without the GMT part. Leave it empty to use the timezone you select in step 6. | `Asia/Kuala_Lumpur` |

5. Click **Click to select a CSV file**, then select the file.
   *The file's name appears in the box.*

   ![The Import CSV tab of the Add Device dialog, with Download CSV template marked](ui/manage-devices/import-devices-from-a-csv-file/05-import-csv-tab.webp)

6. In **Timezone**, select the timezone for the rows that have none. **Asia/Kuala_Lumpur (GMT+8)** is selected by default.
7. Click **Create**.
   *If every row is added, the dialog closes and a message gives the number of devices and the file name, for example **3 devices claimed from new-devices.csv**.*
   *If any row is refused, the dialog changes to **CSV import summary**. It gives the number of devices added and lists each refused row with its row number and reason.*
8. If the **CSV import summary** appears, click **Done**.
   *The dialog closes. The added devices are in the list; the refused rows are not.*

#### Troubleshooting

**The box turns red when I click Create**
- **Cause:** No file is selected, or the file has no rows with a serial number.
- **Solution:** Add at least one row with a `serial` value, save the file as CSV and select it again.

**Some rows were not added**
- **Cause:** The summary gives the reason for each row: the serial number matches no known device model, or the device is already added.
- **Solution:**
  1. Check each refused serial number against its device's label.
  2. Make a file with the corrected rows only, and import it, starting again from step 1.

#### Good to know

- The header row is optional.
- A value cannot contain a comma: Sentritec One reads every comma as the start of the next column.
- Every added device is counted under **Unassigned** until you add a door that uses it, on the **Doors / Access Levels** page.

## Check devices

### Find a device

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

#### Troubleshooting

**The list shows No rows match the current filters.**
- **Cause:** A filter from an earlier search is still set, or no device matches every filter.
- **Solution:**
  1. Click the **Clear filters** icon, at the right end of the row of filter boxes.
  2. Click the **Total** card.

#### Good to know

- To sort the list, click a column heading. Click it again to reverse the order.
- A firmware version in orange is older than the latest release.
- **Users**, **Faces**, **Fingerprints** and **Transactions** count what the device holds: the users allowed through its door, their faces and fingerprints, and the access records at its door. A dash means the device's model cannot store that item.
- To save rows as a file, check the box at the start of each row, then click the download icon in the bar above the list. Its tooltip gives the number of rows, for example **Export 3 rows to Excel**.

### View a device's details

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

#### Good to know

- To copy the serial number or the license key, click the copy icon beside it. A message confirms the copy.
- The buttons at the bottom of the dialog open the same dialogs as the row menu: **Edit** ([Rename a device](#rename-a-device)), **View Config** ([View a device's configuration](#view-a-device-s-configuration)), **Reboot** ([Reboot a device](#reboot-a-device)), **Sync** ([Sync a device](#sync-a-device)) and **Decommission** ([Decommission a device](#decommission-a-device)).

### View a device's configuration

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

#### Good to know

- To read the settings from the device again, click **Refresh** beside **Raw Configuration**.
- **Copy JSON** is greyed out until the settings appear.

## Look after devices

### Rename a device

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

#### Good to know

- Renaming a device does not rename its door. To rename a door, see [Manage doors and access levels](manage-doors-and-access-levels.html).

### Sync a device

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

### Reboot a device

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

### Decommission a device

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

#### Good to know

- The device's event history is kept.
- For a device with no name, the box label asks for its serial number.
- To use the device again, at the same site or another, add it again. See [Add a device](#add-a-device).
