---
title: Set Up Sites
portal: User Admin Portal
section: Configuration
parent: manage-sites-buildings-and-floors
order: 1
summary: Add a site for each of your locations.
permission: Organization
checked: live
---

## Add a site

Add a site for each of your locations. Buildings, floors and doors all go under a site.

1. Go to **Sites**, then click **Add Site**.
2. In the **Add Site** dialog:
   1. In **Site Name**, enter the location's name.
   2. (Optional) Fill in the address in one of two ways:
      - Search: enter at least three characters in **Search address**, then select the address. The rest of the address, the coordinates and the map pin fill in automatically.
      - Manual: fill in the address fields and the coordinates yourself.

      ![Typing KLC in Search address: after three characters, matching addresses appear; selecting KLCC fills in the address, latitude and longitude](ui/manage-sites-buildings-and-floors/add-a-site/02-search-address.gif)

   3. (Optional) If the pin is not on your building, drag it to the right place on the map.
      *The latitude and longitude change to match the new place.*

3. Click **Create**.

> **Note:** The site's map pin only shows where the site is. It does not limit where the Sentritec Pass app can unlock a door. A building's geofence does that.

**Next:** add the site's buildings. See [Add a building](set-up-buildings.html#add-a-building).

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
