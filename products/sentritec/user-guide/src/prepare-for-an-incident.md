---
title: Set Up and Activate Lockdowns
portal: User Admin Portal
section: Emergency response
order: 1
summary: Create lockdown scenarios, and activate and release a lockdown.
permission: Doors / Access Levels
checked: live
---

## Create a lockdown scenario

Create a lockdown scenario before an incident, so nobody has to decide during one. It names the doors to lock and the user groups allowed to activate and release it. When the scenario is activated, every door in it locks at once and stays locked until the lockdown is released.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Lockdowns**, under **Doors / Access Levels**. Otherwise **New Lockdown** does not appear.
> - The doors must already exist. See [Add a door](add-doors.html#add-a-door).
> - The user groups must already exist. See [Create a user group](manage-user-groups.html#create-a-user-group).

1. Go to **Doors / Access Levels › Lockdowns**, then click **New Lockdown**.
2. In the **Create Lockdown Scenario** dialog:
   1. In **Lockdown Name**, enter a name, for example `Finance Floor Lockdown`.
   2. (Optional) In **Emergency Message**, enter the message shown in the header of Sentritec One during the lockdown, up to 250 characters.
   3. Under **Assign Doors**, check each door to lock. To find a door, enter its name, site, building or floor in **Search by site, building, floor, or door**, or click the **Filter doors** icon.
   4. Click **Permissions**, then select the user groups in each field:
      - **Can activate lockdown**
      - **Can deactivate lockdown**
      - **Can unlock doors** (optional)

      To give a field the same groups as **Can activate lockdown**, click the copy icon beside it.

      During a lockdown, the scenario's doors refuse every card, face and PIN, guests' temporary keys and the push button. Members of the **Can unlock doors** groups can still open the doors their access level gives them. They can also open those doors during **Locked** door-schedule hours, whether or not the lockdown is active.

   ![The Create Lockdown Scenario dialog for Finance Floor Lockdown, with its emergency message and Finance & Legal Entrance checked](ui/manage-doors-and-access-levels/create-a-lockdown-scenario/04-create-lockdown-scenario.webp)
3. Click **Create**. It is greyed out until **Can activate lockdown** and **Can deactivate lockdown** each have a group.
   *The scenario is not active until you activate it.*

### Troubleshooting

**I click Create and the dialog stays open**
- **Cause:** A field is outlined in red, with its message under it:
  - **Name is required.**
  - **At least one door is required.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create** again.

## Activate and release a lockdown

Activate a lockdown during an incident, to lock the scenario's doors. Release it when the incident is over.

> **Important:** Prerequisites:
> - Your admin role must include **Activate / Release Lockdown**, under **Doors / Access Levels**. Otherwise **Activate**, **Release** and the **Lockdown** icon do not appear.
> - To activate a scenario, you must be in one of its **Can activate lockdown** groups. To release it, you must be in one of its **Can deactivate lockdown** groups. You are in a group when the user your admin account belongs to is a member of it.

> **Warning:** Only one lockdown is active at a time. Activating a scenario while another is active releases the other, with no separate dialog. You must also be in a **Can deactivate lockdown** group of the active one. A door whose reader is **Offline** locks only when its reader is back online.

1. Do one of the following:

   #### Option A: From the Lockdowns tab
   1. Go to **Doors / Access Levels › Lockdowns**, then click the scenario's row.
   2. In the panel on the right, click **Activate**.

   #### Option B: From any page, in an emergency
   1. In the header, click the **Lockdown** icon (the shield). It is hidden while a lockdown is active.
   2. In the **Select Lockdown to Activate** dialog, click the scenario.

2. In the **Activate Lockdown** dialog, which lists each site with its number of doors, click **Activate**.
   *The page reloads. The header at the top of every page turns red. It shows **Lockdown**, the scenario's name, its number of locked doors, the emergency message and **Release**.*

   ![The red header during Finance Floor Lockdown: Lockdown, the scenario's name, 1 door locked, the emergency message and Release](ui/manage-doors-and-access-levels/activate-and-release-a-lockdown/02-lockdown-header.webp)

3. To end the lockdown, do one of the following:
   - In the header, click **Release**, then click **Release** in the **Release Lockdown** dialog.
   - On the Lockdowns tab, click **Release** in the scenario's panel, then click **Release** in the **Release Lockdown** dialog.

   *The header returns to normal.*

### Troubleshooting

**The message Lockdown is active, but the lockdown switch could not be sent to all of its door readers appears**
- **Cause:** A door's reader did not get the lockdown, so the door may still open.
- **Solution:** Release the lockdown and activate it again. If the message comes back, check the doors' devices. See [Check Device Status and Details](check-devices.html).

## Edit, duplicate or delete a lockdown scenario

Edit a lockdown scenario when its doors, message or permissions change. Duplicate it to start a new scenario from a copy, or delete one you no longer need.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Lockdowns**, under **Doors / Access Levels**. Otherwise the **More actions** icon does not appear.

1. Go to **Doors / Access Levels › Lockdowns**, then click the scenario's row.
2. In the panel on the right, click the **More actions** icon (the three dots), beside **Activate**.

   ![The Lockdowns tab, with the More actions icon in the panel marked](ui/manage-doors-and-access-levels/edit-duplicate-or-delete-a-lockdown-scenario/02-more-actions-icon.webp)

> **Warning:** Deleting a scenario cannot be undone.

3. Do one of the following:
   - Click **Edit**. In the **Edit Lockdown Scenario** dialog, change the scenario as in [Create a lockdown scenario](#create-a-lockdown-scenario), and click **Save**. **Edit** is greyed out while the scenario is active.
   - Click **Duplicate**. The **Create Lockdown Scenario** dialog opens with a copy, named for example **Finance Floor Lockdown (copy)**. Change it as needed, and click **Create**.
   - Click **Delete**, then click **Delete** in the **Delete Lockdown** dialog. To delete an active scenario, release it first.
