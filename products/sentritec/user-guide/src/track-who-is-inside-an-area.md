---
title: Track who is inside an area
portal: User Admin Portal
section: Sites and devices
parent: manage-sites-buildings-and-floors
order: 3
summary: Group doors into an area to see who is inside it.
permission: Organization
---

An area is a space people enter and leave through set doors, such as a server room. Sentritec One counts who is inside from their badges at those doors. Anti-passback can also stop a person who badges in twice without badging out.

## Add an area

Add an area when you need to know who is inside a space, or to stop people passing their badge back to someone else.

> **Important:** Prerequisites:
> - The area's doors must already be on a floor of the site. See [Place doors on a floor plan](set-up-floors-and-floor-plans.html#place-doors-on-a-floor-plan).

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

### Troubleshooting

**Hard is greyed out**
- **Cause:** A door you selected is an emergency exit, or has one reader. Point at **Hard** to see which door. A door you add after selecting **Hard** changes the mode to **Soft** and says why.
- **Solution:** Use **Soft**, or select only doors with an entry and an exit reader that are not emergency exits.

**A door in the list is greyed out**
- **Cause:** The reader is already used by another area, or is selected in the other field of this area.
- **Solution:** Each reader belongs to one area. Remove it from the other area first. See [Edit an area](#edit-an-area).

**I click Save and the panel stays open**
- **Cause:** A field outlined in red is empty or not valid: **Name** is empty or already used at the site, **Entrance Doors** is empty, or a time is less than 1.
- **Solution:** Correct each field outlined in red, then click **Save** again.

### Good to know

- Bluetooth Unlock is turned off on every door you select for an area. The warning at the bottom of the Configure Area panel says so.
- With no **Exit Doors**, turn on **Force Outside**. Otherwise people are never counted as outside.
- **Add area** is also in the site's **More actions** menu.

## See who is inside an area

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

   ### Option A: Mark a person as outside
   1. On the **People Inside** tab, on the person's row, click **Mark as Outside**.
      *The Mark Ali Rahman as outside Lobby Area? dialog opens.*
   2. Click **Mark as Outside**.
      *The message **Ali Rahman marked as outside** appears, and Ali leaves the list. He can badge in again at an entrance.*

   ### Option B: Clear a violation
   1. On the **People in Violation** tab, on the person's row, click **Clear Violation**.
      *The Clear Ali Rahman's violation? dialog opens.*
   2. Click **Clear Violation**.
      *The message **Violation cleared for Ali Rahman** appears. Ali can use the area's doors again.*

> **Important:** **Mark as Outside** and **Clear Violation** appear only when your role includes **Clear Violation / Mark as Outside** under **Organization**. Clearing a violation lets the person back through a **Hard** area.

### Good to know

- The **Settings** tab lists what the area is set to. To return to the Sites page, click the site's name above the area's name.
- With anti-passback **Off**, the **People in Violation** tab reads **Anti-passback is off for this area, so nobody can be in violation.**

## Edit an area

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

## Delete an area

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
