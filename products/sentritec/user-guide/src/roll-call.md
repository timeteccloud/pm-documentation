---
title: Run a Roll Call
portal: User Admin Portal
section: Emergency response
order: 2
summary: Count who is safe on a site in an emergency or a drill, mark people safe, and find and export past roll calls.
permission: "**Roll Call**, under **Reports**"
checked: live
---

A roll call counts who is still on a site, so you can check everyone is safe. The **Roll Call** page, marked **Beta**, has two tabs:

- **Records**: lists every roll call that has run, with any roll call in progress at the top.
- **Templates**: holds the roll calls you prepare in advance. See [Set Up Roll Call Templates](roll-call-templates.html).

> **Important:** Prerequisites:
> - To start or end a roll call, or mark people safe, your admin role must include **Edit** on **Roll Call**. With **View** only, you can open and export roll calls.
> - The site must have a roll call template. See [Set Up Roll Call Templates](roll-call-templates.html).

## Roll calls

A roll call lists the people who badged in at one of its Entrance Readers during its counting period and have not badged out since. Each person is **Unknown** until they badge at a Muster Point Reader, or you mark them **Safe**. Someone who came in without badging at an Entrance Reader, such as with a remote unlock, is not on the roll call. Someone who leaves through a door with no exit reader, or by its push button, stays on it.

### Start a roll call

Start a roll call in an emergency or a drill. The admins on the template are notified by app push and email. Everyone on the roll call gets an email asking them to go to their muster point.

> **Important:** Prerequisites:
> - The site must have a template. See [Create a template](roll-call-templates.html#create-a-template).

1. Do one of the following:
   - In the top bar, click the **Start roll call** icon (two people), then select the template, for example **Tower A Fire Drill**. A green dot on the icon means a roll call is running.
   - Go to **Reports › Roll Call**, click **Run**, then select the template.
   - Go to **Reports › Roll Call › Templates**, then click the **Run roll call** icon (the play button) on the template's row.

     ![The Templates tab with Tower A Fire Drill: Muster Point Reader Main Lobby Entrance (IN), 2 Entrance Readers, 1 person notified, and the Run roll call icon marked](ui/roll-call/start-a-roll-call/01-templates-list.webp)

   *The roll call starts as soon as you select the template, without a dialog, and the Roll Call Details page opens.*

   A template marked **Running** already has a roll call running. Selecting it opens that roll call instead of starting a second one.

> **Note:** People on the roll call who sign in to the Sentritec Pass app also get a push: **Are you safe? Let's meet at the muster point.** The push does not mark them **Safe**. They become **Safe** only when they badge at a Muster Point Reader, or you mark them safe.

**Next:** account for the people who are still **Unknown**. See [Mark people safe](#mark-people-safe).

#### Troubleshooting

**The template is greyed out, or a red message appears under its name**

- **Cause:** The message says which readers are missing: **The template has no Muster Point Reader on a live door of its site.** or **The template has no Entrance Reader on a live door of its site.** Its doors or readers were deleted or moved to another site.
- **Solution:** Check the readers again. See [Edit a template](roll-call-templates.html#edit-a-template).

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
