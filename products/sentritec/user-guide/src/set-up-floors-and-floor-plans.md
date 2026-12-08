---
title: Set up floors and floor plans
portal: User Admin Portal
section: Sites and devices
parent: manage-sites-buildings-and-floors
order: 2
summary: Add the floors of a building and pin each door on its floor plan.
permission: Organization
---

## Manage the floors of a building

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

> **Warning:** A floor you delete here is deleted when you click **Save**, together with its floor plan. No dialog asks you to confirm and you cannot undo it. A floor that has doors, AUX entities or controllers on it cannot be deleted: see [Delete a site, building or floor](delete-sites-buildings-and-floors.html#delete-a-site-building-or-floor).

### Good to know

- A floor plan must be a PNG, JPG or WEBP image. Any other file is not uploaded.
- Fill in every tag and name before you click **Save**. An empty one is outlined in red, but **Save** does not stop it.
- Click the **Showing top → bottom** icon, beside **Add floor**, to list the floors from bottom to top. It changes only the view, not the order.
- To leave without saving, click **Cancel**.

## Edit a floor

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

## Place doors on a floor plan

Pin each door where it is on the floor plan, so anyone looking at the plan can find it. A pin keeps its place if you replace the plan.

> **Important:** Prerequisites:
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

### Good to know

- A purple pin is a door. A green pin is an emergency exit. The legend at the corner of the plan says the same.
- On the floor plan, click a pin to see the door's device, **Auto lock delay**, schedules and access levels. Click the pin again, or the close icon, to hide them.
- Beside **Manage doors**, the floor plan counts the doors placed, for example **1 of 2 doors placed**, in amber while some are not placed.
- **Manage doors** is also in the floor's **More actions** menu.
- To leave without saving, click **Cancel**.
