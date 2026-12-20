---
title: Restrict Unlocking to a Geofence
portal: User Admin Portal
section: Configuration
parent: how-unlock-methods-work
order: 2
summary: Allow people to unlock a building's doors from the Sentritec Pass app only near the building.
permission: "**Mobile Restriction**, under **Settings**"
checked: live
---

**Geofencing** checks only **Remote Unlock** in the Sentritec Pass app. **Bluetooth Unlock**, and a keycard, PIN or face at the reader, are not checked against it.

> **Note:** After you click **Edit**, each change saves as soon as you make it. Click **Done** to lock the page again.

> **Important:** Prerequisites:
> - To change **Geofencing**, your admin role must also include **Configure Geofencing**. Otherwise the switch and **Default radius for all locations** are greyed out.

## Restrict unlocking to a geofence

Turn on **Geofencing** to allow people to unlock a building's doors from the Sentritec Pass app only near the building. The phone must be within the building's **Geofence radius**, or within **Default radius for all locations** if the building has none.

> **Important:** Prerequisites:
> - Each building must have a **Latitude** and **Longitude**. A building without them has no geofence, so its doors are not checked. See [Edit a building](set-up-sites-and-buildings.html#edit-a-building).

> **Warning:** Turning on **Geofencing** stops people outside a building's geofence unlocking its doors from the Sentritec Pass app, unless they are exempt. See [Exempt users or groups](exempt-users-from-unlock-restrictions.html#exempt-users-or-groups).

1. Go to **Settings › Mobile Restriction**, then click **Edit**.
2. Turn on **Geofencing**.
3. (Optional) In **Default radius for all locations**, enter the distance in meters, for example `100`. It starts at 50. The new radius saves when you click outside the box.

### Troubleshooting

**A user's Sentritec Pass app reads You must be within 50 m of the building to unlock doors.**

- **Cause:** The phone is further from the building than its radius. The number in the message is the radius used.
- **Solution:** Ask the person to move closer. If they are inside the building, increase the building's **Geofence radius** or **Default radius for all locations**.

**A user's Sentritec Pass app reads Location access is required to unlock doors.**

- **Cause:** The phone's location is off, or the Sentritec Pass app is not allowed to use it.
- **Solution:** Ask the person to turn on location for the Sentritec Pass app.

**The message Radius must be above 0. appears under the radius**

- **Cause:** **Default radius for all locations** is not a whole number above 0.
- **Solution:** Enter a whole number of meters, such as `50`.
