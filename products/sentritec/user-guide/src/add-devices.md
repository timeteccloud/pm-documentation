---
title: Add devices
portal: User Admin Portal
section: Sites and devices
parent: manage-devices
order: 1
summary: Link a controller or reader to your organisation, or many at once from a CSV file.
permission: Devices
hatnote: Looking to add a door? See [Add a door](add-doors.html#add-a-door).
---

## Add a device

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

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** **Serial number** or **Device name** is empty, or Sentritec One refuses the serial number. A refused serial number shows one of these messages:
  - **SNTC-CR-100310 does not match a known device model.** Sentritec One reads the device's model from its serial number, and this one matches no model.
  - **SNTC-CR-100310 is already claimed.** The device is already in your organisation's list.
- **Solution:**
  1. Check the serial number against the device's label, and correct **Serial number**.
  2. If the device is already added, look for it in the list. See [Find a device](check-devices.html#find-a-device).

### Good to know

- The model, such as **Access Core** or **Face Core**, comes from the serial number. You do not select it.
- To change a device's timezone later, click **Controller settings** in the device's row menu (the three dots). The device's settings open on the **Doors / Access Levels** page. See [Manage doors and access levels](manage-doors-and-access-levels.html).
- To place the device on a floor, add a door that uses it, on the **Doors / Access Levels** page. See [Manage doors and access levels](manage-doors-and-access-levels.html).

## Import devices from a CSV file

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

### Troubleshooting

**The box turns red when I click Create**
- **Cause:** No file is selected, or the file has no rows with a serial number.
- **Solution:** Add at least one row with a `serial` value, save the file as CSV and select it again.

**Some rows were not added**
- **Cause:** The summary gives the reason for each row: the serial number matches no known device model, or the device is already added.
- **Solution:**
  1. Check each refused serial number against its device's label.
  2. Make a file with the corrected rows only, and import it, starting again from step 1.

### Good to know

- The header row is optional.
- A value cannot contain a comma: Sentritec One reads every comma as the start of the next column.
- Every added device is counted under **Unassigned** until you add a door that uses it, on the **Doors / Access Levels** page.
