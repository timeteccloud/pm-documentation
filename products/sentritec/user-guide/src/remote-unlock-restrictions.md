---
title: Remote Unlock Restrictions
portal: User Admin Portal
section: Configuration
order: 5
summary: Limit where people can unlock doors remotely from the Sentritec Pass app, by place or by Wi-Fi network, and exempt the people who must unlock from anywhere.
permission: "**Mobile Restriction**, under **Settings**"
checked: live
---

These checks apply only when someone taps a door's padlock in the Sentritec Pass app, which is **Remote Unlock**. **Bluetooth Unlock**, an admin unlocking a door from Sentritec One, and a keycard, PIN or face at the reader are never checked against them.

## Set in two places

Each check is turned on for your whole organisation in **Settings › Mobile Restriction**, and uses each building's own settings. A building without them is not checked.

| Check | Turned on in Mobile Restriction | Set on each building |
| --- | --- | --- |
| Geofence | **Geofencing**, and **Default radius for all locations** | **Latitude** and **Longitude**, and, if it needs its own, **Geofence radius**. See [Edit a building](set-up-sites-and-buildings.html#edit-a-building) |
| Wi-Fi | **WiFi Networks**, and the list of networks | The building's **Wi-Fi allow-list**. See [Add a Wi-Fi network to a building](set-up-sites-and-buildings.html#add-a-wi-fi-network-to-a-building) |
