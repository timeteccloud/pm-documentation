---
title: Delete sites, buildings and floors
portal: User Admin Portal
section: Sites and devices
parent: manage-sites-buildings-and-floors
order: 4
summary: Delete a site, building or floor you no longer need.
permission: Organization
---

## Delete a site, building or floor

Delete a location when your organisation no longer uses it, for example a closed office.

> **Warning:** Deleting a location cannot be undone. Deleting a site also deletes its buildings and their floors. Deleting a building also deletes its floors. Floor plans are deleted with their floors.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, building or floor, for example **Training Centre**.
3. Click the **More actions** icon (the three dots), at the top right, then click **Delete site**, **Delete building** or **Delete floor**.
   *The Delete building? dialog opens. It names what is deleted with the location, for example **2 floors**.*

   ![The More actions menu of the Training Centre building, with Delete building marked](ui/manage-sites-buildings-and-floors/delete-a-site-building-or-floor/03-delete-building-menu.webp)

4. Enter the location's name, letter for letter, for example `Training Centre`.
   *The **Delete building** button becomes available.*
5. Click **Delete building**.
   *The dialog closes and the message **Building "Training Centre" deleted** appears. The site it was in is selected.*

### Troubleshooting

**The dialog says the location cannot be deleted while these are on it**
- **Cause:** Something still points at the location. The dialog lists each item, by building and floor, and has no delete button:

  | Listed under | Blocks deleting | Move or remove it in |
  | --- | --- | --- |
  | **Doors**, **AUX entities** | A site, building or floor they are on | [Manage doors and access levels](manage-doors-and-access-levels.html) |
  | **Controllers** | A site, building or floor they are on | [Manage devices](manage-devices.html) |
  | **Areas** | Their site | [Delete an area](track-who-is-inside-an-area.html#delete-an-area) |
  | **Lockdown scenarios** | A site they cover | [Manage doors and access levels](manage-doors-and-access-levels.html) |
  | **Allowed Wi-Fi networks** | A building, or its site, that a registered network is limited to in Settings. This is set in Settings, not in the building's Wi-Fi allow-list. | **Settings › Mobile Restriction › WiFi Networks** |

- **Solution:**
  1. Click **Close**.
  2. Move or remove each listed item.
  3. Delete the location again.

### Good to know

- The **Delete floor** icon in [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building) also deletes a floor, without the typed name.
