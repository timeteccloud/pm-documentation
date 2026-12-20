---
title: Add Devices
portal: User Admin Portal
section: Configuration
parent: manage-devices
order: 1
summary: Link a controller or reader to your organisation, or many at once from a CSV file.
permission: Devices
hatnote: Looking to add a door? See [Add a door](add-doors.html#add-a-door).
checked: live
---

## Add a device

Add a device when new hardware is installed at one of your sites. The device is counted under **Unassigned** until a door uses it.

> **Important:** Prerequisites:
> - The device must be powered on and connected, with the serial number from its label to hand.
> - Your admin role must include **Edit** on **Devices**. Otherwise **Add Device** does not appear.

1. Go to **Devices**, then click **Add Device**.
   *The Add Device dialog opens on the **Manual Entry** tab.*
2. In the **Add Device** dialog:
   1. In **Serial number**, enter the serial number exactly as the label shows it, for example `P1V100AB00125`.
   2. (Optional) In **Device name**, enter a name that says where the device is, for example `L12 Finance Entrance`. Leave it empty to use the serial number as the name.

   ![The Add Device dialog on the Manual Entry tab, filled in for L12 Finance Entrance](ui/manage-devices/add-a-device/02-add-device-dialog.webp)
3. Click **Create**.

The device takes your organisation's timezone. To change it, see [Edit a device](look-after-devices.html#edit-a-device).

**Next:** add a door that uses the device. See [Add a door](add-doors.html#add-a-door).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** Sentritec One refused the serial number. The dialog shows one of these messages:
  - **Serial number is required.**
  - **Serial number must be at least 7 characters long**
  - **This serial number is already registered to this account.** The device is already in your organisation's list.
  - **Serial number is not registered in the system. Please contact support to register this device.** <!-- guide-style: ok -->
  - **Serial number is already in use by another company** The device is in another organisation's list.
- **Solution:**
  1. Check the serial number against the device's label, and correct **Serial number**.
  2. If the device is already added, look for it in the list. See [Find a device](check-devices.html#find-a-device).
  3. If the device is in another organisation's list, ask that organisation to delete it, then click **Create** again.
  4. If the serial number matches the label but is still refused, contact Sentritec support.

## Import devices from a CSV file

Import devices when you have many to add at once, for example when an installer hands over a list of serial numbers. Each row of the file becomes one device, counted under **Unassigned** until a door uses it.

> **Important:** Prerequisites:
> - Every device in the file must be powered on and connected.
> - Your spreadsheet program must be able to save a file as CSV.
> - Your admin role must include **Edit** on **Devices**. Otherwise **Add Device** does not appear.

1. Go to **Devices**, then click **Add Device**.
2. Click the **Import CSV** tab.
3. Click **Download CSV template**.
   *The file sentritec-devices-template.csv downloads, with the column names and two example rows.*
4. In the template, replace the example rows with one row per device, then save the file as CSV. A value cannot contain a comma.

   | Column | What to enter | Example |
   | --- | --- | --- |
   | `serialNo` | The serial number on the device's label. Required. | `P1V100AB00126` |
   | `deviceName` | A name that says where the device is. Leave it empty to use the serial number as the name. | `Main Lobby Entrance` |

5. Click **Click to select a CSV file**, then select the file.
   *The dialog lists each device found in the file, each one checked.*

   ![The Import CSV tab listing two devices found in the file, both checked](ui/manage-devices/import-devices-from-a-csv-file/05-csv-device-list.webp)
6. (Optional) Uncheck each device you do not want to add. To check every device again, click **Select all**.
7. Click **Import**, followed by the number of devices, for example **Import 2 Devices**.
   *If any device is refused, the dialog stays open with only the refused devices. The box under them gives each one's serial number and reason.*

**Next:** add a door that uses each device. See [Add a door](add-doors.html#add-a-door).

### Troubleshooting

**The dialog says the CSV must include a "serialNo" column**
- **Cause:** The file has no column named `serialNo`, or has a header row only. The dialog shows one of these messages:
  - **CSV must include a "serialNo" column.**
  - **CSV must have a header row and at least one data row.**
  - **No valid rows found in CSV.**
- **Solution:**
  1. Start from the template, and add at least one row with a `serialNo` value.
  2. Save the file as CSV, then select it again.

**Some devices were not added**
- **Cause:** The box under the list starts with the number not added, for example **2 devices not added**. Then it gives each serial number and its reason, such as a serial number not found or a device already added.
- **Solution:**
  1. Check each refused serial number against its device's label.
  2. Correct the file, then click **← Back** and select the file again.
