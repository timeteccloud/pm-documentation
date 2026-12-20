---
title: Manage Room Bookings
portal: User Admin Portal
section: Integrations
parent: space-management
order: 1
summary: Book a room, give a meeting's guests a temporary key, and cancel a booking's door access.
permission: Space Management
---

Under **Reservations**, the Space Management page lists the bookings from the previous 24 hours through the next 30 days. During each booking, attendees who are users can open the doors linked to its room.

## Attendee statuses

Each attendee on a booking has one of these statuses:

| Status | What it means |
| --- | --- |
| **Resolved** | The email matches a user whose **Door Access** is turned on. The person can open the room's doors during the booking. |
| **Unresolved** | The email matches no such user, such as a guest. The person gets no door access from the booking. |
| **Declined** | The person declined the meeting. They get no door access from the booking. |

For a booking read from a calendar, the organiser is listed as an attendee too, and gets door access like the others.

A user whose **Door Access** is turned off is **Unresolved**. To fix that, see [Edit a user](look-after-users.html#edit-a-user). Sentritec One matches attendees when it reads the booking, so a change to the user applies only once the meeting changes in its calendar.

## Changes in the calendar

Sentritec One follows a change to a meeting in its calendar at the next sync:

- A meeting moved to other times moves its door access to the new times.
- An attendee taken off the meeting, or who declines it, loses door access.
- A meeting cancelled in its calendar shows **cancelled** in the **Access** column, and its attendees lose door access.

## Book a room

Book a room in Sentritec One when the booking is not in a connected calendar. Examples are a room with **Manual / API**, or a meeting that cannot wait for the next sync. Sentritec One does not check whether the room is free, and sends no invitation.

> **Important:** Prerequisites:
> - The room must be in the list under **Meeting rooms**. See [Add a meeting room](space-management.html#add-a-meeting-room).
> - The room must be linked to its doors, or its bookings open no door. See [Link a room to its doors](space-management.html#link-a-room-to-its-doors).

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

### Troubleshooting

**Create booking is greyed out**
- **Cause:** A field is not valid. The message under it says why:
  - **End time must be after the start time.**
  - **Attendee email must be a valid email address.**
- **Solution:** Correct the field. **Create booking** turns active once every field is valid.

**New booking is greyed out**
- **Cause:** Your organisation has no meeting room yet. The tip on the button says **Add a meeting room first**.
- **Solution:** Add a room first. See [Add a meeting room](space-management.html#add-a-meeting-room).

## Give an unresolved attendee a temporary key

Give a guest a temporary key when they are invited to a meeting but are not a user. The key works on its own: cancelling the meeting does not revoke it.

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Temporary Keys**. Otherwise **Add as Temp Key** does not appear.
> - Temporary keys must be turned on, and you must be in one of the allowed groups, if any are set. See [Change the Temporary Keys settings](set-temporary-key-rules.html#change-the-temporary-keys-settings).
> - The meeting must not have ended yet.

1. Go to **Space Management**, then under **Reservations**, on the booking's row, click the number in the **Attendees** column. The number in amber is how many attendees are unresolved.
   *The Attendees dialog opens, with each attendee's name, email and status.*
2. On the guest's row, click **Add as Temp Key**.
   *The Add Temp Key dialog opens. The guest's name and email, the purpose `Meeting:` with the subject, and the meeting's times are filled in.*
3. Under **Assign Access Level**, check each access level whose doors the guest needs. The key does not follow the doors linked to the room. The list shows only the access levels allowed for temporary keys.
4. Click **Create**.
   *The Temporary Key dialog opens with the key's QR code and PIN.*
5. (Optional) To email the key to the guest, click **Share**.

The key then appears on the Temporary Keys page like any other key. See [Temporary Keys](manage-temporary-keys.html).

### Troubleshooting

**Add as Temp Key is greyed out**
- **Cause:** The tip on the button gives the reason:
  - **Temporary Keys feature is disabled**
  - **You are not in a group that is allowed to issue temporary keys**
  - **This meeting has already ended**
- **Solution:** For the first two, ask an admin to change the Temporary Keys settings. See [Change the Temporary Keys settings](set-temporary-key-rules.html#change-the-temporary-keys-settings). A meeting that has ended needs no key.

## Cancel a reservation's access

Cancel a booking's access when a meeting is called off, or must no longer open doors. The attendees lose access to the room's doors. Temporary keys issued for the meeting keep working until their end time.

> **Warning:** Cancelling access cannot be undone from Sentritec One. If the meeting stays in the room's calendar, cancel it there too. Otherwise a later change to the meeting can make the booking active again.

1. Go to **Space Management**, then under **Reservations**, on the booking's row, click **Cancel access**.
2. In the dialog, click **Cancel access**.
   *The **Access** column changes to **cancelled**.*
