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

1. Click **Sites**.
   *The Sites page opens, with the first site selected.*
2. In **Search sites, buildings, floors…**, above the site list, enter part of the name, for example `Level 8`.
   *The site list shows only the locations whose name matches, with the site and building each one is in.*

   ![The Sites page with Level 8 in the search box, marked, and the site list showing Level 8 — HR & People Ops under Tower A](ui/manage-sites-buildings-and-floors/find-a-site-building-or-floor/02-search-site-list.webp)

3. In the site list, select the site, building or floor.
   *The right of the page shows its name, its counts and its map, building drawing or floor plan.*

| You select | The right of the page shows |
| --- | --- |
| A site | The counts **Buildings**, **Doors**, **Devices**, **Users** and **Areas**, a map with the site's buildings, a **Details** panel with the address and access methods, and the **Areas** list |
| A building | The counts **Floors**, **Doors**, **Devices** and **Users**, a drawing with one slab per floor, and a **Details** panel with the address, the Wi-Fi allow-list and the geofence radius |
| A floor | The counts **Doors**, **Devices**, **Users** and **Emergency exits**, and the floor plan with a pin for each door placed on it |

### Good to know

- To open a building from its site, click the building on the map. To open a floor from its building, click the floor's slab in the drawing.
- Click the **Doors**, **Devices** or **Users** count to open that page, showing only what is at this location. A count of 0 cannot be clicked.
- To hide the **Details** panel, click its close icon (**Hide**). To bring it back, click the **Show details** icon at the top right of the map.
- A building without floors shows no drawing and no **Details** panel.

## Add a site

Add a site for each location your organisation controls. Buildings, floors and doors all go under a site.

1. Click **Sites › Add Site**.
   *The New Site dialog opens.*
   With no sites yet, click **Add your first site** instead.
2. In **Site Name**, enter the location's name, for example `Penang Office`. **Site Name** is required.
3. (Optional) To fill in the address and map pin, enter at least three characters in **Search address**, then select the matching address.
   *The address fields, **Latitude** and **Longitude** are filled in, and a map with the site's pin appears.*
   Or enter the address, **Latitude** and **Longitude** yourself. **Latitude** and **Longitude** go together: enter both or neither.
4. (Optional) To move the pin, drag it on the map.
   *The address fields change to the address at the new place.*
5. (Optional) To draw the site's boundary, click the map at each corner of the site, at least three times.
   *A dashed line joins the points.* Drag a point to move it, or right-click it to delete it. To start again, click **Clear boundary**.
6. (Optional) Under **Access methods**, turn off **Bluetooth Unlock** or **Remote Unlock** to stop people using that method at this site. Both are on by default.

   ![The New Site dialog for Penang Office, with its address, map pin and access methods](ui/manage-sites-buildings-and-floors/add-a-site/03-new-site-dialog.webp)

7. Click **Create**.
   *The dialog closes and the message **Site "Penang Office" created — add buildings next** appears. The site appears in the site list.*

> **Note:** The map pin and the boundary only show where the site is. They do not limit where the Sentritec Pass app can unlock a door. A building's geofence does, while **Geofencing** is turned on in **Settings › Mobile Restriction**. See [Add a building](#add-a-building).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: **Site Name** is empty, only one of **Latitude** and **Longitude** is filled in, or a latitude is outside −90 to 90 or a longitude outside −180 to 180.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**The Bluetooth Unlock or Remote Unlock switch is greyed out**
- **Cause:** The method is turned off for your whole organisation in **Settings › Mobile Restriction › Access Methods**. The switch reads **Disabled org-wide — enable in Access methods first.**
- **Solution:** Ask your Full Access Admin to turn the method on in Settings. A site can only narrow what your organisation allows.

## Edit a site

Edit a site when its name, address or boundary changes, or to change which unlock methods work there.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, for example **KL HQ — Menara TechHub**.
3. Click the **More actions** icon (the three dots), at the top right beside **Add building**, then click **Edit site**.
   *The Edit Site dialog opens, filled in with the site's details.*

   ![The site's More actions menu, with Edit site marked](ui/manage-sites-buildings-and-floors/edit-a-site/03-edit-site-menu.webp)

4. Change the fields you need. They are the same as in [Add a site](#add-a-site).
5. Click **Save**.
   *The dialog closes and the message **Site "KL HQ — Menara TechHub" updated** appears.*

> **Important:** Turning off **Bluetooth Unlock** or **Remote Unlock** stops everyone using that method at every door of the site.

## Add a building

Add a building for each structure at a site. Sentritec One creates the building's floors at the same time.

> **Important:** Prerequisites:
> - The site must already exist. See [Add a site](#add-a-site).

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, for example **KL HQ — Menara TechHub**.
3. Click **Add building**, at the top right of the site.
   *The Add Building dialog opens. The address, **Latitude** and **Longitude** start with the site's.*
4. In **Building Name**, enter the building's name, for example `Tower C`. **Building Name** is required.
5. (Optional) Change the address. Enter at least three characters in **Search address** and select the address, or change the fields yourself.
6. (Optional) To place the building, drag its pin on the map. The map also shows the site's boundary and its other buildings.
7. (Optional) In **Geofence radius**, enter how far from the pin, in meters, a person can be to unlock the building's doors from the Sentritec Pass app. Leave it empty to use your organisation's default.
8. In **Number of floors**, enter how many floors the building has, for example `3`. It starts at 1.

   ![The Add Building dialog, starting with the KL HQ address and coordinates](ui/manage-sites-buildings-and-floors/add-a-building/04-add-building-dialog.webp)

9. (Optional) Click **Wi-Fi restriction** and check each network a phone must be on to unlock the building's doors from the Sentritec Pass app. The networks you check make up the building's Wi-Fi allow-list.
10. Click **Create**.
    *The dialog closes and the message **Building "Tower C" added to KL HQ — Menara TechHub with 3 floors** appears. The building appears under the site in the site list, with floors named Level 1, Level 2 and Level 3.*

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: **Building Name** is empty, only one of **Latitude** and **Longitude** is filled in, a coordinate is out of range, or **Geofence radius** is 0 or less.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

### Good to know

- The geofence and the Wi-Fi allow-list limit the Sentritec Pass app only while **Geofencing** and **WiFi Networks** are turned on in **Settings › Mobile Restriction**. A keycard, PIN or face at the reader is never checked against them.
- A building with no **Latitude** and **Longitude** has no geofence, and the site map does not show it.
- To rename the floors, see [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building).

## Edit a building

Edit a building when its name, address, geofence or Wi-Fi allow-list changes.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, for example **Tower A**.
3. Click the **More actions** icon (the three dots), at the top right of the building, then click **Edit building**.
   *The Edit Building dialog opens, filled in with the building's details.*

   ![The Edit Building dialog for Tower A, with its address, geofence radius and Wi-Fi restriction](ui/manage-sites-buildings-and-floors/edit-a-building/03-edit-building-dialog.webp)

4. Change the fields you need. They are the same as in [Add a building](#add-a-building), without **Number of floors**.
5. Click **Save**.
   *The dialog closes and the message **Building "Tower A" updated** appears.*

> **Important:** A smaller **Geofence radius**, or a network you remove from the Wi-Fi allow-list, can stop people unlocking the building's doors from the Sentritec Pass app.

## Add a Wi-Fi network to a building

The Wi-Fi allow-list names the networks a phone must be on to unlock the building's doors from the Sentritec Pass app.

> **Important:** Prerequisites:
> - The network must be registered in **Settings › Mobile Restriction › WiFi Networks**, and **WiFi Networks** must be turned on there. Otherwise the Wi-Fi allow-list does not appear.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, for example **Tower A**.
   *The building's **Details** panel appears on the right.*
3. Beside **Wi-Fi allow-list**, click **Add**.
   *The Add Wi-Fi dialog opens. It lists the registered networks the building does not allow yet.*

   ![Tower A's Details panel, with Add beside the Wi-Fi allow-list marked](ui/manage-sites-buildings-and-floors/add-a-wi-fi-network-to-a-building/03-wi-fi-allow-list.webp)

4. Check each network to add. To find one, enter its name in **Search SSID or BSSID**. To check every network in the list, check the box above it.
5. Click **Create**. **Create** is greyed out until you check a network.
   *The dialog closes and the message **1 network added to Tower A** appears. The network appears under **Wi-Fi allow-list**.*

To remove a network, click the **x** on its name under **Wi-Fi allow-list**. The network is removed at once, without a dialog, and the message **Wi-Fi network removed** appears.

> **Important:** Removing a network stops people on that network unlocking the building's doors from the Sentritec Pass app.

### Good to know

- With no network in the list, the section reads **No networks assigned. Mobile unlocks will rely on the geofence alone.**
- When every registered network is already allowed, the dialog reads **No networks to add**. To add a new network, register it in **Settings › Mobile Restriction › WiFi Networks**.
- You can also change the Wi-Fi allow-list when you edit the building. In the Edit Building dialog, the field is named **Wi-Fi restriction**. See [Edit a building](#edit-a-building).
