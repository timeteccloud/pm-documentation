---
title: Prepare for an incident
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 6
summary: Create a lockdown scenario, activate and release a lockdown and edit, duplicate or delete a lockdown scenario.
permission: Doors / Access Levels
---

## Create a lockdown scenario

A lockdown scenario is decided in advance, so nobody has to decide in an incident. It names the doors and the user groups allowed to activate and release it.

> **Important:** Prerequisites:
> - The doors must already be on a floor, and the user groups must already exist.

1. Click **Doors / Access Levels › Lockdowns**.
   *The list of lockdown scenarios appears.*
2. Click **New Lockdown**.
   *The Create Lockdown Scenario dialog opens.*
3. In **Lockdown Name**, enter a name, for example `Finance Floor Lockdown`.
4. (Optional) In **Emergency Message**, enter the message for people at the site, up to 250 characters.

   ![The Create Lockdown Scenario dialog, with a name and an emergency message entered](ui/manage-doors-and-access-levels/create-a-lockdown-scenario/04-create-lockdown-scenario.webp)

5. Under **Assign Doors**, check each door to lock. To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**, or click the **Filter doors** icon.
6. Click **Permissions**, then select the user groups in each field:
   - **Can activate lockdown** (required)
   - **Can deactivate lockdown** (required)
   - **Can unlock doors** (optional)

   To give a field the same groups as **Can activate lockdown**, click the copy icon beside it.
7. Click **Create**.
   *The dialog closes and the message **Lockdown created.** appears. The scenario is selected in the list, and is not active.*

If **Lockdown Name** is empty, no door is checked, or **Can activate lockdown** or **Can deactivate lockdown** has no group, that field or card is outlined in red and the scenario is not created.

## Activate and release a lockdown

> **Warning:** Only one lockdown is active at a time. Activating a scenario while another is active releases the other, with no separate dialog.

1. Click **Doors / Access Levels › Lockdowns**, then click the scenario's row.
   *The scenario's doors appear in the panel on the right.*
2. In the panel, click **Activate**.
   *The Activate Lockdown dialog opens and lists each site with its number of doors.*

   ![The Lockdowns tab, with the Activate button in the panel marked](ui/manage-doors-and-access-levels/activate-and-release-a-lockdown/02-activate-button.webp)

3. Click **Activate**.
   *The message **Lockdown "Finance Floor Lockdown" activated.** appears. The header at the top of every page turns red and shows **LOCKDOWN**, the scenario's name, its sites and **Release**. The row and the panel show **Lockdown Active**, with who activated it and when.*

To end the lockdown, click **Release** in the panel or in the header, then click **Release** in the Release Lockdown dialog. The header returns to normal.

### Good to know

- In an emergency, start from any page: click the **Activate lockdown** icon in the header, click the scenario in **Select Lockdown to Activate**, then click **Activate**. The icon is hidden while a lockdown is active.

## Edit, duplicate or delete a lockdown scenario

1. Click **Doors / Access Levels › Lockdowns**, then click the scenario's row.
   *The scenario appears in the panel on the right.*
2. In the panel, click the **More actions** icon (the three dots), beside **Activate**.
   *A menu opens with **Edit**, **Duplicate** and **Delete**.*

   ![The Lockdowns tab, with the More actions icon in the panel marked](ui/manage-doors-and-access-levels/edit-duplicate-or-delete-a-lockdown-scenario/02-more-actions-icon.webp)

3. Do one of the following:
   - Click **Edit**, change the scenario as in [Create a lockdown scenario](#create-a-lockdown-scenario), and click **Save**. *The message **Lockdown "Finance Floor Lockdown" updated.** appears.* **Edit** is greyed out while the scenario is active.
   - Click **Duplicate**. *A copy named **Finance Floor Lockdown (copy)** appears and is selected. It is not active.*
   - Click **Delete**, then click **Delete** in the Delete Lockdown dialog. *The message **Lockdown "Finance Floor Lockdown" deleted.** appears.*

> **Warning:** Deleting a scenario cannot be undone. Deleting an active scenario also ends the lockdown.
