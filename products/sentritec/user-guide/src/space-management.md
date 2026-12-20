---
title: Connect Meeting Rooms to Doors
portal: User Admin Portal
section: Integrations
order: 1
summary: Connect your calendar and link your meeting rooms to their doors, so the people invited to a meeting can open those doors while it runs.
permission: Space Management
---

The Space Management page links each meeting room to its doors, so the people invited to a booking can open those doors during the meeting. It has three parts:

- The figures at the top count your **Active rooms**, **Upcoming reservations** and **Unresolved attendees**.
- **Meeting rooms** lists each room, its calendar and the number of doors it opens.
- **Reservations** lists the bookings from the previous 24 hours through the next 30 days. See [Manage Room Bookings](room-bookings.html).

> **Note:** **Space Management** is marked **Beta**. It is in the side menu only for organisations that have the feature.

## Calendar integrations

### Connect a calendar

Connect your organisation's Microsoft Outlook or Google Calendar when your meeting rooms are booked there. Sentritec One then reads each room's bookings every 5 minutes. It only reads the calendars and never changes a booking.

> **Important:** Prerequisites:
> - The **Calendar integrations** icon must be on the page. It appears only for organisations that have calendar integrations. Without it, add bookings yourself. See [Book a room](room-bookings.html#book-a-room).
> - For Microsoft Outlook, an Entra application must have the Microsoft Graph **Calendars.Read** application permission, with tenant-wide admin consent. Your Microsoft 365 administrator sets it up.
> - For Google Calendar, a service account must have the Google Calendar API and domain-wide delegation turned on. In Workspace Admin, its client ID must be authorised for `https://www.googleapis.com/auth/calendar.readonly`.

1. Go to **Space Management**, then click the **Calendar integrations** icon (the gear), at the right end of the page's title bar.
   *The Calendar integrations panel opens. Each tab shows its calendar's status: **not connected**, **active** or **error**.*
2. Do one of the following. You can connect both calendars at once.

   #### Option A: Microsoft Outlook
   1. On the **Microsoft Outlook** tab, enter the Entra application's **Directory (tenant) ID** and **Application (client) ID**.
   2. In **Client secret**, enter the application's client secret.

   #### Option B: Google Calendar
   1. Click the **Google Calendar** tab.
   2. In **Delegated Workspace user**, enter the email of the Workspace user the service account acts as, for example `calendar-admin@example.com`.
   3. In **Service-account JSON key**, paste the whole JSON key file of the service account.

3. Click **Save and test connection**.
   *The tab's status changes to **active**, and **Sync now** appears.*
4. (Optional) To read the rooms' bookings straight away, click **Sync now**.
   *A message gives the number of events read and the number of rooms.*

To change a connection later, open the same tab, change the fields and click **Save and test connection** again. Leave the secret or the JSON key blank to keep the current one.

**Next:** add the rooms whose calendars Sentritec One reads. See [Add a meeting room](#add-a-meeting-room).

#### Troubleshooting

**I click Save and test connection and the panel stays open with a field outlined in red**
- **Cause:** A field is empty or not valid. The message under it says why:
  - **Directory tenant ID is required.** or **Enter a valid tenant GUID.**
  - **Application client ID is required.** or **Enter a valid client GUID.**
  - **Client secret is required for the initial connection.**
  - **Delegated Workspace user is required.** or **Enter a valid Workspace email address.**
  - **Service-account JSON is required for the initial connection.**
  - **Enter valid JSON.** or **JSON must contain a service-account type, client_email, and private_key.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Save and test connection** again.

**The tab's status is error**
- **Cause:** The last connection test failed. The reason appears in red above the fields. Sentritec One stops reading that calendar until a test succeeds.
- **Solution:**
  1. Check the IDs, the secret or the JSON key, and the permissions in Microsoft 365 or Google Workspace.
  2. Click **Save and test connection** again.

**An error message appears after Sync now**
- **Cause:** Sentritec One could not sign in to Microsoft 365 or Google Workspace. The message gives the reason.
- **Solution:**
  1. Check the IDs, the secret or the JSON key.
  2. Click **Save and test connection** again.

**Sync now reports success, but a room's bookings do not appear**
- **Cause:** Sentritec One cannot read that room's calendar. **Sync now** and the connection test show no error for one room.
- **Solution:**
  1. Check the room's **Provider resource ID**. See [Edit a meeting room](#edit-a-meeting-room).
  2. Ask your Microsoft 365 or Google Workspace administrator to check the application's access to that room's calendar.
  3. Click **Sync now** again.

## Meeting rooms

### Add a meeting room

Add a room for each meeting room whose bookings open doors. A room with **Manual / API** takes only the bookings you add yourself, or that another system sends to Sentritec One.

> **Important:** Prerequisites:
> - To read the room's bookings from Microsoft Outlook or Google Calendar, that calendar must be connected. See [Connect a calendar](#connect-a-calendar).

1. Go to **Space Management**, then click **Add room**.
   *The Add meeting room dialog opens.*
2. In the **Add meeting room** dialog:
   1. In **Calendar provider**, select where the room's bookings come from: **Manual / API**, **Google Calendar** or **Microsoft Outlook**. You cannot change it later.
   2. In **Room name**, enter the name people know the room by, for example `Boardroom 1`.
   3. In **Provider resource ID**, enter the room's ID in its calendar. For Microsoft Outlook, enter the room mailbox ID or the room's email. For Google Calendar, enter the room's calendar ID.
   4. (Optional) In **Room email**, enter the room's email address, for example `boardroom@example.com`.
   5. In **Room timezone**, keep your organisation's timezone, or select the room's timezone if it is elsewhere.
3. Click **Create room**.
   *The room appears under **Meeting rooms** with **0 doors**. Its bookings open no door yet.*

**Next:** link the room to its doors. See [Link a room to its doors](#link-a-room-to-its-doors).

#### Troubleshooting

**I click Create room and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why:
  - **Room name is required.**
  - **Provider resource ID is required.**
  - **Room timezone is required.**
  - **Room email must be a valid email address.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create room** again.

**Add room does not appear**
- **Cause:** Your admin role includes **View** but not **Edit** on **Space Management**. Without **Edit**, the page also hides **New booking**, **Cancel access** and the edit and remove icons.
- **Solution:** Ask your Full Access Admin to add the room, or to change your role.

**Calendar provider offers only Manual / API**
- **Cause:** Your organisation does not have calendar integrations.
- **Solution:** Add the room with **Manual / API**, then add its bookings yourself. See [Book a room](room-bookings.html#book-a-room).

### Link a room to its doors

Link a room to every door its attendees pass through, such as the room's own door and the floor's entrance. During each booking, attendees who are users get access to those doors with their own keycard, PIN or face. Sentritec One gives them no new credential.

> **Note:** Remote Unlock in the Sentritec Pass app does not open a door that a person can access only through a booking. They use the reader at the door instead.

1. Go to **Space Management**, then on the room's row under **Meeting rooms**, click **Map doors**.
   *The Door access dialog opens, with the room's name in its title and every door in your organisation.*
2. Check each door the attendees need.
   ***Minutes before** and **Minutes after** appear under the door, both set to 0.*
3. (Optional) In **Minutes before** and **Minutes after**, enter how long the door stays accessible before the meeting starts and after it ends. Each can be 0 to 240 minutes.
   For example, with 15 and 10 minutes, a meeting from 10:00 to 11:00 gives access from 09:45 to 11:10.
4. Click **Save mappings**.
   *The badge on the room's row shows the number of doors.*

To take a door off the room, uncheck it in the same dialog, then click **Save mappings**. A door you add applies to bookings added or changed after you save.

> **Important:** Taking a door off does not take back access that bookings already listed give to it. To stop that access before the booking ends, cancel the booking's access. See [Cancel a reservation's access](room-bookings.html#cancel-a-reservation-s-access).

#### Troubleshooting

**The dialog shows No doors are available in this account.**
- **Cause:** Your organisation has no doors yet.
- **Solution:** Add the doors first. See [Add a door](add-doors.html#add-a-door).

**The button on the room's row reads View mappings, and the checkboxes are greyed out**
- **Cause:** Your admin role includes **View** but not **Edit** on **Space Management**.
- **Solution:** Ask your Full Access Admin to link the doors, or to change your role.

### Edit a meeting room

Edit a room when its name, resource ID, email or timezone changes. Its calendar provider cannot change: to move a room to another calendar, remove it and add it again.

1. Go to **Space Management**, then on the room's row under **Meeting rooms**, click the **Edit room** icon (the pencil).
   *The Edit meeting room dialog opens. **Calendar provider** is greyed out.*
2. Change the room's **Room name**, **Provider resource ID**, **Room email** or **Room timezone**.
3. Click **Save changes**.

### Remove a meeting room

Remove a room when it is no longer used for meetings. The room leaves the list, and its bookings stop giving door access.

> **Warning:** Removing a room cannot be undone from Sentritec One. Its bookings are cancelled, and attendees lose any access they have now or are due to get from them. A removed room cannot be added again with the same **Calendar provider** and **Provider resource ID**.

1. Go to **Space Management**, then on the room's row under **Meeting rooms**, click the **Remove room** icon (the bin).
2. In the dialog, click **Remove**.
