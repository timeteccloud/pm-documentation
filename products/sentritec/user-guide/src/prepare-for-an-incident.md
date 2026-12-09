---
title: Prepare for an incident
portal: User Admin Portal
section: Doors and access
parent: manage-doors-and-access-levels
order: 6
summary: Create lockdown scenarios, and activate and release a lockdown.
permission: Doors / Access Levels
---

## Create a lockdown scenario

Create a lockdown scenario before an incident, so nobody has to decide during one. It names the doors to lock and the user groups allowed to activate and release it.

> **Important:** Prerequisites:
> - The doors must already be on a floor, and the user groups must already exist.

1. Go to **Doors / Access Levels › Lockdowns**, then click **New Lockdown**.
2. In the **Create Lockdown Scenario** dialog:
   1. In **Lockdown Name**, enter a name, for example `Finance Floor Lockdown`.
   2. (Optional) In **Emergency Message**, enter the message for people at the site, up to 250 characters.
   3. Under **Assign Doors**, check each door to lock. To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**, or click the **Filter doors** icon.
   4. Click **Permissions**, then select the user groups in each field:
      - **Can activate lockdown**
      - **Can deactivate lockdown**
      - **Can unlock doors** (optional)

      To give a field the same groups as **Can activate lockdown**, click the copy icon beside it.

   ![The Create Lockdown Scenario dialog, with a name and an emergency message entered](ui/manage-doors-and-access-levels/create-a-lockdown-scenario/04-create-lockdown-scenario.webp)

3. Click **Create**.
   *The scenario is selected in the list, and is not active.*

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A required field or card is outlined in red:
  - **Lockdown Name** is empty.
  - No door is checked.
  - **Can activate lockdown** or **Can deactivate lockdown** has no group.
- **Solution:**
  1. Correct each field or card outlined in red.
  2. Click **Create** again.

## Activate and release a lockdown

Activate a lockdown during an incident, to lock the scenario's doors. Release it when the incident is over.

> **Warning:** Only one lockdown is active at a time. Activating a scenario while another is active releases the other, with no separate dialog.

1. Do one of the following:

   ### Option A: From the Lockdowns tab
   1. Go to **Doors / Access Levels › Lockdowns**, then click the scenario's row.
   2. In the panel on the right, click **Activate**.

   ### Option B: From any page, in an emergency
   1. In the header, click the **Activate lockdown** icon. It is hidden while a lockdown is active.
   2. Under **Select Lockdown to Activate**, click the scenario.

2. In the **Activate Lockdown** dialog, which lists each site with its number of doors, click **Activate**.
   *The header at the top of every page turns red and shows **LOCKDOWN**, the scenario's name, its sites and **Release**.*
3. To end the lockdown, click **Release** in the header, or in the scenario's panel on the Lockdowns tab. Then click **Release** in the **Release Lockdown** dialog.
   *The header returns to normal.*

## Edit, duplicate or delete a lockdown scenario

Edit a lockdown scenario when its doors, message or permissions change. Duplicate it to start a new scenario from a copy, or delete one you no longer need.

1. Go to **Doors / Access Levels › Lockdowns**, then click the scenario's row.
2. In the panel on the right, click the **More actions** icon (the three dots), beside **Activate**.

   ![The Lockdowns tab, with the More actions icon in the panel marked](ui/manage-doors-and-access-levels/edit-duplicate-or-delete-a-lockdown-scenario/02-more-actions-icon.webp)

> **Warning:** Deleting a scenario cannot be undone. Deleting an active scenario also ends the lockdown.

3. Do one of the following:
   - Click **Edit**, change the scenario as in [Create a lockdown scenario](#create-a-lockdown-scenario), and click **Save**. **Edit** is greyed out while the scenario is active.
   - Click **Duplicate**. *A copy named **Finance Floor Lockdown (copy)** appears and is selected. It is not active.*
   - Click **Delete**, then click **Delete** in the **Delete Lockdown** dialog.
