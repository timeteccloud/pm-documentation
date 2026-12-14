---
title: Set up Sentritec One for the first time
portal: User Admin Portal
section: Getting started
order: 3
summary: "Learn the order to set up a new organisation in: sites, devices, users and user groups, doors and access levels, then door schedules."
permission: "**Organization**, **Devices**, **Users**, **Doors / Access Levels** and **Schedules**"
---

A new organisation starts empty, and each step needs the one before it. For example, a door needs a floor and a device, and an access level needs doors. Follow the steps in order. It is the same order as the side menu.

By the end, the people in your user groups can open the doors their access levels give them, at the times you set.

> **Important:** Prerequisites:
> - Each device must be powered on and connected, with the serial number on its label to hand.
> - You must have the name and email address of everyone who opens your doors.

## Step 1: Add your sites, buildings and floors

A site is one location, such as an office, a tower or a campus. Each site has buildings, and each building has floors.

Add them first: every door you add later goes on a floor.

1. Go to **Sites**, then click **Add Site**.
2. In the **Add Site** dialog, enter the **Site Name**, then click **Create**. The address is optional.
3. Select the site, then click **Add building**.
4. In the **Add Building** dialog, enter the **Building Name** and the **Number of floors**, then click **Create**.
   *Sentritec One creates the floors, named Level 1 to Level N.*

For the full steps, see [Add a site](set-up-sites-and-buildings.html#add-a-site) and [Add a building](set-up-sites-and-buildings.html#add-a-building) in [Sites, buildings and floors](manage-sites-buildings-and-floors.html).

## Step 2: Add your devices

A device is any hardware you connect to Sentritec One, such as a controller or a reader. Adding a device links it to your organisation.

1. Go to **Devices**, then click **Add Device**.
2. In the **Add Device** dialog, do one of the following:
   - On the **Manual Entry** tab, enter one device's **Serial number**, then click **Create**.
   - On the **Import CSV** tab, upload a list of devices and check the ones to add. Then click the import button, for example **Import 3 Devices**. **Download CSV template** gives you a file to fill in.

   *The Dashboard counts it under **Unassigned devices** until you add a door that uses it, in step 4.*

For the full steps, see [Add a device](add-devices.html#add-a-device) and [Import devices from a CSV file](add-devices.html#import-devices-from-a-csv-file) in [Devices](manage-devices.html).

## Step 3: Add users and user groups

Users are the people who open your doors. They get door access through user groups.

Add the users first: a group needs at least one member. Then create the groups, so they are ready when you set up access levels in step 4.

To open a door, a user needs both:

- a credential, such as a PIN or a keycard
- membership of a user group that has an access level

Go to **Users**. For the steps, see [Users and user groups](manage-users-and-user-groups.html):

- [Add a user](add-users.html#add-a-user), or [Import users from a CSV file](add-users.html#import-users-from-a-csv-file) for many people at once.
- [Give a user a credential](give-users-credentials.html#give-a-user-a-credential).
- [Create a user group](manage-user-groups.html#create-a-user-group) on the **Group** tab. You can add the group's access levels in step 4.

## Step 4: Add doors and access levels

You add a door on the device it is wired to, and place it on a floor. An access level sets which doors a user group can open, and when.

To add a door:

1. Go to **Doors / Access Levels**, then click **New Door**.
2. In the **New Door** dialog:
   1. Select **Standard Door** for a door with one reader, or **In / Out Door** for a door with an entry reader and an exit reader.
   2. Enter the door's **Name**.
   3. Select the device in **Device/Reader**. For an **In / Out Door**, select **Entry Reader (In)** and **Exit Reader (Out)** instead.
   4. Select **Building / Floor**. If you have more than one site, select the **Site** first.
3. Click **Create**.

To add an access level, go to **Doors / Access Levels › Access Levels**, then click **New Level**. In the **New Access Level** dialog:

- **Name** and at least one door under **Assign Doors** are required.
- The schedule grid starts as **No access** all day, every day. Drag across a day to mark the times the doors can be opened as **Access Granted**.
- Under **Assign User Groups**, check the groups you created in step 3.
- Click **Create**.

For the full steps, see [Add a door](add-doors.html#add-a-door) and [Create an access level](manage-access-levels.html#create-an-access-level) in [Doors and access levels](manage-doors-and-access-levels.html).

## Step 5: Set door schedules

A door schedule sets how a door behaves through the week, for example **Unlocked** during office hours and **Locked** overnight.

This step is optional. Without a schedule, a door stays **Access Controlled**: users unlock it with their credential, during the times their access level allows.

Go to **Schedules › Door Schedules**, then click **New Schedule**. In the **New Door Schedule** dialog:

- Enter the **Schedule Name**.
- Every day starts as **Access Controlled**. To set other times, click a mode under **Access Mode**, such as **Unlocked**. Then drag across a day from the start time to the end time.
- To set exact times, click **Edit**, then click a time block. Under **Edit Time Block**, change **From** and **To**, then click **Apply**.
- Under **Assign Doors**, check the doors that follow the schedule.
- Click **Create**.

For the full steps, see [Create a door schedule](manage-door-schedules.html#create-a-door-schedule) in [Schedules](manage-schedules.html). The other tabs, **Door Exceptions** and **Holidays**, change the usual week on set dates. You can add them later.

**Next:** to let visitors in without adding them as users, issue them temporary keys. See [Issue a temporary key](manage-temporary-keys.html#issue-a-temporary-key).
