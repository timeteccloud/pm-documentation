---
title: Set Up Sites and Buildings
portal: User Admin Portal
section: Configuration
parent: manage-sites-buildings-and-floors
order: 1
summary: Add your sites and their buildings, and give a building its Wi-Fi network.
permission: Organization
checked: live
---

## Find a site, building or floor

Find a location when you need to check it or change it. Sites opens on the first site in the site list.

1. Go to **Sites**.
2. In **Search sites, buildings, floors…**, above the site list, enter part of the name, for example `Level 8`.
   *The site list shows only the locations whose name matches, with the site and building each one is in.*
3. In the site list, select the site, building or floor. You can also click a building on its site's map, or a floor's slab in its building's drawing.

   | You select | The right of the page shows |
   | --- | --- |
   | A site | The counts **Buildings**, **Doors**, **Devices** and **Users**, a map with the site's buildings, and a **Details** panel with the address, access methods, created date and coordinates |
   | A building | The counts **Floors**, **Doors**, **Devices** and **Users**, a drawing with one slab per floor, and a **Details** panel with the address, the Wi-Fi allow-list (while **WiFi Networks** is on in **Settings › Mobile Restriction**), the created date, the coordinates and the geofence radius |
   | A floor | The counts **Doors**, **Devices**, **Users** and **Emergency exits**, and the floor plan with a pin for each door placed on it. Click a pin to see the door's device, **Auto lock delay**, schedules and access levels |

4. (Optional) To open the **Doors / Access Levels**, **Devices** or **Users** page, click that count. The page lists every door, device or user, not only those at this location. A count of 0 cannot be clicked.

### Troubleshooting

**I can't see the Details panel**
- **Cause:** The panel was hidden with its **Hide** icon, or the building has no floors yet. A building without floors shows no drawing and no **Details** panel.
- **Solution:** Click the **Show details** icon at the top right of the map. For a building without floors, add its floors. See [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building).

## Add a site

Add a site for each location your organisation controls. Buildings, floors and doors all go under a site.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Sites**, under **Organization**. Otherwise **Add Site** does not appear.

1. Go to **Sites**, then click **Add Site**. With no sites yet, click **Add your first site** instead.
2. In the **Add Site** dialog:
   1. In **Site Name**, enter the location's name, for example `KL HQ — Menara TechHub`.
   2. (Optional) To fill in the address and map pin, enter at least three characters in **Search address**, then select the matching address. Or enter the address, **Latitude** and **Longitude** yourself: both coordinates or neither.
   3. (Optional) To move the pin, drag it on the map.
      *The address fields change to the address at the new place.*
   4. (Optional) To draw the site's boundary, click the map at each corner of the site, at least three times. Drag a point to move it, or right-click it to delete it. To start again, click **Clear boundary**.
   5. (Optional) Under **Access methods**, turn off **Bluetooth Unlock** or **Remote Unlock** to stop people using that method at this site.

   ![The Add Site dialog filled in for KL HQ — Menara TechHub](ui/manage-sites-buildings-and-floors/add-a-site/02-add-site-dialog.webp)
3. Click **Create**.

> **Note:** The site's map pin and boundary only show where the site is. They do not limit where the Sentritec Pass app can unlock a door. A building's geofence does that, while **Geofencing** is turned on in **Settings › Mobile Restriction**. See [Restrict unlocking to a geofence](restrict-unlocking-to-a-geofence.html#restrict-unlocking-to-a-geofence).

**Next:** add the site's buildings. See [Add a building](#add-a-building).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why, for example:
  - **Site name is required.**
  - **A site with this name already exists.**
  - **Latitude and longitude must both be set or both be empty.**
  - **Latitude must be between -90 and 90.** or **Longitude must be between -180 and 180.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**The Bluetooth Unlock or Remote Unlock switch is greyed out**
- **Cause:** The method is turned off for your whole organisation in **Settings › Mobile Restriction**. The switch reads **Disabled org-wide — enable in Settings → Mobile Restriction first.**
- **Solution:**
  1. Ask your Full Access Admin to turn the method on under **Access Methods** in **Settings › Mobile Restriction**. A site can only narrow what your organisation allows. See [Turn an unlock method on or off](how-unlock-methods-work.html#turn-an-unlock-method-on-or-off).
  2. Edit the site and turn the method on under **Access methods**. A site added while the method is off is saved with it off, and stays off. See [Edit a site](#edit-a-site).

## Edit a site

Edit a site when its name, address or boundary changes, or to change which unlock methods work there.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Sites**, under **Organization**. Otherwise **Edit site** does not appear.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. Click the **More actions** icon (the three dots), at the top right beside **Add building**, then click **Edit site**.

   ![The site's More actions menu, with Edit site marked](ui/manage-sites-buildings-and-floors/edit-a-site/03-edit-site-menu.webp)

> **Warning:** Turning off **Bluetooth Unlock** or **Remote Unlock** stops everyone using that method at every door of the site.

3. In the **Edit Site** dialog, change the fields you need. They are the same as in [Add a site](#add-a-site).
4. Click **Save**.

## Add a building

Add a building for each structure at a site. Sentritec One creates the building's floors at the same time.

> **Important:** Prerequisites:
> - The site must already exist. See [Add a site](#add-a-site).
> - Your admin role must include **Edit** on **Buildings**, under **Organization**. Otherwise **Add building** does not appear.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. Click **Add building**, at the top right of the site.
3. In the **Add Building** dialog:
   1. In **Building Name**, enter the building's name, for example `Tower A`.
   2. (Optional) Change the address, which starts as the site's. Enter at least three characters in **Search address** and select the address, or change the fields yourself.
   3. (Optional) To place the building, drag its pin on the map.
   4. (Optional) In **Geofence radius**, enter how far from the pin, in meters, a person can unlock the building's doors from the Sentritec Pass app. Leave it empty to use your organisation's default, shown in the box.
   5. In **Number of floors**, enter how many floors the building has, up to 200, for example `12`. It starts at 1.
   6. (Optional) Click **Wi-Fi restriction** and check each network a phone must be on to unlock the building's doors from the Sentritec Pass app. These networks make up the building's Wi-Fi allow-list. Leave it as **No restriction — any network allowed** to allow any network.

   ![The Add Building dialog filled in for Tower A, with the address taken from its site](ui/manage-sites-buildings-and-floors/add-a-building/03-add-building-dialog.webp)
4. Click **Create**.
   *The building's floors are named Level 1 to Level 12.*

> **Note:** The building's geofence and Wi-Fi allow-list limit only the Sentritec Pass app. They apply while **Geofencing** and **WiFi Networks** are turned on in **Settings › Mobile Restriction**. See [Restrict unlocking to a geofence](restrict-unlocking-to-a-geofence.html#restrict-unlocking-to-a-geofence) and [Restrict unlocking to Wi-Fi networks](restrict-unlocking-to-wi-fi-networks.html#restrict-unlocking-to-wi-fi-networks). A keycard, PIN or face at the reader is never checked against them.

**Next:** rename the floors, or upload their floor plans. See [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building).

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why, for example:
  - **Building name is required.**
  - **A building with this name already exists in this site.**
  - **Latitude and longitude must both be set or both be empty.**
  - **Geofence radius must be greater than 0.**
  - **A new building can have at most 200 floors.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**Geofence radius, Latitude and Longitude are greyed out**
- **Cause:** Your role does not include **Configure Geofencing**. The dialog reads **Changing the geofence needs Edit on Mobile Restriction and the Configure Geofencing permission.**
- **Solution:** Ask your Full Access Admin to add Edit on **Mobile Restriction** and **Configure Geofencing** to your role, or to set the geofence for you.

**I can't see Wi-Fi restriction**
- **Cause:** **WiFi Networks** is turned off in **Settings › Mobile Restriction**.
- **Solution:** Ask your Full Access Admin to turn on **WiFi Networks**. See [Restrict unlocking to Wi-Fi networks](restrict-unlocking-to-wi-fi-networks.html#restrict-unlocking-to-wi-fi-networks).

**The building is not on the site map**
- **Cause:** The building has no **Latitude** and **Longitude**. Without them, it also has no geofence.
- **Solution:** Enter the building's address, or its **Latitude** and **Longitude**. See [Edit a building](#edit-a-building).

## Edit a building

Edit a building when its name, address, geofence or Wi-Fi allow-list changes.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Buildings**, under **Organization**. Otherwise **Edit building** does not appear.

1. Go to **Sites**, then select the building in the site list, for example **Tower A**.
2. Click the **More actions** icon (the three dots), at the top right of the building, then click **Edit building**.

> **Warning:** A smaller **Geofence radius**, or a network you remove from **Wi-Fi restriction**, can stop people unlocking the building's doors from the Sentritec Pass app.

3. In the **Edit Building** dialog, change the fields you need. They are the same as in [Add a building](#add-a-building), without **Number of floors**. **Wi-Fi restriction** holds the building's Wi-Fi allow-list.
4. Click **Save**.

## Add a Wi-Fi network to a building

Add a Wi-Fi network when people unlock a building's doors from the Sentritec Pass app on that network. The building's Wi-Fi allow-list names the networks a phone must be on to do so. With no network in the list, the building's doors are not checked against Wi-Fi.

> **Important:** Prerequisites:
> - **WiFi Networks** must be turned on in **Settings › Mobile Restriction**, and the network must be registered there. Otherwise the Wi-Fi allow-list does not appear. See [Add a Wi-Fi network](restrict-unlocking-to-wi-fi-networks.html#add-a-wi-fi-network) and [Restrict unlocking to Wi-Fi networks](restrict-unlocking-to-wi-fi-networks.html#restrict-unlocking-to-wi-fi-networks).
> - Your admin role must include **Edit** on **Buildings**, under **Organization**. Otherwise **Add** does not appear.

1. Go to **Sites**, then select the building in the site list, for example **Tower A**.
2. In the building's **Details** panel, beside **Wi-Fi allow-list**, click **Add**.
3. In the **Add Wi-Fi** dialog, check each network to add. To find one, enter its name in **Search SSID or BSSID**. To check every network in the list, check the box above it.
4. Click **Create**.

> **Warning:** Removing a network stops people on that network unlocking the building's doors from the Sentritec Pass app. It is removed at once, without a dialog.

To remove a network, click the **x** on its name under **Wi-Fi allow-list**.

### Troubleshooting

**The Add Wi-Fi dialog reads No networks to add**
- **Cause:** Every registered network is already in the building's Wi-Fi allow-list.
- **Solution:** Register the new network under **WiFi Networks** in **Settings › Mobile Restriction**, then add it to the building. See [Add a Wi-Fi network](restrict-unlocking-to-wi-fi-networks.html#add-a-wi-fi-network).
