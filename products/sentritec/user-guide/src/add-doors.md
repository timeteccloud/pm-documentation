---
title: Add Doors
portal: User Admin Portal
section: Configuration
parent: manage-doors-and-access-levels
order: 1
summary: Add a door on the reader it uses.
permission: Doors / Access Levels
checked: live
---

## Add a door

Add a door when a new door gets a reader. The door opens for nobody until it is in an access level that a user group is assigned to.

> **Important:** Prerequisites:
> - Your sites, buildings and floors must exist. Every door goes on a floor. See [Sites, Buildings and Floors](manage-sites-buildings-and-floors.html).
> - The reader must be added to Sentritec One, and no other door may use it. See [Add a device](add-devices.html#add-a-device).

1. Go to **Doors / Access Levels › Doors**, then click **New Door**.
2. In the **New Door** dialog:
   1. Click the door type. **Standard Door** has a single reader and is selected at first. **In / Out Door** has an entry reader and an exit reader, so people badge in on one side and out on the other.
   2. In **Name**, enter the door's name, for example `Finance & Legal Entrance`.
   3. (Optional) To show a photo of the door, click the door thumbnail and select an image.
   4. Select the reader the door uses:
      - For a **Standard Door**: in **Device/Reader**, select the reader.
      - For an **In / Out Door**: in **Entry Reader (In)** and **Exit Reader (Out)**, select each reader.

      The lists show only readers that no other door uses.
   5. (Optional) To show the door in green on the floor plan, select **Emergency exit**.
   6. (Optional) In **Auto-lock delay**, enter how many seconds the door stays unlocked after someone opens it, from 1 to 60. It starts at 5.
   7. In **Building / Floor**, select the floor the door is on. With more than one site, select the **Site** first. The first site, building and floor are already selected.
   8. (Optional) Under **Assign Access Level**, select the checkbox beside each access level that includes the door, for example **Finance & Legal Floor**. To find a level, enter its name in **Search by name…**.

   ![The New Door dialog filled in for Finance & Legal Entrance, a Standard Door using the L12 Finance Entrance reader on Level 12](ui/manage-doors-and-access-levels/add-a-door/03-new-door-dialog.webp)
3. Click **Create**.

**Next:** if the door is in no access level yet, add it to one. See [Create an access level and its schedule](manage-access-levels.html#create-an-access-level-and-its-schedule).

### Troubleshooting

**The reader list shows No unassigned readers. Claim one in the Device module first.**
- **Cause:** Every reader in your organisation is already used by a door, or no reader is added yet.
- **Solution:** Add the reader on the Devices page. See [Add a device](add-devices.html#add-a-device). To move a reader from another door, edit that door first. See [Edit a door](look-after-doors.html#edit-a-door).

**I click Create and a red message appears under Name**
- **Cause:** **Name** is empty, or another door on the same floor has the same name: **A door with this name already exists on this floor.**
- **Solution:** Enter a name that no other door on the floor uses, then click **Create** again.

**Building / Floor shows No floors in this building**
- **Cause:** The building has no floor yet.
- **Solution:** Add a floor first. See [Sites, Buildings and Floors](manage-sites-buildings-and-floors.html).
