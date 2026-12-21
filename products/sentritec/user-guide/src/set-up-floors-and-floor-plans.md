---
title: Set Up Floors and Floor Plans
portal: User Admin Portal
section: Configuration
parent: manage-sites-buildings-and-floors
order: 3
summary: Add, edit and delete the floors of a building, and pin each door on its floor plan.
permission: Organization
checked: live
---

## Manage the floors of a building

Manage a building's floors when you rename them, add or delete a floor, put them in order, or upload many floor plans at once. Nothing is saved until you click **Save**.

1. Go to **Sites**, then select the building in the site list, for example **Tower A**.
2. Click the **More actions** icon (the three dots), at the top right of the building, then click **Manage floors**.
3. In the **Manage floors** dialog, make the changes you need. Each floor is a card, from the top floor down.

   | To | Do this |
   | --- | --- |
   | Rename a floor | Click its name and enter the new one, for example `Level 12 — Finance & Legal`. |
   | Change a floor's tag | Click the box before the name and enter up to 4 characters, for example `L8`. The tag appears on the floor's slab. |
   | Add a floor | Click the **Add floor** icon (+), at the top right of **Floors**. A blank card appears at the top. Enter its tag and name. |
   | Put the floors in order | Drag a card by its **Drag to reorder** handle (the three lines, top left of the card) to its place. |
   | List the floors from the bottom up | Click the **Showing top → bottom** icon, beside **Add floor**. It changes only the view, not the order. |
   | Upload one floor plan | Click the card's plan area (**Drop or click**) and select a PNG, JPG or WEBP image of up to 10 MB, or drop the image on it. |
   | Upload many floor plans | Under **Uploads**, drop the PNG, JPG or WEBP images on **Drop images or click to upload**, or click it and select them. Then drag each image onto its floor's card. |
   | Remove a floor plan | Point at the plan, then click the **Remove plan** icon (x) in its middle. |
   | Delete a floor | Click the **Delete floor** icon (the bin), top right of the card. |

   ![The Manage floors dialog for Tower A, with Level 12 renamed Level 12 — Finance & Legal](ui/manage-sites-buildings-and-floors/manage-the-floors-of-a-building/04-manage-floors-dialog.webp)

> **Warning:** A floor you delete here is deleted when you click **Save**, together with its floor plan. No dialog asks for confirmation, and it cannot be undone. The floor's doors are not deleted: they become unassigned.

4. Click **Save**.

### Troubleshooting

**Save is greyed out**
- **Cause:** A card is outlined in red, or the bottom of the dialog gives the reason:
  - **Enter a name for every floor.** A card has no name.
  - Two cards have the same name. Point at the name to read **Another floor has this name.**
  - A tag is longer than 4 characters.
  - **Save fewer floor plans at a time, then add the rest.** One save takes up to 20 plans.
- **Solution:** Correct each card outlined in red, or save some plans, then open **Manage floors** again for the rest.

## Edit a floor

Edit one floor when you need to rename it, change its tag, or upload, replace or remove its floor plan.

1. Go to **Sites**, then select the building and its floor, for example **Tower A** and **Level 8 — HR & People Ops**.
2. Click the **More actions** icon (the three dots), at the top right of the floor, then click **Edit floor**.

   ![The Edit floor dialog for Level 8 — HR & People Ops, with its tag and floor plan](ui/manage-sites-buildings-and-floors/edit-a-floor/03-edit-floor-dialog.webp)

3. In the **Edit floor** dialog, change the fields you need:
   - **Floor name**
   - **Tag**: up to 4 characters, for example `L8`.
   - **Floor plan**: with no plan, click the area and select a PNG, JPG or WEBP image. With a plan, point at it, then click **Replace** or **Remove**.
4. Click **Save**.

### Troubleshooting

**Save is greyed out**
- **Cause:** Nothing has changed yet, or a field is outlined in red. For example, the message under **Floor name** reads **Enter a floor name.** or **A floor with this name already exists in this building.**
- **Solution:** Correct the field outlined in red, and change at least one field.

## Place doors on a floor plan

Place doors on a floor plan once the floor's doors are added, so anyone looking at the plan can find each one. A pin keeps its place if you replace the plan.

> **Important:** Prerequisites:
> - The doors must already be on this floor. A door is added, and marked as an emergency exit, on the **Doors / Access Levels** page. See [Doors](manage-doors-and-access-levels.html).

1. Go to **Sites**, then select the building and its floor, for example **Tower A** and **Level 8 — HR & People Ops**.
2. Click **Manage doors**, at the top left of the floor plan. It is also in the floor's **More actions** menu.
   *The floor's doors are listed on the right, each **Placed** or **Not placed**, and the first door not placed is highlighted.*
3. If the floor has no plan, click **Upload a floor plan** and select a PNG, JPG or WEBP image.
4. Click the plan where the highlighted door is.
   *A pin with the door's number appears there, the door changes to **Placed**, and the next door not placed is highlighted.*
5. Repeat step 4 for each door.

   ![The Manage doors dialog for Level 8 — HR & People Ops, with HR & People Ops Entrance placed on the plan](ui/manage-sites-buildings-and-floors/place-doors-on-a-floor-plan/04-manage-doors-dialog.webp)

6. Click **Save**.

To change a placement before you click **Save**:

| To | Do this |
| --- | --- |
| Place a door out of turn | Select the door in the list, then click the plan. |
| Move a pin | Drag it. |
| Take a pin off the plan | Click the **Remove pin** icon (x) on the door's row. |
| Show a label on the pin instead of its number | Click the circle at the start of the door's row (**Edit marker**) and enter up to 4 characters, for example `HR1`. |
| Put every label back to its number | Click **Reset**, above the list. |
| Change or remove the plan | Point at the plan, then click **Replace plan** or **Remove plan**. |

## Delete a floor

Delete a floor when the building no longer has it. Its doors are not deleted: they become unassigned, and each one can be moved to another floor in [Doors](manage-doors-and-access-levels.html). To delete several floors at once, without typing their names, see [Manage the floors of a building](#manage-the-floors-of-a-building).

1. Go to **Sites**, then select the building and its floor, for example **Tower A** and **Level 8 — HR & People Ops**.
2. Click the **More actions** icon (the three dots), at the top right of the floor, then click **Delete floor**.
   *The **Delete floor?** dialog opens. It names how many doors become unassigned.*
3. In **Type Level 8 — HR & People Ops to confirm**, enter the floor's name, letter for letter.

> **Warning:** Deleting a floor cannot be undone. Its floor plan is deleted with it.

4. Click **Delete floor**.

### Troubleshooting

**Delete floor is greyed out**
- **Cause:** The name in the box does not match the floor's name, letter for letter, capitals included.
- **Solution:** Enter the name exactly as the dialog shows it.
