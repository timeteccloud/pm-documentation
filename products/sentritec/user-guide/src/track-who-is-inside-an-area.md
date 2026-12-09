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

Add an area when you need to know who is inside a space, or to stop people passing their badge back to someone else. Bluetooth Unlock is turned off on every door of the area.

> **Important:** Prerequisites:
> - The area's doors must already be on a floor of the site. See [Place doors on a floor plan](set-up-floors-and-floor-plans.html#place-doors-on-a-floor-plan).

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, below the map, click **Add area**. It is also in the site's **More actions** menu.
3. In the **Configure Area** panel:
   1. In **Name**, enter the area's name, for example `Server Room`.
   2. Click **Entrance Doors**, then check each door or reader people enter through. For a door with an entry and an exit reader, checking **Entry reader (IN)** also adds **Exit reader (OUT)** to **Exit Doors**.
   3. (Optional) Click **Exit Doors**, then check each door or reader people leave through. Without exit doors, check **Force Outside** below, or people are never counted as outside.
   4. Under **Mode**, click how anti-passback works:
      - **Off**: nothing happens when a person badges in twice without badging out. The area still counts who is inside.
      - **Soft**: the door opens and the violation is logged.
      - **Hard**: the door stays locked until the violation is cleared.
   5. (Optional, **Soft** or **Hard** only) In **Exempt Groups**, select each user group anti-passback does not apply to. To clear each violation automatically after a set time, check **Violation Expiration**, then set **Clear after**, for example `60` **minutes**.
   6. (Optional) To count a person as outside when they do not badge out, check **Force Outside**, then set **After**, for example `12` **hours**. With **Soft** or **Hard**, check **Mark as Violation** to log it as a violation too.

   ![The Configure Area panel for KL HQ — Menara TechHub](ui/manage-sites-buildings-and-floors/add-an-area/03-configure-area-panel.webp)

4. Click **Save**.
   *The area appears in the **Areas** list, with its counts **People Inside** and **In Violation**.*

### Troubleshooting

**Hard is greyed out**
- **Cause:** A door you selected is an emergency exit, or has one reader. Point at **Hard** to see which door. A door you add after selecting **Hard** changes the mode to **Soft** and says why.
- **Solution:** Use **Soft**, or select only doors with an entry and an exit reader that are not emergency exits.

**A door in the list is greyed out**
- **Cause:** The reader is already used by another area, or is selected in the other field of this area.
- **Solution:** Each reader belongs to one area. Remove it from the other area first. See [Edit an area](#edit-an-area).

**I click Save and the panel stays open**
- **Cause:** A field outlined in red is empty or not valid. For example:
  - **Name** is empty, or already used by another area of the site.
  - **Entrance Doors** is empty.
  - A time is less than 1.
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Save** again.

## See who is inside an area

Open an area when you need to know who is inside it, or who is in violation. You can also correct the count when someone left without badging out.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, select the area, for example **Lobby Area**.
   *The area's page opens on the **People Inside** tab. It lists each person inside, with their user groups, the time they entered and the door.*

   ![The Lobby Area page on the People Inside tab, with Mark as Outside on each row](ui/manage-sites-buildings-and-floors/see-who-is-inside-an-area/03-area-page.webp)

3. To see who is in violation, click the **People in Violation** tab. Select a row to see the person's badges at the area.
   *Each row gives the person, the violation (**Double entrance**, **Double exit** or **Forced outside**), the time and the door.*
4. Do one of the following:

   ### Option A: Mark a person as outside
   1. On the **People Inside** tab, on the person's row, click **Mark as Outside**.
   2. In the **Mark Ali Rahman as outside Lobby Area?** dialog, click **Mark as Outside**.
      *Ali leaves the list. He can badge in again at an entrance.*

   ### Option B: Clear a violation
   1. On the **People in Violation** tab, on the person's row, click **Clear Violation**.
   2. In the **Clear Ali Rahman's violation?** dialog, click **Clear Violation**.
      *Ali can use the area's doors again.*

### Troubleshooting

**I can't see Mark as Outside or Clear Violation**
- **Cause:** Your role does not include **Clear Violation / Mark as Outside** under **Organization**.
- **Solution:** Ask your Full Access Admin to add it to your role.

## Edit an area

Edit an area when its doors change, or to change how anti-passback works. People already inside stay inside, and a change to the doors or the mode applies from their next badge.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, select the area, for example **Lobby Area**.
3. Click **Edit**, at the top right.
4. In the **Configure Area** panel, change the fields you need. They are the same as in [Add an area](#add-an-area).
5. Click **Save**.
6. If people are inside and you changed the doors or the mode, click **Save** in the **Save changes to Lobby Area?** dialog.

## Delete an area

Delete an area when you no longer need to track the space. Its doors are not deleted.

1. Go to **Sites**, then select the site in the site list, for example **KL HQ — Menara TechHub**.
2. In the **Areas** list, select the area, for example **Lobby Area**.
3. Click **Delete**, at the top right.
4. In the **Delete Lobby Area?** dialog, enter the area's name, letter for letter, for example `Lobby Area`.

> **Warning:** Deleting an area cannot be undone. Its count of who is inside and its violations are deleted with it.

5. Click **Delete**.
   *The Sites page opens, and the area is no longer in the **Areas** list.*
