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

Add a door when a new door is wired to a controller. The door opens for nobody until it is in an access level that a user group is assigned to.

> **Important:** Prerequisites:
> - Your sites, buildings and floors must exist. Every door goes on a floor. See [Manage sites, buildings and floors](manage-sites-buildings-and-floors.html).
> - The controller must be added to Sentritec One. A controller appears on the **Controllers** tab once it is added on the Devices page. See [Manage devices](manage-devices.html).
> - The controller must have a free relay and a free port. A controller with no room has its **Add Entity** icon greyed out. Point at the icon to see the reason, for example **No available relay or input**.

1. Go to **Doors / Access Levels › Controllers**, then click the **Add Entity** icon (+) at the right end of the controller's row.

   ![The Controllers tab, with the Add Entity icon on the first controller marked](ui/manage-doors-and-access-levels/add-a-door/02-add-entity-icon.webp)

2. Click **Door** or **In/Out door**. A door uses the controller's built-in reader. An In/Out door also uses an exit reader, so people badge in on one side and out on the other.
   *The Add Door dialog opens at **Settings**, the first of three steps.*
3. On the **Settings** step:
   1. In **Door name**, enter the door's name, for example `Finance Office`.
   2. For an In/Out door only: under **Controller ports**, in **Exit reader**, select the port the exit reader is wired to.
   3. In **Site**, select the site, then in **Building / floor**, select the floor the door is on. If the controller already has a door or AUX input, **Site** is filled in and cannot be changed.
   4. (Optional) To show a photo of the door, click the door thumbnail and select an image.
4. Click **Next**.
   *The **Installer setup** step appears.*
5. Check each setting against the hardware at the door. The defaults suit most doors.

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

6. Click **Next**.
   *The **Access** step lists the access levels that already cover a door in the same site.*
7. (Optional) Check each access level that includes the door, for example **Finance & Legal Floor**.
8. Click **Done**.
   *The door appears on the **Doors** tab.*

**Next:** if the door is in no access level yet, add it to one. See [Create an access level](manage-access-levels.html#create-an-access-level).

### Troubleshooting

**Door or In/Out door is greyed out in the Add Entity dialog**
- **Cause:** The type cannot be added on this controller. The reason appears in place of its description:
  - **No free relay.**
  - **No free port.**
  - **No free reader port.** (In/Out door only)
  - **Add a floor in Sites first**
- **Solution:** Add the door on a controller with room for it. If the reason is **Add a floor in Sites first**, add a floor first. See [Manage sites, buildings and floors](manage-sites-buildings-and-floors.html).

**I click Done and a red message appears at the top of the dialog**
- **Cause:** Sentritec One cannot add the door to the controller. For example, the floor is in another site from the controller's other entities. The message gives the reason.
- **Solution:**
  1. Click **Back** to the step the message names, and correct it.
  2. Click **Done** again.

**Building / floor is greyed out**
- **Cause:** No site is selected yet.
- **Solution:** Select the **Site** first.
