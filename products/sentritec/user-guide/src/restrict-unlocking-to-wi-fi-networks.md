---
title: Wi-Fi Networks
portal: User Admin Portal
section: Configuration
parent: remote-unlock-restrictions
order: 2
summary: Allow people to unlock a building's doors from the Sentritec Pass app only on the building's Wi-Fi, and keep the list of networks up to date.
permission: "**Mobile Restriction**, under **Settings**"
checked: live
---

**WiFi Networks** allows people to unlock a building's doors remotely only when their phone is on one of the building's Wi-Fi networks.

> **Note:** After you click **Edit**, each change saves as soon as you make it. Click **Done** to lock the page again.

> **Important:** Prerequisites:
> - To change **WiFi Networks**, your admin role must also include **Manage Wi-Fi Networks**. Otherwise the switch is greyed out, and you cannot add, change or remove a network.

## Add a Wi-Fi network

Add a Wi-Fi network when phones must be on it to unlock a building's doors from the Sentritec Pass app. A network restricts unlocking only at the buildings it is added to, and only while **WiFi Networks** is turned on.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **WiFi Networks**, in the row above the list:
   1. In **SSID**, enter the network's name exactly as phones show it, for example `MTH-Staff-5G`.
   2. (Optional) Enter the **BSSID** and a **Label**, for example `Tower A staff Wi-Fi`. They only help you tell networks apart: the Sentritec Pass app is checked against the **SSID** alone.
   3. (Optional) In **Building**, select the building whose doors need this network, for example **Tower A (KL HQ — Menara TechHub)**. You can add the network to one building here. To add it to more buildings, see [Add a Wi-Fi network to a building](set-up-sites-and-buildings.html#add-a-wi-fi-network-to-a-building).

   ![The WiFi Networks section in edit mode, with SSID MTH-Staff-5G, Label Tower A staff Wi-Fi and Building Tower A (KL HQ — Menara TechHub) filled in](ui/manage-mobile-restriction/add-a-wifi-network/03-wifi-network-row.webp)

3. Click **Add**.

**Next:** turn on **WiFi Networks**. See [Restrict unlocking to Wi-Fi networks](#restrict-unlocking-to-wi-fi-networks).

### Troubleshooting

**The message Already in the list or This SSID is already in the list appears under SSID**

- **Cause:** A network with this SSID is already in the list.
- **Solution:** To add the network to another building, see [Add a Wi-Fi network to a building](set-up-sites-and-buildings.html#add-a-wi-fi-network-to-a-building).

## Restrict unlocking to Wi-Fi networks

Turn on **WiFi Networks** to allow people to unlock a building's doors from the Sentritec Pass app only on the building's own networks. The phone must be on a network in the building's Wi-Fi allow-list. A building with no network in its Wi-Fi allow-list is not checked.

> **Important:** Prerequisites:
> - The networks must be added, each to its buildings. See [Add a Wi-Fi network](#add-a-wi-fi-network).

> **Warning:** Turning on **WiFi Networks** stops people on any other network unlocking those buildings' doors from the Sentritec Pass app, unless they are exempt. See [Exempt users or groups](exempt-users-from-unlock-restrictions.html#exempt-users-or-groups).

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Turn on **WiFi Networks**.
   *While **WiFi Networks** is on, each building's Wi-Fi allow-list appears on the **Sites** page.*

### Troubleshooting

**A user's Sentritec Pass app reads You are not on an authorized WiFi network.**

- **Cause:** The phone is not on a network in the building's Wi-Fi allow-list, or the network's **SSID** is not spelled exactly as phones show it.
- **Solution:** Ask the person to join one of the building's networks. If they are on it, check the network's **SSID**. See [Change a Wi-Fi network](#change-a-wi-fi-network).

## Change a Wi-Fi network

Change a network when its name changes, or to move it to another building.

> **Warning:** **Building** shows only one of the network's buildings. Selecting a building, or **None**, replaces every building the network is in. To add the network to more buildings, see [Add a Wi-Fi network to a building](set-up-sites-and-buildings.html#add-a-wi-fi-network-to-a-building).

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **WiFi Networks**, click the network's SSID in the list, for example **MTH-Staff-5G**.
   *The network's details move to the row above the list, and **Add** becomes **Save**.*
3. Change the fields you need.
4. Click **Save**.

## Remove a Wi-Fi network

Remove a network when your buildings stop using it.

> **Warning:** A removed network is taken out of every building's Wi-Fi allow-list. To use it again, add it again, then add it to each building.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **WiFi Networks**, click the **Remove network** icon (the bin) on the network's row.
   *If the network is in a building's Wi-Fi allow-list, the **Delete network?** dialog opens and names the buildings. Otherwise the network is removed at once.*
3. In the **Delete network?** dialog, click **Delete**.
