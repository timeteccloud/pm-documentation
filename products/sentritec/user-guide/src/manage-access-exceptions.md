---
title: Manage access exceptions
portal: User Admin Portal
section: Doors and access
parent: manage-schedules
order: 3
summary: Change when an access level grants access on selected dates.
permission: Schedules
hatnote: Looking to change what a door does, such as keeping it unlocked? See [Manage door schedules](manage-door-schedules.html).
---

## Create an access exception

An access exception changes when access levels let their user groups in, on selected dates. Use one when the doors of an access level are closed for work, or open for shorter hours. It affects every door in the access levels you check. On each of its dates, the access levels you check grant access only in the exception's **Access Granted** windows. Every other hour of that date is **No Access**.

For example, an access exception on **Finance & Legal Floor** for one date, with one window from 9:00 AM to 5:00 PM, lets Ali Rahman open its doors that day only between those times.

> **Important:** Prerequisites:
> - At least one access level must exist. See [Manage doors and access levels](manage-doors-and-access-levels.html).

1. Go to **Schedules › Access Exceptions**, then click **New Exception**.
   *The New Access Exception dialog opens.*
2. In **Exception name**, enter a name, for example `Gym Refurbishment`.
3. Under **Date source**, select the dates, the same way as for a door exception: **Custom dates** or **Holiday Calendar**. See [Create a door exception](manage-door-exceptions.html#create-a-door-exception).
   *The grid shows one row per date. Each row starts **No Access** all day.*
4. On each date that needs access, drag along the row from the start time to the end time.
   *An **Access Granted** window appears.*
5. (Optional) To set exact times, click the window, then in **Edit Time Block** change **From** and **To**. To give every date the same window, check **Apply to all selected dates**. Click **Apply**.

   ![The New Access Exception dialog for Gym Refurbishment: three dates, an Access Granted window from 9:00 AM to 5:00 PM on the first, and Lobby & Reception checked under Apply to access levels](ui/manage-schedules/create-an-access-exception/05-new-access-exception.webp)

6. Click **Apply to access levels**, then check each access level the exception applies to.
   To find an access level, enter its name in **Filter…**.
7. Click **Save**.
   *The dialog closes and the message **Access exception "Gym Refurbishment" saved · 1 access level** appears. The exception appears in the list.*

**Exception name**, at least one date, at least one **Access Granted** window and at least one access level are required. **Save** stays greyed out until all four are set.

> **Important:** A date left at **No Access** keeps every user of those access levels out all day.

### Good to know

- Windows on one row that overlap or touch join into one window. In the New Access Exception dialog, dragging sets times in 15-minute steps.
- To delete one window, click it, then click **Remove** in **Edit Time Block**. To delete every window, click **Clear schedule** under the grid.
- An access exception changes only the access level's hours. The door still follows its door schedule and door exceptions.

## Edit an access exception

1. Go to **Schedules › Access Exceptions**.
   *The list of access exceptions appears.*
2. On the exception's row, click the **Edit access exception** icon (the pencil).
   *The Edit Access Exception dialog opens with the exception's name, dates, windows and access levels.*

   ![The Access Exceptions list, with the Edit access exception icon on the first row marked](ui/manage-schedules/edit-an-access-exception/02-edit-access-exception-icon.webp)

3. Change any of them, the same way as in [Create an access exception](#create-an-access-exception).
4. Click **Save**.
   *The dialog closes and the message **Access exception "Gym Refurbishment" updated** appears, with the number of access levels.*

## Delete an access exception

> **Warning:** Deleting an access exception cannot be undone. On its dates, its access levels grant access in their own hours again.

1. Go to **Schedules › Access Exceptions**.
   *The list of access exceptions appears.*
2. On the exception's row, click the **Delete access exception** icon (the bin).
   *The Delete "Gym Refurbishment"? dialog opens.*

   ![The Access Exceptions list, with the Delete access exception icon on the first row marked](ui/manage-schedules/delete-an-access-exception/02-delete-access-exception-icon.webp)

3. Click **Delete**.
   *The message **Access exception "Gym Refurbishment" deleted** appears, and the exception leaves the list.*
