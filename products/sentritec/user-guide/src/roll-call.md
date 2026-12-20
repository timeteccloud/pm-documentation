---
title: Run a Roll Call
portal: User Admin Portal
section: Emergency response
order: 2
summary: Count who is safe on a site in an emergency or a drill, and prepare the templates that say which door readers to count.
permission: "**Roll Call**, under **Reports**"
checked: live
---

> **Note:** In an emergency, go straight to [Start a roll call](#start-a-roll-call).

A roll call counts who is still on a site, so you can check everyone is safe. The **Roll Call** page, marked **Beta**, has two tabs:

- **Records**: lists every roll call that has run, with any roll call in progress at the top.
- **Templates**: holds the roll calls you prepare in advance.

> **Important:** Prerequisites:
> - To create, run or end a roll call, or mark people safe, your admin role must include **Edit** on **Roll Call**. With **View** only, you can open and export roll calls.

## Templates

### Create a template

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
4. On **Muster Point Readers**, check each door at the place where people gather, for example **Main Lobby Entrance**. A badge at one of its readers marks the person **Safe**, even if the door does not open. To find a door, enter part of its name in **Select readers…**.
   - A door with two readers lists **Entry reader (IN)** and **Exit reader (OUT)** under it. Checking the door checks both. To use one reader only, check its row instead.
   - A door with only some of its readers checked shows a dash.
   - A reader fitted on more than one door is checked on each of them.
5. Click **Next**.
6. On **Entrance Readers**, check each door people come in through, for example **Finance & Legal Entrance** and **HR & People Ops Entrance**. Only a door's entry reader can count people in: an **Exit reader (OUT)** is greyed out. A reader you checked as a Muster Point Reader is also greyed out here: a reader can have only one role.

   ![The Entrance Readers step for Tower A Fire Drill: Finance & Legal Entrance and HR & People Ops Entrance checked, and Main Lobby Entrance greyed out as the Muster Point Reader](ui/roll-call/create-a-template/06-entrance-doors.webp)

7. Click **Next**.
8. (Optional) On **Notifications**, under **Select Who To Notify**, check each admin to notify when the roll call starts, for example **Muhammad Hafiz Ismail**. To find someone, enter part of their name or email in **Add users…**.
9. Click **Save**.

#### Troubleshooting

**A red message appears under the door list: Choose 1 to 200 Muster Point Readers. or Choose 1 to 200 Entrance Readers.** <!-- guide-style: ok -->

- **Cause:** No reader is checked on that step.
- **Solution:** Check at least one door or reader, then click **Next** again.

**The door list reads This site has no doors.**

- **Cause:** The site you selected on **Name** has no doors.
- **Solution:** Add the site's doors first. See [Add a door](add-doors.html#add-a-door).

### Edit a template

Edit a template when its door readers change, or when other admins must be notified. A roll call already running keeps the setup it started with.

1. Go to **Reports › Roll Call › Templates**.
2. On the template's row, click the **More actions** icon (three dots), then click **Edit**.
   *The Edit Roll Call Template dialog opens on **Name**.*
3. Change what you need, clicking **Next** to reach each step. Changing **Site** unchecks every reader, so you check the new site's doors on the next two steps.
4. On **Notifications**, click **Save**.

### Preview a template

Preview a template to see who would be on its roll call if it started now. Nobody is notified.

1. Go to **Reports › Roll Call › Templates**, then click the template's row.
   *The Roll Call Details page opens with **Preview of Tower A Fire Drill** under its title. It lists the people the roll call would count, and the template's setup.*
2. (Optional) To start the roll call from the preview, click **Run** in the yellow bar.

### Delete a template

Delete a template your organisation no longer uses. You cannot delete a template while its roll call is running: **Delete** is greyed out until the roll call ends.

> **Warning:** A deleted template cannot be restored. The roll calls that already ran from it are kept in **Records**.

1. Go to **Reports › Roll Call › Templates**.
2. On the template's row, click the **More actions** icon (three dots), then click **Delete**.
3. In the **Delete Tower A Fire Drill?** dialog, click **Delete**.

## Roll calls

A roll call lists the people who badged in at one of its Entrance Readers during its counting period and have not badged out since. Each person is **Unknown** until they badge at a Muster Point Reader, or you mark them **Safe**. Someone who came in without badging at an Entrance Reader, such as with a remote unlock, is not on the roll call. Someone who leaves through a door with no exit reader, or by its push button, stays on it.

### Start a roll call

Start a roll call in an emergency or a drill. The admins on the template are notified by app push and email. Everyone on the roll call gets an email asking them to go to their muster point.

> **Important:** Prerequisites:
> - The site must have a template. See [Create a template](#create-a-template).

1. Do one of the following:
   - In the top bar, click the **Start roll call** icon (two people), then select the template, for example **Tower A Fire Drill**. A green dot on the icon means a roll call is running.
   - Go to **Reports › Roll Call**, click **Run**, then select the template.
   - Go to **Reports › Roll Call › Templates**, then click the **Run roll call** icon (the play button) on the template's row.

     ![The Templates tab with Tower A Fire Drill: Muster Point Reader Main Lobby Entrance (IN), 2 Entrance Readers, 1 person notified, and the Run roll call icon marked](ui/roll-call/start-a-roll-call/01-templates-list.webp)

   *The roll call starts as soon as you select the template, without a dialog, and the Roll Call Details page opens.*

   A template marked **Running** already has a roll call running. Selecting it opens that roll call instead of starting a second one.

**Next:** account for the people who are still **Unknown**. See [Mark people safe](#mark-people-safe).

#### Troubleshooting

**The template is greyed out, or a red message appears under its name**

- **Cause:** The message says which readers are missing: **The template has no Muster Point Reader on a live door of its site.** or **The template has no Entrance Reader on a live door of its site.** Its doors or readers were deleted or moved to another site.
- **Solution:** Check the readers again. See [Edit a template](#edit-a-template).

### Mark people safe

Mark a person safe when you have seen them at the assembly point, or they have told you they are safe. People who badge at a Muster Point Reader become **Safe** without you. The page updates every few seconds while the roll call runs.

1. Go to **Reports › Roll Call**, then click the roll call's row. Its **Status** is **Running**.
   *The Roll Call Details page opens. The card on the left counts the people who are **Safe** and **Unknown**. The list shows everyone on the roll call, **Unknown** first.*
2. Click **Unknown**, for example **Unknown (3)**, to list only the people not yet accounted for.
3. (Optional) To narrow the list:
   - Click **Groups**, then check a group, for example **Finance**. Guests with a temporary key are under **Guests**, marked **GUEST** with their host.
   - In **Search people…**, enter part of a name, for example `Ali`.

   **Last Location** is the door where the person last badged; point at it to see the building and floor. **Last Seen** is when.
4. On the person's row, click **Mark Safe**, for example for **Ali Rahman**.
   *Ali Rahman's status changes to **Safe**, with your name and the time under it. To take it back, click **Undo** in the message that appears. **Undo** is there for about 6 seconds.*

To see how a person became safe, point at their **Safe** status: **Muster badge** or **Marked safe**.

### End a roll call

End a roll call when everyone is accounted for, or the drill is over. Badges after the end are not counted, but you can still mark people safe. An ended roll call cannot be restarted: to count again, start a new one from the template.

1. Go to **Reports › Roll Call**, then click the roll call's row.
2. Click **End Report**. When nobody is **Unknown**, you can click **Everyone is safe. End roll call** on the card on the left instead.
3. In the **End roll call?** dialog, click **End Roll Call**.

## Records

### Find a past roll call

Find a past roll call to review a drill or an incident. The **Safe** column shows how many people were safe out of everyone on the roll call, for example **42 of 45 safe**.

1. Go to **Reports › Roll Call**.
2. Use the boxes under the column headings to narrow the list:
   - Under **Template Name**, enter part of the name in **Search roll calls…**, for example `Tower A`.
   - Under **Site**, **Status** or **Started**, select a site, **Running** or **Ended**, or a date.
3. Click the roll call's row.
   *The Roll Call Details page opens. The card on the left shows who started and ended the roll call, and the setup it ran with.*

### Export a roll call

Export a roll call to keep a record of a drill or an incident, or to share it. The CSV file lists everyone on the roll call, whatever the filters show. For each person, it gives their groups or host, last location, last seen and status, and how and when they became safe.

1. Go to **Reports › Roll Call**, then click the roll call's row.
2. Click **Export**.
   *The file `roll-call-<number>.csv` downloads.*
