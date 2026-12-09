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

Create an access exception when the doors of an access level are closed for work, or open for shorter hours, on selected dates. It changes when the access levels you check let their user groups in, at every door in those access levels. The doors still follow their door schedule and door exceptions.

On each of its dates, the access levels you check grant access only in the exception's **Access Granted** windows. Every other hour of that date is **No Access**.

For example, an access exception on **Finance & Legal Floor** has one date, with one window from 9:00 AM to 5:00 PM. That day, Ali Rahman can open its doors only between those times.

> **Important:** Prerequisites:
> - At least one access level must exist. See [Manage doors and access levels](manage-doors-and-access-levels.html).

1. Go to **Schedules › Access Exceptions**, then click **New Exception**.

> **Important:** A date left at **No Access** keeps every user of those access levels out all day.

2. In the **New Access Exception** dialog:
   1. In **Exception name**, enter a name, for example `Gym Refurbishment`.
   2. Under **Date source**, select the dates, the same way as for a door exception: **Custom dates** or **Holiday Calendar**. See [Create a door exception](manage-door-exceptions.html#create-a-door-exception).
      *The grid shows one row per date. Each row starts **No Access** all day.*
   3. On each date that needs access, drag along the row from the start time to the end time. Dragging sets times in 15-minute steps. Windows on one row that overlap or touch join into one window.
      *An **Access Granted** window appears.*
   4. (Optional) To set exact times, click the window, then in **Edit Time Block** change **From** and **To**. To give every date the same window, check **Apply to all selected dates**. Click **Apply**.
      To delete one window, click it, then click **Remove** in **Edit Time Block**. To delete every window, click **Clear schedule** under the grid.

      ![The New Access Exception dialog for Gym Refurbishment: three dates, an Access Granted window from 9:00 AM to 5:00 PM on the first, and Lobby & Reception checked under Apply to access levels](ui/manage-schedules/create-an-access-exception/05-new-access-exception.webp)

   5. Click **Apply to access levels**, then check each access level the exception applies to. To find an access level, enter its name in **Filter…**.
3. Click **Save**.
   *The exception appears in the list.*

### Troubleshooting

**Save stays greyed out**
- **Cause:** **Exception name**, a date, an **Access Granted** window or an access level is missing.
- **Solution:** Enter **Exception name**, select at least one date, drag at least one window and check at least one access level.

## Edit an access exception

1. Go to **Schedules › Access Exceptions**, then on the exception's row, click the **Edit access exception** icon (the pencil).

   ![The Access Exceptions list, with the Edit access exception icon on the first row marked](ui/manage-schedules/edit-an-access-exception/02-edit-access-exception-icon.webp)

2. In the **Edit Access Exception** dialog, change the name, dates, windows or access levels, the same way as in [Create an access exception](#create-an-access-exception).
3. Click **Save**.

## Delete an access exception

> **Warning:** Deleting an access exception cannot be undone. On its dates, its access levels grant access in their own hours again.

1. Go to **Schedules › Access Exceptions**, then on the exception's row, click the **Delete access exception** icon (the bin).

   ![The Access Exceptions list, with the Delete access exception icon on the first row marked](ui/manage-schedules/delete-an-access-exception/02-delete-access-exception-icon.webp)

2. Click **Delete**.
