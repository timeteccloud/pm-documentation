---
title: Set up Sentritec One for the first time
portal: User Admin Portal
section: Getting started
order: 3
summary: "The order to set up a new organisation in: sites, devices, users and user groups, doors and access levels, then door schedules."
---

A new organisation starts empty, and each step needs the one before it. For example, a door needs a floor and a device, and an access level needs doors. Follow the steps in order. It is the same order as the side menu.

By the end, the people in your user groups can open the doors their access levels give them, at the times you set.

## Before you begin

You need:

- **Full Access Admin**, or a role that includes permission on **Organization**, **Devices**, **Users**, **Doors / Access Levels** and **Schedules**
- the serial number on each device's label, with each device powered on and connected
- the name and email address of everyone who opens your doors

#### Templates

- [claim-devices-template.csv](files/claim-devices-template.csv) - Add many devices at once on the **Import CSV** tab of **Add Device**
- [users_template.csv](files/users_template.csv) - Import many people at once from the **User** tab

## Step 1: Add your sites, buildings and floors

A site is one location, such as an office, a tower or a campus. Each site has buildings, and each building has floors.

Add them first: every door you add later goes on a floor.

1. Click **Sites › Add Site**.

   ![The Sites page, with the Add Site button at the top right marked](ui/set-up-sentritec-one-for-the-first-time/01-add-site-button.webp)

2. Fill in the **New Site** dialog and save it.
3. Select the site, then click **Add building**.
4. In the **Add Building** dialog, enter **Number of floors**.
   *Sentritec One creates the floors, named Level 1, Level 2 and so on.*

For the full steps, see [Add a site](manage-sites-buildings-and-floors.html#add-a-site) and [Add a building](manage-sites-buildings-and-floors.html#add-a-building) in [Manage sites, buildings and floors](manage-sites-buildings-and-floors.html).

## Step 2: Add your devices

A device is any hardware you connect to Sentritec One, such as a controller or a reader. Adding a device links it to your organisation.

1. Click **Devices › Add Device**.

   ![The Devices page, with the Add Device button at the top right marked](ui/set-up-sentritec-one-for-the-first-time/02-add-device-button.webp)

2. In the **Add Device** dialog, do one of the following:
   - On the **Manual Entry** tab, enter one device's serial number.
   - On the **Import CSV** tab, upload a list of devices.
3. Select the **Timezone**. The device's door schedules run in this timezone.
   *The device appears in the **Devices** list. It is counted under **Unassigned** until you add a door that uses it, in step 4.*

For the full steps, see [Add a device](manage-devices.html#add-a-device) and [Import devices from a CSV file](manage-devices.html#import-devices-from-a-csv-file) in [Manage devices](manage-devices.html).

## Step 3: Add users and user groups

Users are the people who open your doors. They get door access through user groups.

Create the groups now, so they are ready when you set up access levels in step 4.

To open a door, a user needs both:

- a credential, such as a PIN or a keycard
- membership of a user group that has an access level

Click **Users**. For the steps, see [Manage users and user groups](manage-users-and-user-groups.html):

- [Add a user](manage-users-and-user-groups.html#add-a-user), or [Import users from a CSV file](manage-users-and-user-groups.html#import-users-from-a-csv-file) for many people at once.
- [Give a user a credential](manage-users-and-user-groups.html#give-a-user-a-credential).
- [Create a user group](manage-users-and-user-groups.html#create-a-user-group). A group needs at least one member. You can leave its access levels empty and add them in step 4.

![The Users page, with the Add User button marked](ui/set-up-sentritec-one-for-the-first-time/03-add-user-button.webp)

## Step 4: Add doors and access levels

You add a door on the device it is wired to, and place it on a floor. An access level sets which doors a user group can open, and when.

To add a door:

1. Click **Doors / Access Levels › Controllers**.
2. On the device's row, click the **Add Entity** icon (+).

   ![The Controllers tab, with the Add Entity icon on the first device marked](ui/set-up-sentritec-one-for-the-first-time/04-add-entity-icon.webp)

3. In the **Add Entity** dialog, select **Door**, or **In/Out door** for a door with an entry reader and an exit reader.
4. Select **Site** and **Building / floor**. Both are required.
   *The door appears on the **Doors** tab.*

To add an access level, click **Doors / Access Levels › Access Levels › New Level**. In the **New Access Level** dialog:

- **Name** and at least one door under **Assign Doors** are required.
- The schedule grid starts as **No Access** all day, every day. Mark the times the doors can be opened as **Access Granted**.
- Under **Assign User Groups**, check the groups you created in step 3.

For the full steps, see [Add a door](manage-doors-and-access-levels.html#add-a-door) and [Create an access level](manage-doors-and-access-levels.html#create-an-access-level) in [Manage doors and access levels](manage-doors-and-access-levels.html).

#### Good to know

- The **Add Entity** icon is greyed out on a device with no free relay or input. Point at the icon to see the reason.
- You can give the door its access levels in the last step of the **Add Entity** dialog, or later.

## Step 5: Set door schedules

A door schedule sets how a door behaves through the week, for example **Unlocked** during office hours and **Locked** overnight.

This step is optional. Without a schedule, a door stays locked. Users unlock it with their credential, during the times their access level allows. This is called **Access Controlled**.

Click **Schedules › Door Schedules › New Schedule**. In the **New Door Schedule** dialog:

- **Schedule Name** is required.
- Every day starts as **Access Controlled**. To set other times, click a mode above the grid, such as **Unlocked**, then drag across a day from the start time to the end time.
- To set exact times, click a time block, then change **From** and **To** under **Edit Time Block**.
- Under **Assign Doors**, select the doors that follow the schedule.

![The Schedules page on the Door Schedules tab, with the New Schedule button marked](ui/set-up-sentritec-one-for-the-first-time/05-new-schedule-button.webp)

For the full steps, see [Create a door schedule](manage-schedules.html#create-a-door-schedule) in [Manage schedules](manage-schedules.html).

> **Note:** A door needs a credential only while its access mode requires one, such as **Access Controlled**. An **Unlocked** door opens for anyone, with no credential. Where a credential is needed, the credential opens the door only while the user's access level is **Access Granted**.

#### Good to know

- **Door Exceptions**, **Access Exceptions** and **Holidays**, the other tabs of the Schedules page, change the usual week on set dates. You can add them later.
- Once the access levels exist, you can issue keys to visitors on the [Temporary Keys](manage-temporary-keys.html) page.
