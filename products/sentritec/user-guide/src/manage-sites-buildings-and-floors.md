---
title: Manage sites, buildings and floors
portal: User Admin Portal
section: Sites and devices
order: 1
summary: Record your organisation's sites, buildings and floors, upload floor plans, pin each door on its plan and track who is inside an area.
---

Every door in Sentritec One sits on a floor. A site is one location, such as an office, a tower or a campus. Each site has buildings, and each building has floors. A floor can have a floor plan, with a pin where each of its doors is.

This guide covers every task on the Sites page. To open the page, click **Sites** in the side menu. The left of the page is the site list: each site, with its buildings under it and each building's floors under that. The right of the page shows what you select in the site list.

## Before you begin

- You need an admin role that includes permission on **Organization**. If you are not sure, ask your Full Access Admin.

> **Note:** The side menu shows icons only. Point at an icon to see its name.

## Set up sites and buildings

### Find a site, building or floor

Find a location when you need to check it or change it. Sites opens on the first site in the site list.

1. Click **Sites**.
   *The Sites page opens, with the first site selected.*
2. In **Search sites, buildings, floors…**, above the site list, enter part of the name, for example `Level 8`.
   *The site list shows only the locations whose name matches, with the site and building each one is in.*

   ![The Sites page with Level 8 in the search box, marked, and the site list showing Level 8 — HR & People Ops under Tower A](ui/manage-sites-buildings-and-floors/find-a-site-building-or-floor/02-search-site-list.webp)

3. In the site list, select the site, building or floor.
   *The right of the page shows its name, its counts and its map, building drawing or floor plan.*

| You select | The right of the page shows |
| --- | --- |
| A site | The counts **Buildings**, **Doors**, **Devices**, **Users** and **Areas**, a map with the site's buildings, a **Details** panel with the address and access methods, and the **Areas** list |
| A building | The counts **Floors**, **Doors**, **Devices** and **Users**, a drawing with one slab per floor, and a **Details** panel with the address, the Wi-Fi allow-list and the geofence radius |
| A floor | The counts **Doors**, **Devices**, **Users** and **Emergency exits**, and the floor plan with a pin for each door placed on it |

#### Good to know

- To open a building from its site, click the building on the map. To open a floor from its building, click the floor's slab in the drawing.
- Click the **Doors**, **Devices** or **Users** count to open that page, showing only what is at this location. A count of 0 cannot be clicked.
- To hide the **Details** panel, click its close icon (**Hide**). To bring it back, click the **Show details** icon at the top right of the map.
- A building without floors shows no drawing and no **Details** panel.

### Add a site

Add a site for each location your organisation controls. Buildings, floors and doors all go under a site.

1. Click **Sites › Add Site**.
   *The New Site dialog opens.*
   With no sites yet, click **Add your first site** instead.
2. In **Site Name**, enter the location's name, for example `Penang Office`. **Site Name** is required.
3. (Optional) To fill in the address and map pin, enter at least three characters in **Search address**, then select the matching address.
   *The address fields, **Latitude** and **Longitude** are filled in, and a map with the site's pin appears.*
   Or enter the address, **Latitude** and **Longitude** yourself. **Latitude** and **Longitude** go together: enter both or neither.
4. (Optional) To move the pin, drag it on the map.
   *The address fields change to the address at the new place.*
5. (Optional) To draw the site's boundary, click the map at each corner of the site, at least three times.
   *A dashed line joins the points.* Drag a point to move it, or right-click it to delete it. To start again, click **Clear boundary**.
6. (Optional) Under **Access methods**, turn off **Bluetooth Unlock** or **Remote Unlock** to stop people using that method at this site. Both are on by default.

   ![The New Site dialog for Penang Office, with its address, map pin and access methods](ui/manage-sites-buildings-and-floors/add-a-site/03-new-site-dialog.webp)

7. Click **Create**.
   *The dialog closes and the message **Site "Penang Office" created — add buildings next** appears. The site appears in the site list.*

> **Note:** The map pin and the boundary only show where the site is. They do not limit where the Sentritec Pass app can unlock a door. A building's geofence does, while **Geofencing** is turned on in **Settings › Mobile Restriction**. See [Add a building](#add-a-building).

#### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: **Site Name** is empty, only one of **Latitude** and **Longitude** is filled in, or a latitude is outside −90 to 90 or a longitude outside −180 to 180.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

**The Bluetooth Unlock or Remote Unlock switch is greyed out**
- **Cause:** The method is turned off for your whole organisation in **Settings › Mobile Restriction › Access Methods**. The switch reads **Disabled org-wide — enable in Access methods first.**
- **Solution:** Ask your Full Access Admin to turn the method on in Settings. A site can only narrow what your organisation allows.

### Edit a site

Edit a site when its name, address or boundary changes, or to change which unlock methods work there.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, for example **KL HQ — Menara TechHub**.
3. Click the **More actions** icon (the three dots), at the top right beside **Add building**, then click **Edit site**.
   *The Edit Site dialog opens, filled in with the site's details.*

   ![The site's More actions menu, with Edit site marked](ui/manage-sites-buildings-and-floors/edit-a-site/03-edit-site-menu.webp)

4. Change the fields you need. They are the same as in [Add a site](#add-a-site).
5. Click **Save**.
   *The dialog closes and the message **Site "KL HQ — Menara TechHub" updated** appears.*

> **Important:** Turning off **Bluetooth Unlock** or **Remote Unlock** stops everyone using that method at every door of the site.

### Add a building

Add a building for each structure at a site. Sentritec One creates the building's floors at the same time.

> **Important:** Before you begin:
> - The site must already exist. See [Add a site](#add-a-site).

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, for example **KL HQ — Menara TechHub**.
3. Click **Add building**, at the top right of the site.
   *The Add Building dialog opens. The address, **Latitude** and **Longitude** start with the site's.*
4. In **Building Name**, enter the building's name, for example `Tower C`. **Building Name** is required.
5. (Optional) Change the address. Enter at least three characters in **Search address** and select the address, or change the fields yourself.
6. (Optional) To place the building, drag its pin on the map. The map also shows the site's boundary and its other buildings.
7. (Optional) In **Geofence radius**, enter how far from the pin, in meters, a person can be to unlock the building's doors from the Sentritec Pass app. Leave it empty to use your organisation's default.
8. In **Number of floors**, enter how many floors the building has, for example `3`. It starts at 1.

   ![The Add Building dialog, starting with the KL HQ address and coordinates](ui/manage-sites-buildings-and-floors/add-a-building/04-add-building-dialog.webp)

9. (Optional) Click **Wi-Fi restriction** and check each network a phone must be on to unlock the building's doors from the Sentritec Pass app. The networks you check make up the building's Wi-Fi allow-list.
10. Click **Create**.
    *The dialog closes and the message **Building "Tower C" added to KL HQ — Menara TechHub with 3 floors** appears. The building appears under the site in the site list, with floors named Level 1, Level 2 and Level 3.*

#### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid: **Building Name** is empty, only one of **Latitude** and **Longitude** is filled in, a coordinate is out of range, or **Geofence radius** is 0 or less.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

#### Good to know

- The geofence and the Wi-Fi allow-list limit the Sentritec Pass app only while **Geofencing** and **WiFi Networks** are turned on in **Settings › Mobile Restriction**. A keycard, PIN or face at the reader is never checked against them.
- A building with no **Latitude** and **Longitude** has no geofence, and the site map does not show it.
- To rename the floors, see [Manage the floors of a building](#manage-the-floors-of-a-building).

### Edit a building

Edit a building when its name, address, geofence or Wi-Fi allow-list changes.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, for example **Tower A**.
3. Click the **More actions** icon (the three dots), at the top right of the building, then click **Edit building**.
   *The Edit Building dialog opens, filled in with the building's details.*

   ![The Edit Building dialog for Tower A, with its address, geofence radius and Wi-Fi restriction](ui/manage-sites-buildings-and-floors/edit-a-building/03-edit-building-dialog.webp)

4. Change the fields you need. They are the same as in [Add a building](#add-a-building), without **Number of floors**.
5. Click **Save**.
   *The dialog closes and the message **Building "Tower A" updated** appears.*

> **Important:** A smaller **Geofence radius**, or a network you remove from the Wi-Fi allow-list, can stop people unlocking the building's doors from the Sentritec Pass app.

### Add a Wi-Fi network to a building

The Wi-Fi allow-list names the networks a phone must be on to unlock the building's doors from the Sentritec Pass app.

> **Important:** Before you begin:
> - The network must be registered in **Settings › Mobile Restriction › WiFi Networks**, and **WiFi Networks** must be turned on there. Otherwise the Wi-Fi allow-list does not appear.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, for example **Tower A**.
   *The building's **Details** panel appears on the right.*
3. Beside **Wi-Fi allow-list**, click **Add**.
   *The Add Wi-Fi dialog opens. It lists the registered networks the building does not allow yet.*

   ![Tower A's Details panel, with Add beside the Wi-Fi allow-list marked](ui/manage-sites-buildings-and-floors/add-a-wi-fi-network-to-a-building/03-wi-fi-allow-list.webp)

4. Check each network to add. To find one, enter its name in **Search SSID or BSSID**. To check every network in the list, check the box above it.
5. Click **Create**. **Create** is greyed out until you check a network.
   *The dialog closes and the message **1 network added to Tower A** appears. The network appears under **Wi-Fi allow-list**.*

To remove a network, click the **x** on its name under **Wi-Fi allow-list**. The network is removed at once, without a dialog, and the message **Wi-Fi network removed** appears.

> **Important:** Removing a network stops people on that network unlocking the building's doors from the Sentritec Pass app.

#### Good to know

- With no network in the list, the section reads **No networks assigned. Mobile unlocks will rely on the geofence alone.**
- When every registered network is already allowed, the dialog reads **No networks to add**. To add a new network, register it in **Settings › Mobile Restriction › WiFi Networks**.
- You can also change the Wi-Fi allow-list when you edit the building. In the Edit Building dialog, the field is named **Wi-Fi restriction**. See [Edit a building](#edit-a-building).

## Set up floors and floor plans

### Manage the floors of a building

Manage a building's floors to rename them, add or delete a floor, put them in order, or upload many floor plans at once. Nothing is saved until you click **Save**.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, for example **Tower A**.
3. Click the **More actions** icon (the three dots), at the top right of the building, then click **Manage floors**.
   *The Manage floors dialog opens. Each floor is a card with its tag, its name and its floor plan, from the top floor down.*
4. Make the changes you need:

   | To | Do this |
   | --- | --- |
   | Rename a floor | Click its name and enter the new one, for example `Level 8 — HR`. |
   | Change a floor's tag | Click the box before the name and enter up to 4 characters, for example `L8`. The tag appears on the floor's slab. |
   | Add a floor | Click the **Add floor** icon (+), at the top right of **Floors**. A blank card appears at the top. Enter its tag and name. |
   | Put the floors in order | Drag a card by its **Drag to reorder** handle (the three lines, top left of the card) to its place. |
   | Upload one floor plan | Click the card's plan area (**Drop or click**) and select an image, or drop the image on it. |
   | Upload many floor plans | Under **Uploads**, drop the images on **Drop images or click to upload**, or click it and select them. Then drag each image onto its floor's card. |
   | Remove a floor plan | Point at the plan, then click the **Remove plan** icon (x) in its middle. |
   | Delete a floor | Click the **Delete floor** icon (the bin), top right of the card. |

   ![The Manage floors dialog for Tower A: the Uploads area on the left and a card for each floor](ui/manage-sites-buildings-and-floors/manage-the-floors-of-a-building/04-manage-floors-dialog.webp)

5. Click **Save**.
   *The dialog closes. The site list and the building drawing show the floors in their new order and with their new names.*

> **Warning:** A floor you delete here is deleted when you click **Save**, together with its floor plan. No dialog asks you to confirm and you cannot undo it. A floor that has doors, AUX entities or controllers on it cannot be deleted: see [Delete a site, building or floor](#delete-a-site-building-or-floor).

#### Good to know

- A floor plan must be a PNG, JPG or WEBP image. Any other file is not uploaded.
- Fill in every tag and name before you click **Save**. An empty one is outlined in red, but **Save** does not stop it.
- Click the **Showing top → bottom** icon, beside **Add floor**, to list the floors from bottom to top. It changes only the view, not the order.
- To leave without saving, click **Cancel**.

### Edit a floor

Edit one floor to rename it, change its tag, or upload, replace or remove its floor plan.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, then the floor, for example **Tower A** then **Level 8 — HR & People Ops**.
   *The floor plan appears on the right.*
3. Click the **More actions** icon (the three dots), at the top right of the floor, then click **Edit floor**.
   *The Edit floor dialog opens.*

   ![The Edit floor dialog for Level 8 — HR & People Ops, with its tag and floor plan](ui/manage-sites-buildings-and-floors/edit-a-floor/03-edit-floor-dialog.webp)

4. Change the fields you need:
   - **Floor name**: required.
   - **Tag**: up to 4 characters, for example `L8`.
   - **Floor plan**: with no plan, click the area and select a PNG, JPG or WEBP image. With a plan, point at it, then click **Replace** or **Remove**.
5. Click **Save**. **Save** is greyed out until you change something, and while **Floor name** is empty.
   *The dialog closes and the message **Floor updated** appears.*

### Place doors on a floor plan

Pin each door where it is on the floor plan, so anyone looking at the plan can find it. A pin keeps its place if you replace the plan.

> **Important:** Before you begin:
> - The doors must already be on this floor. A door is added, and marked as an emergency exit, on the **Doors / Access Levels** page. See [Manage doors and access levels](manage-doors-and-access-levels.html).

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the building, then the floor, for example **Tower A** then **Level 8 — HR & People Ops**.
   *The floor plan appears, with **Manage doors** at its top left.*
3. Click **Manage doors**.
   *The Manage doors dialog opens. The floor's doors are listed on the right, each **Placed** or **Not placed**, and the first door not placed is highlighted.*
4. If the floor has no plan, click **Upload a floor plan** and select a PNG, JPG or WEBP image.
   *The plan appears. The box under the list reads, for example, **Click the plan to place HR Office Door.***
5. Click the plan where the highlighted door is.
   *A pin with the door's number appears there, the door changes to **Placed**, and the next door not placed is highlighted.*
6. Repeat step 5 for each door.
   *The box under the list reads **All doors placed.***

   ![The Manage doors dialog for Level 8, with two doors placed on the plan](ui/manage-sites-buildings-and-floors/place-doors-on-a-floor-plan/04-manage-doors-dialog.webp)

7. Click **Save**.
   *The dialog closes and the message **Door placements saved** appears. The pins appear on the floor plan.*

To change a placement before you click **Save**:

| To | Do this |
| --- | --- |
| Place a door out of turn | Select the door in the list, then click the plan. |
| Move a pin | Drag it. |
| Take a pin off the plan | Click the **Remove pin** icon (x) on the door's row. |
| Show a label on the pin instead of its number | Click the circle at the start of the door's row (**Edit marker**) and enter up to 4 characters, for example `HR1`. |
| Put every label back to its number | Click **Reset**, above the list. |
| Change or remove the plan | Point at the plan, then click **Replace plan** or **Remove plan**. |

#### Good to know

- A purple pin is a door. A green pin is an emergency exit. The legend at the corner of the plan says the same.
- On the floor plan, click a pin to see the door's device, **Auto lock delay**, schedules and access levels. Click the pin again, or the close icon, to hide them.
- Beside **Manage doors**, the floor plan counts the doors placed, for example **1 of 2 doors placed**, in amber while some are not placed.
- **Manage doors** is also in the floor's **More actions** menu.
- To leave without saving, click **Cancel**.

## Track who is inside an area

An area is a space people enter and leave through set doors, such as a server room. Sentritec One counts who is inside from their badges at those doors. Anti-passback can also stop a person who badges in twice without badging out.

### Add an area

Add an area when you need to know who is inside a space, or to stop people passing their badge back to someone else.

> **Important:** Before you begin:
> - The area's doors must already be on a floor of the site. See [Place doors on a floor plan](#place-doors-on-a-floor-plan).

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, for example **KL HQ — Menara TechHub**.
3. In the **Areas** list, below the map, click **Add area**.
   *The Configure Area panel opens on the right. **Site** shows the selected site.*

   ![The Configure Area panel for KL HQ — Menara TechHub](ui/manage-sites-buildings-and-floors/add-an-area/03-configure-area-panel.webp)

4. In **Name**, enter the area's name, for example `Server Room`. **Name** is required and must not be used by another area of the site.
5. Click **Entrance Doors**, then check each door or reader people enter through. **Entrance Doors** is required.
   *Each door appears in the field.* For a door with an entry and an exit reader, checking **Entry reader (IN)** also adds **Exit reader (OUT)** to **Exit Doors**.
6. (Optional) Click **Exit Doors**, then check each door or reader people leave through.
7. Under **Mode**, click how anti-passback works. **Off** is selected by default.

   | Mode | What happens when a person badges in twice without badging out |
   | --- | --- |
   | **Off** | Nothing. The area still counts who is inside. |
   | **Soft** | The door opens and the violation is logged. |
   | **Hard** | The door stays locked until the violation is cleared. |

8. (Optional, **Soft** or **Hard** only) Set the exceptions:
   - In **Exempt Groups**, select each user group anti-passback does not apply to.
   - To clear each violation automatically after a set time, check **Violation Expiration**, then set **Clear after**, for example `60` **minutes**.
9. (Optional) To count a person as outside when they do not badge out, check **Force Outside**, then set **After**, for example `12` **hours**. With **Soft** or **Hard**, check **Mark as Violation** to log it as a violation too.
10. Click **Save**.
    *The panel closes and the message **Server Room added** appears. The area appears in the **Areas** list, with its doors, its mode and the counts **People Inside** and **In Violation**.*

#### Troubleshooting

**Hard is greyed out**
- **Cause:** A door you selected is an emergency exit, or has one reader. Point at **Hard** to see which door. A door you add after selecting **Hard** changes the mode to **Soft** and says why.
- **Solution:** Use **Soft**, or select only doors with an entry and an exit reader that are not emergency exits.

**A door in the list is greyed out**
- **Cause:** The reader is already used by another area, or is selected in the other field of this area.
- **Solution:** Each reader belongs to one area. Remove it from the other area first. See [Edit an area](#edit-an-area).

**I click Save and the panel stays open**
- **Cause:** A field outlined in red is empty or not valid: **Name** is empty or already used at the site, **Entrance Doors** is empty, or a time is less than 1.
- **Solution:** Correct each field outlined in red, then click **Save** again.

#### Good to know

- Bluetooth Unlock is turned off on every door you select for an area. The warning at the bottom of the Configure Area panel says so.
- With no **Exit Doors**, turn on **Force Outside**. Otherwise people are never counted as outside.
- **Add area** is also in the site's **More actions** menu.

### See who is inside an area

Open an area to see who is inside it and who is in violation, and to correct the count when someone left without badging out.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, for example **KL HQ — Menara TechHub**.
3. In the **Areas** list, select the area, for example **Lobby Area**.
   *The area's page opens on the **People Inside** tab. It lists each person inside, with their user groups, the time they entered and the door.*

   ![The Lobby Area page on the People Inside tab, with Mark as Outside on each row](ui/manage-sites-buildings-and-floors/see-who-is-inside-an-area/03-area-page.webp)

4. To see who is in violation, click the **People in Violation** tab.
   *Each row gives the person, the violation (**Double entrance**, **Double exit** or **Forced outside**), the time and the door. Select a row to see the person's badges at the area.*
5. Do one of the following:

   #### Option A: Mark a person as outside
   1. On the **People Inside** tab, on the person's row, click **Mark as Outside**.
      *The Mark Ali Rahman as outside Lobby Area? dialog opens.*
   2. Click **Mark as Outside**.
      *The message **Ali Rahman marked as outside** appears, and Ali leaves the list. He can badge in again at an entrance.*

   #### Option B: Clear a violation
   1. On the **People in Violation** tab, on the person's row, click **Clear Violation**.
      *The Clear Ali Rahman's violation? dialog opens.*
   2. Click **Clear Violation**.
      *The message **Violation cleared for Ali Rahman** appears. Ali can use the area's doors again.*

> **Important:** **Mark as Outside** and **Clear Violation** appear only when your role includes **Clear Violation / Mark as Outside** under **Organization**. Clearing a violation lets the person back through a **Hard** area.

#### Good to know

- The **Settings** tab lists what the area is set to. To return to the Sites page, click the site's name above the area's name.
- With anti-passback **Off**, the **People in Violation** tab reads **Anti-passback is off for this area, so nobody can be in violation.**

### Edit an area

Edit an area when its doors change, or to change how anti-passback works.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, then in the **Areas** list select the area, for example **Lobby Area**.
   *The area's page opens.*
3. Click **Edit**, at the top right.
   *The Configure Area panel opens, filled in with the area's settings.*

   ![The Configure Area panel filled in with the Lobby Area's doors and Soft anti-passback](ui/manage-sites-buildings-and-floors/edit-an-area/03-configure-area-panel.webp)

4. Change the fields you need. They are the same as in [Add an area](#add-an-area).
5. Click **Save**.
   *The panel closes and the message **Lobby Area saved** appears.*
   If people are inside and you changed the doors or the mode, the Save changes to Lobby Area? dialog opens first. The people inside stay inside, and the change applies from their next badge. Click **Save**.

### Delete an area

Delete an area when you no longer need to track the space. Its doors are not deleted.

> **Warning:** Deleting an area cannot be undone. Its count of who is inside and its violations are deleted with it.

1. Click **Sites**.
   *The Sites page opens.*
2. In the site list, select the site, then in the **Areas** list select the area, for example **Lobby Area**.
   *The area's page opens.*
3. Click **Delete**, at the top right.
   *The Delete Lobby Area? dialog opens.*

   ![The top of the Lobby Area page, with Delete marked at the top right](ui/manage-sites-buildings-and-floors/delete-an-area/03-delete-button.webp)

4. Enter the area's name, letter for letter, for example `Lobby Area`.
   ***Delete** becomes available.*
5. Click **Delete**.
   *The Sites page opens, and the area is no longer in the **Areas** list.*

## Delete sites, buildings and floors

### Delete a site, building or floor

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

#### Troubleshooting

**The dialog says the location cannot be deleted while these are on it**
- **Cause:** Something still points at the location. The dialog lists each item, by building and floor, and has no delete button:

  | Listed under | Blocks deleting | Move or remove it in |
  | --- | --- | --- |
  | **Doors**, **AUX entities** | A site, building or floor they are on | [Manage doors and access levels](manage-doors-and-access-levels.html) |
  | **Controllers** | A site, building or floor they are on | [Manage devices](manage-devices.html) |
  | **Areas** | Their site | [Delete an area](#delete-an-area) |
  | **Lockdown scenarios** | A site they cover | [Manage doors and access levels](manage-doors-and-access-levels.html) |
  | **Allowed Wi-Fi networks** | A building, or its site, that a registered network is limited to in Settings. This is set in Settings, not in the building's Wi-Fi allow-list. | **Settings › Mobile Restriction › WiFi Networks** |

- **Solution:**
  1. Click **Close**.
  2. Move or remove each listed item.
  3. Delete the location again.

#### Good to know

- The **Delete floor** icon in [Manage the floors of a building](#manage-the-floors-of-a-building) also deletes a floor, without the typed name.
