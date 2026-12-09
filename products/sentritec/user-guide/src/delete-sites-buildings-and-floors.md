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

Delete a location when your organisation no longer uses it, for example a closed office. You can also delete a floor in [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building), without typing its name.

1. Go to **Sites**, then select the site, building or floor in the site list, for example **Training Centre**.
2. Click the **More actions** icon (the three dots), at the top right, then click **Delete site**, **Delete building** or **Delete floor**.
   *The dialog names what is deleted with the location, for example **2 floors**.*

   ![The More actions menu of the Training Centre building, with Delete building marked](ui/manage-sites-buildings-and-floors/delete-a-site-building-or-floor/03-delete-building-menu.webp)

3. In the dialog, enter the location's name, letter for letter, for example `Training Centre`.

> **Warning:** Deleting a location cannot be undone. Deleting a site also deletes its buildings and their floors. Deleting a building also deletes its floors. Floor plans are deleted with their floors.

4. Click **Delete site**, **Delete building** or **Delete floor**.
   *When you delete a building, the site it was in is selected.*

### Troubleshooting

**The dialog says the location cannot be deleted while these are on it**
- **Cause:** Something still points at the location. The dialog lists each item, by building and floor, and its delete button is greyed out. It can list:
  - **Doors** and **AUX entities** on the site, building or floor. Move or remove them in [Manage doors and access levels](manage-doors-and-access-levels.html).
  - **Controllers** on the site, building or floor. Move or remove them in [Manage devices](manage-devices.html).
  - **Areas** of the site. See [Delete an area](track-who-is-inside-an-area.html#delete-an-area).
  - **Lockdown scenarios** that cover the site. See [Manage doors and access levels](manage-doors-and-access-levels.html).
  - **Allowed Wi-Fi networks**: registered networks limited to the building, or its site, in **Settings › Mobile Restriction › WiFi Networks**. This is not the building's Wi-Fi allow-list.
- **Solution:**
  1. Click **Close**.
  2. Move or remove each listed item.
  3. Delete the location again.
