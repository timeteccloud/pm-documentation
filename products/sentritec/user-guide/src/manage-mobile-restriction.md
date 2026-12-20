---
title: Restrict Mobile Unlocking
portal: User Admin Portal
section: Account and settings
order: 6
summary: Set how people can unlock doors from the Sentritec Pass app, and where their phone must be to do it.
permission: "**Mobile Restriction**, under **Settings**"
checked: live
---

The **Mobile Restriction** page turns **Bluetooth Unlock** and **Remote Unlock** on or off for your organisation. It also limits remote unlocks to a building's geofence or Wi-Fi networks.

> **Note:** After you click **Edit**, each change saves as soon as you make it. Click **Done** to lock the page again.

> **Important:** Prerequisites:
> - To change **Access Methods**, your admin role must also include **Configure Access Methods**, under **Settings**. Otherwise its switches and its checkbox are greyed out.
> - To change **Geofencing**, your admin role must also include **Configure Geofencing**. Otherwise the switch and **Default radius for all locations** are greyed out.
> - To change **WiFi Networks**, your admin role must also include **Manage Wi-Fi Networks**. Otherwise the switch is greyed out, and you cannot add, change or remove a network.
> - To change **Exemptions**, your admin role must also include **Manage Exemptions**. Otherwise **Add Exemption** and each row's checkboxes and icon are greyed out.

## Access methods

An unlock method is also set for each site, door and person, and each level can only narrow the one above it. See [How Unlock Methods Work](how-unlock-methods-work.html).

### Turn an unlock method on or off

Turn a method off when your organisation does not use it. Sites, doors and users can only narrow what is turned on here.

> **Warning:** Turning off **Bluetooth Unlock** or **Remote Unlock** stops everyone in your organisation using that method, at every door. Turning off **Remote Unlock** also stops admins unlocking doors from Sentritec One.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Access Methods**, turn on or turn off **Bluetooth Unlock** or **Remote Unlock**.
   *While a method is off, its switch is off and greyed out for every site, door and user. When you turn it back on, each keeps its own setting.*

### Give new users Bluetooth Unlock

Check **Auto-enable Bluetooth for new users** when most people you add unlock doors with their phone over Bluetooth. Users you already have keep their own setting. To change one person's setting, see [Turn an unlock method on or off](sentritec-pass-app.html#turn-an-unlock-method-on-or-off).

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Access Methods**, check or uncheck **Auto-enable Bluetooth for new users**.

## Geofencing and Wi-Fi

**Geofencing** and **WiFi Networks** check only **Remote Unlock** in the Sentritec Pass app. **Bluetooth Unlock**, and a keycard, PIN or face at the reader, are not checked against them.

### Restrict unlocking to a geofence

Turn on **Geofencing** to allow people to unlock a building's doors from the Sentritec Pass app only near the building. The phone must be within the building's **Geofence radius**, or within **Default radius for all locations** if the building has none.

> **Important:** Prerequisites:
> - Each building must have a **Latitude** and **Longitude**. A building without them has no geofence, so its doors are not checked. See [Edit a building](set-up-sites-and-buildings.html#edit-a-building).

> **Warning:** Turning on **Geofencing** stops people outside a building's geofence unlocking its doors from the Sentritec Pass app, unless they are exempt. See [Exempt users or groups](#exempt-users-or-groups).

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Turn on **Geofencing**.
3. (Optional) In **Default radius for all locations**, enter the distance in meters, for example `100`. It starts at 50. The new radius saves when you click outside the box.

#### Troubleshooting

**A user's Sentritec Pass app reads You must be within 50 m of the building to unlock doors.**

- **Cause:** The phone is further from the building than its radius. The number in the message is the radius used.
- **Solution:** Ask the person to move closer. If they are inside the building, increase the building's **Geofence radius** or **Default radius for all locations**.

**A user's Sentritec Pass app reads Location access is required to unlock doors.**

- **Cause:** The phone's location is off, or the Sentritec Pass app is not allowed to use it.
- **Solution:** Ask the person to turn on location for the Sentritec Pass app.

**The message Radius must be above 0. appears under the radius**

- **Cause:** **Default radius for all locations** is not a whole number above 0.
- **Solution:** Enter a whole number of meters, such as `50`.

### Add a Wi-Fi network

Add a Wi-Fi network when phones must be on it to unlock a building's doors from the Sentritec Pass app. A network restricts unlocking only at the buildings it is added to, and only while **WiFi Networks** is turned on.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **WiFi Networks**, in the row above the list:
   1. In **SSID**, enter the network's name exactly as phones show it, for example `MTH-Staff-5G`.
   2. (Optional) Enter the **BSSID** and a **Label**, for example `Tower A staff Wi-Fi`.
   3. (Optional) In **Building**, select the building whose doors need this network, for example **Tower A (KL HQ — Menara TechHub)**. You can add the network to one building here. To add it to more buildings, see [Add a Wi-Fi network to a building](set-up-sites-and-buildings.html#add-a-wi-fi-network-to-a-building).

   ![The WiFi Networks section in edit mode, with SSID MTH-Staff-5G, Label Tower A staff Wi-Fi and Building Tower A (KL HQ — Menara TechHub) filled in](ui/manage-mobile-restriction/add-a-wifi-network/03-wifi-network-row.webp)

3. Click **Add**.

**Next:** turn on **WiFi Networks**. See [Restrict unlocking to Wi-Fi networks](#restrict-unlocking-to-wi-fi-networks).

#### Troubleshooting

**The message Already in the list or This SSID is already in the list appears under SSID**

- **Cause:** A network with this SSID is already in the list.
- **Solution:** To add the network to another building, see [Add a Wi-Fi network to a building](set-up-sites-and-buildings.html#add-a-wi-fi-network-to-a-building).

### Restrict unlocking to Wi-Fi networks

Turn on **WiFi Networks** to allow people to unlock a building's doors from the Sentritec Pass app only on the building's own networks. The phone must be on a network in the building's Wi-Fi allow-list. A building with no network in its Wi-Fi allow-list is not checked.

> **Important:** Prerequisites:
> - The networks must be added, each to its buildings. See [Add a Wi-Fi network](#add-a-wi-fi-network).

> **Warning:** Turning on **WiFi Networks** stops people on any other network unlocking those buildings' doors from the Sentritec Pass app, unless they are exempt. See [Exempt users or groups](#exempt-users-or-groups).

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Turn on **WiFi Networks**.
   *While **WiFi Networks** is on, each building's Wi-Fi allow-list appears on the **Sites** page.*

#### Troubleshooting

**A user's Sentritec Pass app reads You are not on an authorized WiFi network.**

- **Cause:** The phone is not on a network in the building's Wi-Fi allow-list, or the network's **SSID** is not spelled exactly as phones show it.
- **Solution:** Ask the person to join one of the building's networks. If they are on it, check the network's **SSID**. See [Change a Wi-Fi network](#change-a-wi-fi-network).

### Change a Wi-Fi network

Change a network when its name changes, or to move it to another building.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **WiFi Networks**, click the network's SSID in the list, for example **MTH-Staff-5G**.
   *The network's details move to the row above the list, and **Add** becomes **Save**.*
3. Change the fields you need.
4. Click **Save**.

### Remove a Wi-Fi network

Remove a network when your buildings stop using it.

> **Warning:** A removed network is taken out of every building's Wi-Fi allow-list. To use it again, add it again, then add it to each building.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **WiFi Networks**, click the **Remove network** icon (the bin) on the network's row.
   *If the network is in a building's Wi-Fi allow-list, the **Delete network?** dialog opens and names the buildings. Otherwise the network is removed at once.*
3. In the **Delete network?** dialog, click **Delete**.

## Exemptions

### Exempt users or groups

Exempt a person or a user group who must unlock from the Sentritec Pass app wherever they are, such as Management or Security. An exempt person skips the Wi-Fi check, the geofence check or both. A person exempt through their own row or any of their groups is exempt.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Exemptions**, click **Add Exemption**.
3. In the **Add Exemption** dialog:
   1. In **Exempt Type**, select **Individual User** or **User Group**.
   2. In **Select User** or **Select Group**, select the person or group, for example **Facilities**.
   3. **Exempt from WiFi** and **Exempt from GPS** start checked. Uncheck either one if the person must still pass that check.

   ![The Add Exemption dialog with User Group, Facilities, and Exempt from WiFi and Exempt from GPS checked](ui/manage-mobile-restriction/exempt-users-or-groups/03-add-exemption-dialog.webp)

4. Click **Add**.

#### Troubleshooting

**The message This user or group is already exempted appears**

- **Cause:** The person or group already has a row under **Exemptions**.
- **Solution:** Change that row instead. See [Change an exemption](#change-an-exemption).

### Change an exemption

Change an exemption when a person or group must pass the Wi-Fi check or the geofence check again, or no longer.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Exemptions**, on the row of the person or group, check or uncheck **Exempt WiFi** or **Exempt GPS**.

### Remove an exemption

Remove an exemption when the person or group must pass every check again.

> **Warning:** The exemption is removed at once, without a dialog. While **Geofencing** or **WiFi Networks** is on, the person or group's members may no longer be able to unlock doors from where they are.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Exemptions**, click the **Remove exemption** icon (the bin) on the row of the person or group, for example **Facilities**.
