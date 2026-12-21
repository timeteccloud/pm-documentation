---
title: Set Up Buildings
portal: User Admin Portal
section: Configuration
parent: manage-sites-buildings-and-floors
order: 2
summary: Add, edit and delete the buildings at a site, and set each building's geofence and Wi-Fi allow-list.
permission: Organization
checked: live
---

## Add a building

Add a building for each structure at a site. Sentritec One creates the building's floors at the same time.

> **Important:** Prerequisites:
> - The site must already exist. See [Add a site](set-up-sites.html#add-a-site).

1. Go to **Sites**, then select the site in the site list.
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
- **Solution:** Ask a Full Access Admin to add Edit on **Mobile Restriction** and **Configure Geofencing** to your role, or to set the geofence for you.

**I can't see Wi-Fi restriction**
- **Cause:** **WiFi Networks** is turned off in **Settings › Mobile Restriction**.
- **Solution:** Ask your Full Access Admin to turn on **WiFi Networks**. See [Restrict unlocking to Wi-Fi networks](restrict-unlocking-to-wi-fi-networks.html#restrict-unlocking-to-wi-fi-networks).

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

Add a Wi-Fi network when people unlock a building's doors from the Sentritec Pass app on that network. The building's Wi-Fi allow-list names the networks a phone must be on to do so. With no network in the list, the building's doors are not checked against Wi-Fi.

> **Important:** Prerequisites:
> - **WiFi Networks** must be turned on in **Settings › Mobile Restriction**, and the network must be registered there. Otherwise the Wi-Fi allow-list does not appear. See [Add a Wi-Fi network](restrict-unlocking-to-wi-fi-networks.html#add-a-wi-fi-network) and [Restrict unlocking to Wi-Fi networks](restrict-unlocking-to-wi-fi-networks.html#restrict-unlocking-to-wi-fi-networks).
> - Your role must include Edit on **Buildings**. Otherwise **Add** does not appear.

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

## Delete a building

Delete a building when your organisation no longer uses it. Its doors are not deleted: they become unassigned, and each one can be moved to another floor in [Doors](manage-doors-and-access-levels.html).

1. Go to **Sites**, then select the building in the site list, for example **Tower A**.
2. Click the **More actions** icon (the three dots), at the top right of the building, then click **Delete building**.
   *The **Delete building?** dialog opens. It names how many floors are deleted with the building, for example **12 floors**, and how many doors become unassigned.*

   ![The More actions menu of the Tower A building, with Delete building marked](ui/manage-sites-buildings-and-floors/delete-a-site-building-or-floor/03-delete-building-menu.webp)

3. In **Type Tower A to confirm**, enter the building's name, letter for letter.

> **Warning:** Deleting a building cannot be undone. It also deletes the building's floors and their floor plans.

4. Click **Delete building**.

### Troubleshooting

**Delete building is greyed out**
- **Cause:** The name in the box does not match the building's name, letter for letter, capitals included.
- **Solution:** Enter the name exactly as the dialog shows it.
