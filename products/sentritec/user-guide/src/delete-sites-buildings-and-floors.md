---
title: Delete Sites, Buildings and Floors
portal: User Admin Portal
section: Configuration
parent: manage-sites-buildings-and-floors
order: 4
summary: Delete a site, building or floor you no longer need.
checked: live
permission: Organization
---

## Delete a site, building or floor

Delete a location when your organisation no longer uses it, for example a closed office. Its doors are not deleted: they become unassigned, and you can move each one to another floor in [Doors](manage-doors-and-access-levels.html). You can also delete a floor in [Manage the floors of a building](set-up-floors-and-floor-plans.html#manage-the-floors-of-a-building), without typing its name.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Sites**, **Buildings** or **Floors**, under **Organization**, for the kind of location you delete. Otherwise its delete item does not appear.

1. Go to **Sites**, then select the site, building or floor in the site list, for example **Tower A**.
2. Click the **More actions** icon (the three dots), at the top right, then click **Delete site**, **Delete building** or **Delete floor**.
   *The **Delete building?** dialog opens. It names what is deleted with the location, for example **12 floors**, and how many doors become unassigned.*

   ![The More actions menu of the Tower A building, with Delete building marked](ui/manage-sites-buildings-and-floors/delete-a-site-building-or-floor/03-delete-building-menu.webp)

3. In **Type Tower A to confirm**, enter the location's name, letter for letter.

> **Warning:** Deleting a location cannot be undone. Deleting a site also deletes its buildings and their floors, and ends any roll call running at the site. Deleting a building also deletes its floors. Floor plans are deleted with their floors. Until you move an unassigned door to a floor, nobody can unlock it from the Sentritec Pass app or Sentritec One.

4. Click **Delete site**, **Delete building** or **Delete floor**.

### Troubleshooting

**Delete building is greyed out**
- **Cause:** The name in the box does not match the location's name, letter for letter, capitals included.
- **Solution:** Enter the name exactly as the dialog shows it.
