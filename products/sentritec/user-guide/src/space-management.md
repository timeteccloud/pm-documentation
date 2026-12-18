---
title: Space Management
portal: User Admin Portal
section: Integrations
order: 1
summary: Link your meeting rooms to their doors, so the people invited to a meeting can open those doors while it runs.
permission: Space Management
---

The Space Management page links each meeting room to its doors, so the people invited to a booking can open those doors during the meeting. It has three parts:

- The figures at the top count your **Active rooms**, **Upcoming reservations** and **Unresolved attendees**.
- **Meeting rooms** lists each room, its calendar and the number of doors it opens.
- **Reservations** lists the bookings from the previous 24 hours through the next 30 days.

> **Note:** **Space Management** is marked **Beta**. It is in the side menu only for organisations that have the feature.

## Calendar integrations

### Connect a calendar

Connect your organisation's Microsoft Outlook or Google Calendar when your meeting rooms are booked there. Sentritec One then reads each room's bookings every 5 minutes. It only reads the calendars and never changes a booking.

> **Important:** Prerequisites:
> - The **Calendar integrations** icon must be on the page. It appears only for organisations that have calendar integrations. Without it, add bookings yourself. See [Book a room](#book-a-room).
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

**The message Calendar sync failed appears after Sync now**
- **Cause:** Sentritec One could not read the room calendars, although the sign-in test passed. The test does not check access to each room's calendar.
- **Solution:** Ask your Microsoft 365 or Google Workspace administrator to check the application's access to the room calendars. Then click **Sync now** again.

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
- **Solution:** Add the room with **Manual / API**, then add its bookings yourself. See [Book a room](#book-a-room).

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

To take a door off the room, uncheck it in the same dialog, then click **Save mappings**. The change applies to bookings that are added or changed after you save.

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

> **Warning:** Removing a room cannot be undone from Sentritec One. Its bookings are cancelled, and attendees lose any access they have now or are due to get from them.

1. Go to **Space Management**, then on the room's row under **Meeting rooms**, click the **Remove room** icon (the bin).
2. In the dialog, click **Remove**.

## Reservations

### Book a room

Book a room in Sentritec One when the booking is not in a connected calendar. Examples are a room with **Manual / API**, or a meeting that cannot wait for the next sync. Sentritec One does not check whether the room is free, and sends no invitation.

> **Important:** Prerequisites:
> - The room must be in the list under **Meeting rooms**. See [Add a meeting room](#add-a-meeting-room).
> - The room must be linked to its doors, or its bookings open no door. See [Link a room to its doors](#link-a-room-to-its-doors).

1. Go to **Space Management**, then under **Reservations**, click **New booking**.
   *The New booking dialog opens.*
2. In the **New booking** dialog:
   1. In **Room**, select the room. The first room in the list is selected.
   2. (Optional) Enter the meeting's **Subject** and **Organizer email**, for example `Budget review` and `ali.rahman@example.com`.
   3. In **Starts** and **Ends**, select the meeting's date and time, in your organisation's timezone. They start at one and two hours from now.
   4. Under **Attendees**, enter each person's email in **Attendee email**, and if you like, their name. Click **Add attendee** for each further person.

   The organiser gets door access only if you also add them as an attendee. To take a row out, click its **Remove attendee** icon (the bin).
3. Click **Create booking**.
   *The booking appears under **Reservations**. Attendees who are users can open the room's doors during the meeting.*

#### Troubleshooting

**Create booking is greyed out**
- **Cause:** A field is not valid. The message under it says why:
  - **End time must be after the start time.**
  - **Attendee email must be a valid email address.**
- **Solution:** Correct the field. **Create booking** turns active once every field is valid.

**New booking is greyed out**
- **Cause:** Your organisation has no meeting room yet. The tip on the button says **Add a meeting room first**.
- **Solution:** Add a room first. See [Add a meeting room](#add-a-meeting-room).

### View a reservation's attendees

View the attendees to see who gets door access from a booking, and who does not. The **Attendees** column gives the number of attendees and, in amber, the number that are unresolved.

1. Go to **Space Management**, then under **Reservations**, on the booking's row, click the number in the **Attendees** column.
   *The Attendees dialog opens, with each attendee's name, email and status.*

Each attendee has one of these statuses:

| Status | What it means |
| --- | --- |
| **Resolved** | The email matches a user whose **Door Access** is turned on. The person can open the room's doors during the booking. |
| **Unresolved** | The email matches no such user, such as a visitor. The person gets no door access from the booking. |
| **Declined** | The person declined the meeting. They get no door access from the booking. |

A user whose **Door Access** is turned off is **Unresolved**. To fix that, see [Edit a user](look-after-users.html#edit-a-user).

### Give an unresolved attendee a temporary key

Give a visitor a temporary key when they are invited to a meeting but are not a user. The key works on its own: cancelling the meeting does not revoke it.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Temporary Keys**. Otherwise **Add as Temp Key** does not appear.
> - Temporary keys must be turned on, and you must be in a group that is allowed to issue them. See [Change the Temporary Keys settings](manage-temporary-keys.html#change-the-temporary-keys-settings).
> - The meeting must not have ended yet.

1. Go to **Space Management**, then under **Reservations**, on the booking's row, click the number in the **Attendees** column.
2. On the visitor's row, click **Add as Temp Key**.
   *The Add Temp Key dialog opens. The visitor's name and email, the purpose `Meeting:` with the subject, and the meeting's times are filled in.*
3. Under **Assign Access Level**, check each access level whose doors the visitor needs. The key does not follow the doors linked to the room.
4. Click **Create**.
   *The Temporary Key dialog opens with the key's QR code and PIN.*
5. (Optional) To email the key to the visitor, click **Share**.

The key then appears on the Temporary Keys page like any other key. See [Temporary keys](manage-temporary-keys.html).

#### Troubleshooting

**Add as Temp Key is greyed out**
- **Cause:** The tip on the button gives the reason:
  - **Temporary Keys feature is disabled**
  - **You are not in a group that is allowed to issue temporary keys**
  - **This meeting has already ended**
- **Solution:** For the first two, ask an admin to change the Temporary Keys settings. See [Change the Temporary Keys settings](manage-temporary-keys.html#change-the-temporary-keys-settings). A meeting that has ended needs no key.

### Cancel a reservation's access

Cancel a booking's access when a meeting is called off, or must no longer open doors. The attendees lose access to the room's doors. Temporary keys issued for the meeting keep working until their end time.

> **Warning:** Cancelling access cannot be undone from Sentritec One. If the meeting stays in the room's calendar, cancel it there too. Otherwise a later change to the meeting can make the booking active again.

1. Go to **Space Management**, then under **Reservations**, on the booking's row, click **Cancel access**.
2. In the dialog, click **Cancel access**.
   *The **Access** column changes to **cancelled**.*

**Cancel access** appears only on a booking whose **Access** column shows a number of active grants, such as **2 active**.
