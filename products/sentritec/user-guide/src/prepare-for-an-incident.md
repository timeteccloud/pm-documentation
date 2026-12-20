---
title: Set Up Lockdown Scenarios
portal: User Admin Portal
section: Emergency response
parent: lockdowns
order: 1
summary: Create the lockdown scenarios that say which doors lock and who can activate and release them, and edit, duplicate or delete them.
permission: "**Lockdowns**, under **Doors / Access Levels**"
checked: live
---

A lockdown scenario names the doors to lock and the user groups allowed to activate and release it. To use one in an incident, see [Activate and Release a Lockdown](lockdowns.html).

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

      During a lockdown, the scenario's doors refuse every card, face and PIN, guests' temporary keys and the push button. Members of the **Can unlock doors** groups can still open the doors their access level gives them, with their card, face or PIN. They can also open those doors during **Locked** door-schedule hours, whether or not the lockdown is active. Remote unlock from Sentritec One or the Sentritec Pass app is refused during a lockdown or **Locked** hours, for these members too.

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
