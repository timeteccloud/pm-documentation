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

Add a device when new hardware is installed at one of your sites. The device is counted under **Unassigned** until you add a door that uses it.

> **Important:** Prerequisites:
> - The device must be powered on and connected, with the serial number from its label to hand.

1. Go to **Devices**, then click **Add Device**.

2. In the **Add Device** dialog:
   1. In **Serial number**, enter the serial number exactly as the label shows it, for example `SNTC-CR-100310`. Sentritec One reads the model, such as **Access Core** or **Face Core**, from it.
   2. In **Device name**, enter a name that says where the device is, for example `Level 12 Lift Lobby`.
   3. In **Timezone**, select the timezone of the device's site. The device's door schedules run in this timezone. To change it later, see [Change a controller's settings](manage-controllers.html#change-a-controller-s-settings).

   ![The Add Device dialog on the Manual Entry tab, with Serial number, Device name and Timezone filled in](ui/manage-devices/add-a-device/04-add-device-dialog.webp)

3. Click **Create**.
   *The device appears in the list.*

**Next:** add a door that uses the device, which places the device on a floor. See [Add a door](add-doors.html#add-a-door).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** **Serial number** or **Device name** is empty, or Sentritec One refuses the serial number with one of these messages:
  - **SNTC-CR-100310 does not match a known device model.** The serial number matches no model.
  - **SNTC-CR-100310 is already claimed.** The device is already in your organisation's list.
- **Solution:**
  1. Check the serial number against the device's label, and correct **Serial number**.
  2. If the device is already added, look for it in the list. See [Find a device](check-devices.html#find-a-device).

## Import devices from a CSV file

Import devices when you have many to add at once, for example when an installer hands over a list of serial numbers. Each row of the file becomes one device, counted under **Unassigned** until you add a door that uses it.

> **Important:** Prerequisites:
> - Every device in the file must be powered on and connected.
> - Your spreadsheet program must be able to save a file as CSV.

- [claim-devices-template.csv](files/claim-devices-template.csv) - The same file as **Download CSV template** in the dialog

1. Go to **Devices**, then click **Add Device**.
2. Click **Import CSV**.
3. Click **Download CSV template**.
   *The file claim-devices-template.csv downloads, with the column names and two example rows.*
4. In the template, replace the example rows with one row per device, then save the file as CSV. A value cannot contain a comma: Sentritec One reads every comma as the start of the next column.

   | Column | What to enter | Example |
   | --- | --- | --- |
   | `serial` | The serial number on the device's label. Required. | `SNTC-QF-100301` |
   | `name` | A name that says where the device is. Leave it empty to show the serial number in its place. | `Level 12 Main Entrance` |
   | `timezone` | The timezone of the device's site, written as in the **Timezone** list without the GMT part. Leave it empty to use the timezone you select in step 6. | `Asia/Kuala_Lumpur` |

5. Click **Click to select a CSV file**, then select the file.
   *The file's name appears in the box.*

   ![The Import CSV tab of the Add Device dialog, with Download CSV template marked](ui/manage-devices/import-devices-from-a-csv-file/05-import-csv-tab.webp)

6. In **Timezone**, select the timezone for the rows that have none.
7. Click **Create**.
   *The devices appear in the list. If any row is refused, the **CSV import summary** lists it with its row number and reason.*
8. If the **CSV import summary** appears, click **Done**.

**Next:** add a door that uses each device, which places the device on a floor. See [Add a door](add-doors.html#add-a-door).

### Troubleshooting

**The box turns red when I click Create**
- **Cause:** No file is selected, or the file has no rows with a serial number.
- **Solution:**
  1. Add at least one row with a `serial` value, and save the file as CSV.
  2. Select the file again.

**Some rows were not added**
- **Cause:** The **CSV import summary** gives the reason for each row:
  - The serial number matches no known device model.
  - The device is already added.
- **Solution:**
  1. Check each refused serial number against its device's label.
  2. Make a file with the corrected rows only, and import it, starting again from step 1.
