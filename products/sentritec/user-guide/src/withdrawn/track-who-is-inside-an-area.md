---
title: Track who is inside an area
portal: User Admin Portal
section: Sites and devices
order: 3
summary: Group the doors people enter and leave a space through into an area.
permission: Organization
---

An area is a space people enter and leave through set doors, such as a server room. Each area belongs to one site, and names the readers people enter through and the readers they leave through.

## Add an area

Add an area for each space whose doors you want to group. Its doors are not changed.

> **Important:** Prerequisites:
> - The area's doors must already be on a floor of the site. See [Doors and access levels](manage-doors-and-access-levels.html).
> - Your role must include **Areas** under **Organization**. Otherwise the **Areas** list does not appear.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, below the map, click **Add area**. It is also in the site's **More actions** menu.
3. In the **Configure Area** panel:
   1. In **Name**, enter the area's name, for example `Server Room`.
   2. Click **Entrance Doors**, then check each door or reader people enter through. To find a door, enter its name in **Search doors**. For an **In / Out** door, checking **Entry reader (IN)** also adds **Exit reader (OUT)** to **Exit Doors**.
   3. (Optional) Click **Exit Doors**, then check each door or reader people leave through.
4. Click **Save**.

### Troubleshooting

**A door in the list is greyed out**
- **Cause:** The hint beside the door gives the reason:
  - **In Lobby Area**: the reader is already used by another area. Each reader belongs to one area.
  - **Chosen in Exit Doors** or **Chosen in Entrance Doors**: the reader is selected in the other field of this area. <!-- guide-style: ok -->
  - **No reader device**: the door has no reader on that side.
- **Solution:** Remove the reader from the other area or the other field first. See [Edit an area](#edit-an-area).

**I click Save and the panel stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why, for example:
  - **Enter the area name.**
  - **Select at least one entrance reader.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Save** again.

## Edit an area

Edit an area when its name or doors change.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, select the area, for example **Lobby Area**.
   *The area's page opens on the **Settings** tab, with its site, **Entrance Doors** and **Exit Doors**.*
3. Click **Edit**, at the top right.
4. In the **Configure Area** panel, change the fields you need. They are the same as in [Add an area](#add-an-area).
5. Click **Save**.

## Delete an area

Delete an area when you no longer need it. Its doors are not deleted.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, select the area, for example **Lobby Area**.
3. Click **Delete**, at the top right.
4. In the **Delete area?** dialog, in **Type Lobby Area to confirm**, enter the area's name, letter for letter.

> **Warning:** Deleting an area cannot be undone.

5. Click **Delete area**.
   *The Sites page opens.*
