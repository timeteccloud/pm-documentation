---
title: Activate and Release a Lockdown
portal: User Admin Portal
section: Emergency response
order: 1
summary: Lock every door in a lockdown scenario at once during an incident, and release the lockdown when it is over.
permission: "**Lockdowns** and **Activate / Release Lockdown**, under **Doors / Access Levels**"
checked: live
---

A lockdown locks every door in a lockdown scenario at once, and the doors stay locked until someone releases it. Each scenario is set up in advance (see [Set Up Lockdown Scenarios](prepare-for-an-incident.html)).

## Activate and release a lockdown

Activate a lockdown during an incident, to lock the scenario's doors. Release it when the incident is over.

> **Important:** Prerequisites:
> - A lockdown scenario must exist. See [Create a lockdown scenario](prepare-for-an-incident.html#create-a-lockdown-scenario).
> - Your admin role must include **View** on **Lockdowns** and **Activate / Release Lockdown**, both under **Doors / Access Levels**.
>   - Without **View** on **Lockdowns**, the Lockdowns tab, the **Lockdown** icon and the red lockdown header do not appear.
>   - Without **Activate / Release Lockdown**, **Activate**, **Release** and the **Lockdown** icon do not appear.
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
   *The page reloads. For every admin whose role includes **View** on **Lockdowns**, the header at the top of every page turns red. It shows **Lockdown**, the scenario's name, its number of locked doors, the emergency message and **Release**.*

   ![The red header during Finance Floor Lockdown: Lockdown, the scenario's name, 1 door locked, the emergency message and Release](ui/manage-doors-and-access-levels/activate-and-release-a-lockdown/02-lockdown-header.webp)

3. To end the lockdown, do one of the following:
   - In the header, click **Release**, then click **Release** in the **Release Lockdown** dialog.
   - On the Lockdowns tab, click **Release** in the scenario's panel, then click **Release** in the **Release Lockdown** dialog.

   *The header returns to normal.*

### Troubleshooting

**The message Lockdown is active, but the lockdown switch could not be sent to all of its door readers appears**
- **Cause:** A door's reader did not get the lockdown, so the door may still open.
- **Solution:** Release the lockdown and activate it again. If the message comes back, check the doors' devices. See [Check Device Status and Details](check-devices.html).

**The message Lockdown is released, but the lockdown switch could not be sent to all of its door readers appears**
- **Cause:** A door's reader did not get the release, so the door may stay locked. The message stays until you click **Reload**.
- **Solution:** Activate the lockdown and release it again. If the message comes back, check the doors' devices. See [Check Device Status and Details](check-devices.html).
