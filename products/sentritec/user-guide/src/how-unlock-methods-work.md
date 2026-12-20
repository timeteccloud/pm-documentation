---
title: Set Up Mobile Unlock
portal: User Admin Portal
section: Configuration
order: 4
summary: Learn how Bluetooth Unlock and Remote Unlock are allowed at four levels, and turn each on or off for your organisation.
permission: "**Mobile Restriction**, under **Settings**"
checked: live
---

**Bluetooth Unlock** and **Remote Unlock** allow people to unlock doors with the Sentritec Pass app. Each method is set at four levels, and a person can use it only where every level allows it.

## Four levels, each narrower than the last

A method turned off at one level is off for everything below it. The switches below it are greyed out until it is turned back on.

| Level | What it decides | Where you set it |
| --- | --- | --- |
| Organisation | Whether anyone can use the method at all. Turning off **Remote Unlock** here also stops admins unlocking doors from Sentritec One | **Settings › Mobile Restriction**, under **Access Methods** |
| Site | Whether the method works at that site's doors. Turning off **Remote Unlock** here also stops admins unlocking these doors from Sentritec One | The site's **Edit Site** dialog, under **Access methods** |
| Door | Whether the method works at that door, and how Bluetooth starts an unlock (its **Trigger**). Turning off **Remote Unlock** here also stops admins unlocking it from Sentritec One | The door's **Access Methods** panel |
| Person | Whether that person can use the method | The **Mobile App** row on the person's **Credentials** tab |

Both methods start on at every level, and each new site and door starts with both on. A new user starts with **Remote Unlock** on, and with **Bluetooth Unlock** on unless you [change it for new users](#set-bluetooth-unlock-for-new-users).

## Where the phone must be

**Geofencing** and **WiFi Networks** limit only **Remote Unlock**. Both start off, so a person can unlock remotely from anywhere until you turn one on.

- While **Geofencing** is on, the phone must be inside the building's geofence.
- While **WiFi Networks** is on, the phone must be on one of the building's Wi-Fi networks.
- While both are on, the phone must pass both checks. The Wi-Fi check comes first, so a phone that fails both gets the Wi-Fi message.

**Bluetooth Unlock**, and a keycard, PIN or face at the reader, are not checked against them.

An exempt person or user group skips the geofence check, the Wi-Fi check or both.

![](figures/how-unlock-methods-work/where-the-phone-must-be.svg)

![Remote Unlock at Tower A, in four places](figures/how-unlock-methods-work/remote-unlock-scenarios.svg)

## Where to set them

- The methods for your whole organisation: [Turn an unlock method on or off](#turn-an-unlock-method-on-or-off)
- The methods at one site: [Edit a site](set-up-sites-and-buildings.html#edit-a-site)
- The methods at one door: [Set a door's access methods](look-after-doors.html#set-a-door-s-access-methods)
- The methods for one person: [Turn an unlock method on or off](sentritec-pass-app.html#turn-an-unlock-method-on-or-off) in [Give Sentritec Pass App Access](sentritec-pass-app.html)
- The geofence: [Restrict unlocking to a geofence](restrict-unlocking-to-a-geofence.html#restrict-unlocking-to-a-geofence)
- Wi-Fi networks: [Restrict unlocking to Wi-Fi networks](restrict-unlocking-to-wi-fi-networks.html#restrict-unlocking-to-wi-fi-networks)
- Exemptions: [Exempt users or groups](exempt-users-from-unlock-restrictions.html#exempt-users-or-groups)

## Turn an unlock method on or off

Turn a method off when your organisation does not use it. Sites, doors and users can only narrow what is turned on here.

> **Note:** After you click **Edit**, each change saves as soon as you make it. Click **Done** to lock the page again.

> **Important:** Prerequisites:
> - To change **Access Methods**, your admin role must also include **Configure Access Methods**, under **Settings**. Otherwise its switches and its checkbox are greyed out.

> **Warning:** Turning off **Bluetooth Unlock** or **Remote Unlock** stops everyone in your organisation using that method, at every door. Turning off **Remote Unlock** also stops admins unlocking doors from Sentritec One.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Access Methods**, turn on or turn off **Bluetooth Unlock** or **Remote Unlock**.
   *While a method is off, its switch is off and greyed out for every site, door and user. When you turn it back on, each keeps its own setting.*

   A site added while a method is off for your organisation starts with that method off. After you turn the method back on, turn it on for that site too. See [Edit a site](set-up-sites-and-buildings.html#edit-a-site).

## Set Bluetooth Unlock for new users

**Auto-enable Bluetooth for new users** starts checked, so each user you add gets **Bluetooth Unlock**. Uncheck it when most people you add do not unlock doors with their phone over Bluetooth.

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Under **Access Methods**, check or uncheck **Auto-enable Bluetooth for new users**.

   Users you already have keep their own setting. To change one person's setting, see [Turn an unlock method on or off](sentritec-pass-app.html#turn-an-unlock-method-on-or-off).
