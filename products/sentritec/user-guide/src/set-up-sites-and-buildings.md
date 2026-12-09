---
title: Set up sites and buildings
portal: User Admin Portal
section: Sites and devices
parent: manage-sites-buildings-and-floors
order: 1
summary: Add your sites and their buildings, and give a building its Wi-Fi network.
permission: Organization
---

## Find a site, building or floor

Find a location when you need to check it or change it. Sites opens on the first site in the site list.

1. Go to **Sites**.
2. In **Search sites, buildings, floors…**, above the site list, enter part of the name, for example `Level 8`.
   *The site list shows only the locations whose name matches, with the site and building each one is in.*
3. In the site list, select the site, building or floor. You can also click a building on its site's map, or a floor's slab in its building's drawing.
   *The right of the page shows its name, its counts and its map, building drawing or floor plan.*

   | You select | The right of the page shows |
   | --- | --- |
   | A site | The counts **Buildings**, **Doors**, **Devices**, **Users** and **Areas**, a map with the site's buildings, a **Details** panel with the address and access methods, and the **Areas** list |
   | A building | The counts **Floors**, **Doors**, **Devices** and **Users**, a drawing with one slab per floor, and a **Details** panel with the address, the Wi-Fi allow-list and the geofence radius |
   | A floor | The counts **Doors**, **Devices**, **Users** and **Emergency exits**, and the floor plan with a pin for each door placed on it. Click a pin to see the door's device, **Auto lock delay**, schedules and access levels |

4. (Optional) To open the **Doors**, **Devices** or **Users** page showing only what is at this location, click that count. A count of 0 cannot be clicked.

### Troubleshooting

**I can't see the Details panel**
- **Cause:** The panel was hidden with its close icon (**Hide**), or the building has no floors yet. A building without floors shows no drawing and no **Details** panel.
- **Solution:** Click the **Show details** icon at the top right of the map. For a building without floors, add its floors. See [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building).

## Add a site

Add a site for each location your organisation controls. Buildings, floors and doors all go under a site.

The site's map pin and boundary only show where the site is. They do not limit where the Sentritec Pass app can unlock a door. A building's geofence does that, while **Geofencing** is turned on in **Settings › Mobile Restriction**.

1. Go to **Sites**, then click **Add Site**. With no sites yet, click **Add your first site** instead.
2. In the **New Site** dialog:
   1. In **Site Name**, enter the location's name, for example `Penang Office`.
   2. (Optional) To fill in the address and map pin, enter at least three characters in **Search address**, then select the matching address. Or enter the address, **Latitude** and **Longitude** yourself: both coordinates or neither.
   3. (Optional) To move the pin, drag it on the map.
      *The address fields change to the address at the new place.*
   4. (Optional) To draw the site's boundary, click the map at each corner of the site, at least three times. Drag a point to move it, or right-click it to delete it. To start again, click **Clear boundary**.
   5. (Optional) Under **Access methods**, turn off **Bluetooth Unlock** or **Remote Unlock** to stop people using that method at this site.

   ![The New Site dialog for Penang Office, with its address, map pin and access methods](ui/manage-sites-buildings-and-floors/add-a-site/03-new-site-dialog.webp)

3. Click **Create**.
   *The site appears in the site list.*

**Next:** add the site's buildings. See [Add a building](#add-a-building).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. For example:
  - **Site Name** is empty.
  - Only one of **Latitude** and **Longitude** is filled in.
  - A latitude is outside −90 to 90, or a longitude outside −180 to 180.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**The Bluetooth Unlock or Remote Unlock switch is greyed out**
- **Cause:** The method is turned off for your whole organisation in **Settings › Mobile Restriction › Access Methods**. The switch reads **Disabled org-wide — enable in Access methods first.**
- **Solution:** Ask your Full Access Admin to turn the method on in Settings. A site can only narrow what your organisation allows.

## Edit a site

Edit a site when its name, address or boundary changes, or to change which unlock methods work there.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. Click the **More actions** icon (the three dots), at the top right beside **Add building**, then click **Edit site**.

   ![The site's More actions menu, with Edit site marked](ui/manage-sites-buildings-and-floors/edit-a-site/03-edit-site-menu.webp)

> **Warning:** Turning off **Bluetooth Unlock** or **Remote Unlock** stops everyone using that method at every door of the site.

3. In the **Edit Site** dialog, change the fields you need. They are the same as in [Add a site](#add-a-site).
4. Click **Save**.

## Add a building

Add a building for each structure at a site. Sentritec One creates the building's floors at the same time.

The building's geofence and Wi-Fi allow-list limit only the Sentritec Pass app. They apply while **Geofencing** and **WiFi Networks** are turned on in **Settings › Mobile Restriction**. A keycard, PIN or face at the reader is never checked against them.

> **Important:** Prerequisites:
> - The site must already exist. See [Add a site](#add-a-site).

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. Click **Add building**, at the top right of the site.
3. In the **Add Building** dialog:
   1. In **Building Name**, enter the building's name, for example `Tower C`.
   2. (Optional) Change the address, which starts as the site's. Enter at least three characters in **Search address** and select the address, or change the fields yourself.
   3. (Optional) To place the building, drag its pin on the map.
   4. (Optional) In **Geofence radius**, enter how far from the pin, in meters, a person can unlock the building's doors from the Sentritec Pass app. Leave it empty to use your organisation's default.
   5. In **Number of floors**, enter how many floors the building has, for example `3`.
   6. (Optional) Click **Wi-Fi restriction** and check each network a phone must be on to unlock the building's doors from the Sentritec Pass app. These networks make up the building's Wi-Fi allow-list.

   ![The Add Building dialog, starting with the KL HQ address and coordinates](ui/manage-sites-buildings-and-floors/add-a-building/04-add-building-dialog.webp)

4. Click **Create**.
   *The building appears under the site in the site list, with floors named Level 1, Level 2 and Level 3.*

**Next:** rename the floors, or upload their floor plans. See [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. For example:
  - **Building Name** is empty.
  - Only one of **Latitude** and **Longitude** is filled in.
  - A coordinate is out of range.
  - **Geofence radius** is 0 or less.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**The building is not on the site map**
- **Cause:** The building has no **Latitude** and **Longitude**. Without them, it also has no geofence.
- **Solution:** Enter the building's address, or its **Latitude** and **Longitude**. See [Edit a building](#edit-a-building).

## Edit a building

Edit a building when its name, address, geofence or Wi-Fi allow-list changes.

1. Go to **Sites**, then select the building in the site list, for example **Tower A**.
2. Click the **More actions** icon (the three dots), at the top right of the building, then click **Edit building**.

> **Warning:** A smaller **Geofence radius**, or a network you remove from **Wi-Fi restriction**, can stop people unlocking the building's doors from the Sentritec Pass app.

3. In the **Edit Building** dialog, change the fields you need. They are the same as in [Add a building](#add-a-building), without **Number of floors**. **Wi-Fi restriction** holds the building's Wi-Fi allow-list.
4. Click **Save**.

## Add a Wi-Fi network to a building

Add a Wi-Fi network when people unlock a building's doors from the Sentritec Pass app on that network. The building's Wi-Fi allow-list names the networks a phone must be on to do so. With no network in the list, mobile unlocks rely on the geofence alone.

> **Important:** Prerequisites:
> - The network must be registered in **Settings › Mobile Restriction › WiFi Networks**, and **WiFi Networks** must be turned on there. Otherwise the Wi-Fi allow-list does not appear.

1. Go to **Sites**, then select the building in the site list, for example **Tower A**.
2. In the building's **Details** panel, beside **Wi-Fi allow-list**, click **Add**.
3. In the **Add Wi-Fi** dialog, check each network to add. To find one, enter its name in **Search SSID or BSSID**. To check every network in the list, check the box above it.
4. Click **Create**.
   *The network appears under **Wi-Fi allow-list**.*

> **Warning:** Removing a network stops people on that network unlocking the building's doors from the Sentritec Pass app. It is removed at once, without a dialog.

To remove a network, click the **x** on its name under **Wi-Fi allow-list**.

### Troubleshooting

**The Add Wi-Fi dialog reads No networks to add**
- **Cause:** Every registered network is already in the building's Wi-Fi allow-list.
- **Solution:** Register the new network in **Settings › Mobile Restriction › WiFi Networks**, then add it to the building.
