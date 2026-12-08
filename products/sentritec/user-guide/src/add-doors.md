---
title: Add doors
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 1
summary: Add a door on the controller it is wired to.
permission: Doors / Access Levels
---

## Add a door

Add a door on the controller it is wired to. A **Door** uses the controller's built-in reader. An **In/Out door** also uses a second reader wired to the controller, so people badge in on one side and out on the other.

> **Important:** Prerequisites:
> - Your sites, buildings and floors must exist. Every door goes on a floor. See [Manage sites, buildings and floors](manage-sites-buildings-and-floors.html).
> - The controller must be added to Sentritec One. A controller appears on the **Controllers** tab once it is added on the Devices page. See [Manage devices](manage-devices.html).
> - The controller must have a free relay and a free port. A controller with no room has its **Add Entity** icon greyed out. Point at the icon to see the reason, for example **No available relay or input**.

1. Click **Doors / Access Levels › Controllers**.
   *The list of controllers appears. Each row shows the controller's status and the doors and AUX inputs on it.*
2. On the controller's row, click the **Add Entity** icon (+), at the right end of the row.
   *The Add Entity dialog opens with four types: **Door**, **In/Out door**, **AUX input** and **AUX output**. A type that cannot be added on this controller is greyed out and shows the reason, for example **No free relay.***

   ![The Controllers tab, with the Add Entity icon on the first controller marked](ui/manage-doors-and-access-levels/add-a-door/02-add-entity-icon.webp)

3. Click **Door** or **In/Out door**.
   *The Add Door dialog opens at **Settings**, the first of three steps: **Settings**, **Installer setup** and **Access**.*
4. In **Door name**, enter the door's name, for example `Finance Office`.
5. For an In/Out door only: under **Controller ports**, in **Exit reader**, select the port the exit reader is wired to. A port already in use is greyed out.
6. In **Site**, select the site, then in **Building / floor**, select the floor the door is on.
   **Door name**, **Site** and **Building / floor** are required. A required field left empty is outlined in red when you click **Next**.
   If the controller already has a door or AUX input, **Site** is filled in and cannot be changed: every entity on a controller is in the same site.
7. (Optional) To show a photo of the door, click the door thumbnail and select an image.
8. Click **Next**.
   *The **Installer setup** step appears.*
9. Check the settings below against the hardware at the door. Each has a default that suits most doors.

   | Setting | What it does | Default |
   | --- | --- | --- |
   | **Unlock Time** | How long the door stays unlocked before it locks again, 1 to 30 seconds | 5 sec |
   | **Lock Type** | **Fail-safe (NC)** opens when the power is cut, for a magnetic lock. **Fail-secure (NO)** stays locked, for an electric strike. | Fail-safe |
   | **DPI** | Turn on if a door position sensor is installed | On, if the controller has a free input |
   | **REX** | Turn on if a request-to-exit button is installed | Off |
   | **REX Unlocks Door** | Appears when **REX** is on. Pressing the exit button releases the lock. | On |
   | **Monitor DHO** | Records an event when the door is held open. Needs **DPI**. | Off |
   | **DHO Threshold** | Appears when **Monitor DHO** is on. How long the door can stay open before the event. | 60 sec |
   | **Monitor DFO** | Records an event when the door is forced open. Needs **DPI**. | On |
   | **Remote Unlock (Sentritec Pass)** | Lets users unlock the door from the Sentritec Pass app | On |

10. Click **Next**.
    *The **Access** step appears. It lists the access levels that already cover a door in the same site.*
11. (Optional) Check each access level that includes the door, for example **Finance & Legal Floor**.
    If the site has no access level yet, the step shows **No access level found in this site.** Add the door to an access level later. See [Create an access level](manage-access-levels.html#create-an-access-level).
12. Click **Done**.
    *The dialog closes and the message **Door "Finance Office" added** appears. For an In/Out door, the message reads **In/Out door "Finance Office" added**. The door appears on the **Doors** tab.*

### Troubleshooting

**I click Done and a red message appears at the top of the dialog**
- **Cause:** Sentritec One cannot add the door to the controller, for example because the floor is in another site from the controller's other entities. The message gives the reason.
- **Solution:** Click **Back** to the step the message names, correct it and click **Done** again.

**Building / floor is greyed out**
- **Cause:** No site is selected yet.
- **Solution:** Select the **Site** first.

### Good to know

- A new door opens for nobody until it is in an access level that a user group is assigned to. See [Create an access level](manage-access-levels.html#create-an-access-level).
- Every type in the Add Entity dialog is greyed out with **Add a floor in Sites first** while your organisation has no floor.
- In the panel beside the list, under **Entities**, each type the controller still has room for is listed with a + sign, for example **Door**. Clicking it opens the same dialog at **Settings**.
