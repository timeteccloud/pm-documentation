---
title: Set Up Roll Call Templates
portal: User Admin Portal
section: Emergency response
parent: roll-call
order: 1
summary: Prepare a template for each site that says which door readers count people in and mark them safe, and who is notified.
permission: "**Roll Call**, under **Reports**"
beta: yes
checked: live
---

A roll call template names the site, the door readers that count, and the admins to notify, so a roll call starts with one click. To use one in an emergency, see [Run a Roll Call](roll-call.html).

> **Important:** Prerequisites:
> - Your admin role must include **Edit** on **Roll Call**, under **Reports**.

## Create a template

Create a template for each site before you need it, so a roll call starts with one click. The template names the site, the door readers that count, and the admins to notify.

> **Important:** Prerequisites:
> - The site's doors must exist, each with its reader. See [Add a door](add-doors.html#add-a-door).

1. Go to **Reports › Roll Call › Templates**, then click **Create**.
   *The Create Roll Call Template dialog opens on **Name**.*
2. On **Name**:
   1. In **Roll Call Name**, enter a name, for example `Tower A Fire Drill`.
   2. In **Site**, select the site, for example **KL HQ — Menara TechHub**.
   3. In **Count people who badged in**, select how far back to count, for example **In the last 4 hours**. To count from a set time each day, select **Since a time of day**, then enter the time. If the roll call runs before that time, counting starts from that time yesterday.
   4. **Timezone** starts at **Account time zone**. Change it only for a site in another timezone.
3. Click **Next**.
4. On **Muster Point Readers**, select the checkbox beside each door at the place where people gather, for example **Main Lobby Entrance**. A badge at one of its readers marks the person **Safe**, even if the door does not open. To find a door, enter part of its name in **Select readers…**.
   - A door with two readers lists **Entry reader (IN)** and **Exit reader (OUT)** under it. Selecting the door selects both. To use one reader only, select its row instead.
   - A door with only some of its readers selected shows a dash.
   - A reader fitted on more than one door is selected on each of them.
5. Click **Next**.
6. On **Entrance Readers**, select the checkbox beside each door people come in through, for example **Finance & Legal Entrance** and **HR & People Ops Entrance**. Only a door's entry reader can count people in: an **Exit reader (OUT)** is greyed out. A reader you selected as a Muster Point Reader is also greyed out here: a reader can have only one role.

   ![The Entrance Readers step for Tower A Fire Drill: Finance & Legal Entrance and HR & People Ops Entrance selected, and Main Lobby Entrance greyed out as the Muster Point Reader](ui/roll-call-templates/create-a-template/06-entrance-doors.webp)

7. Click **Next**.
8. (Optional) On **Notifications**, under **Select Who To Notify**, select each admin to notify when the roll call starts, for example **Muhammad Hafiz Ismail**. To find someone, enter part of their name or email in **Add users…**.
9. Click **Save**.

### Troubleshooting

**A red message appears under the door list: Choose 1 to 200 Muster Point Readers. or Choose 1 to 200 Entrance Readers.** <!-- guide-style: ok -->

- **Cause:** No reader is selected on that step.
- **Solution:** Select at least one door or reader, then click **Next** again.

**The door list reads This site has no doors.**

- **Cause:** The site you selected on **Name** has no doors.
- **Solution:** Add the site's doors first. See [Add a door](add-doors.html#add-a-door).

## Edit a template

Edit a template when its door readers change, or when other admins must be notified. A roll call already running keeps the setup it started with.

1. Go to **Reports › Roll Call › Templates**.
2. On the template's row, click the **More actions** icon (three dots), then click **Edit**.
   *The Edit Roll Call Template dialog opens on **Name**.*
3. Change what you need, clicking **Next** to reach each step. Changing **Site** clears every reader, so you select the new site's doors on the next two steps.
4. On **Notifications**, click **Save**.

## Preview a template

Preview a template to see who would be on its roll call if it started now. Nobody is notified.

1. Go to **Reports › Roll Call › Templates**, then click the template's row.
   *The Roll Call Details page opens with **Preview of Tower A Fire Drill** under its title. It lists the people the roll call would count, and the template's setup.*
2. (Optional) To start the roll call from the preview, click **Run** in the yellow bar.

## Delete a template

Delete a template your organisation no longer uses. If its roll call is running, end the roll call first.

> **Warning:** A deleted template cannot be restored. The roll calls that already ran from it are kept in **Records**.

1. Go to **Reports › Roll Call › Templates**.
2. On the template's row, click the **More actions** icon (three dots), then click **Delete**.
3. In the **Delete Tower A Fire Drill?** dialog, click **Delete**.
