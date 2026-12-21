# User guide format rules

**Job:** how every guide is put together: its parts and the layout of each,
their order, the heading levels and a step's shape. **Read:** in full, before any change to a guide.
Wording is in `writing-rules.md`; what to write for a change is in
`content-types.md`; the Markdown is in `markdown.md`.

## One guide per side menu page, one section per task

A guide covers one side menu page (Users) and has one section for each task on
it (Add a user), so a reader jumps straight to the task they need. When the
page holds several kinds of thing, the title names them
(`Sites, Buildings and Floors`) and each gets its own `##` group.

- A guide is titled with what the reader does on it, starting with the verb,
  in Title Case, so a reader searching for a task finds it by its words.
  A parent page that only groups its sub-pages, and a page that explains how
  something works, is titled with its topic instead.
  **Use:** `Add and Modify Access Levels` · `Search the Event Log` · `Door Schedules and Exceptions` · `How Door Access Works`
  **Not:** `Access levels` · `Event log` · `Schedules`
- A sub-page leaves out the words its parent's title already says. The
  breadcrumb above the title shows the parent.
  **Use:** under `Single Sign-On (SSO)`: `Okta` · `Require or Remove`
  **Not:** `Set Up SSO with Okta` · `Require or Remove SSO`

```markdown
---
front matter (see markdown.md)
---

Overview: one or two sentences. What the page is for.
> **Important:** Prerequisites:   (only if every task needs more than the permission)

## Add users                       <- a group of related tasks (h2)

### Add a user                     <- one task (h3)
When, then what happens as a result. Not a list of the steps.
> **Important:** Prerequisites:      (only what this task adds)
> - …
1. Numbered steps, one action each; a dialog's fields as sub-steps.
**Next:** …                        <- optional, one line
#### Troubleshooting               <- optional; problems the reader often hits

### Import users from a CSV file
…
```

- **h2** groups tasks by what the reader is doing (`Add users`, `Look after
  users`, `User groups`), in the order a new admin needs them.
- **h3** is one task, named as a verb phrase. "On this page" lists h2 and h3,
  so every task is one click away.
- Keep both short enough to read at a glance in "On this page". An h2 is the
  name of that part of the page, as the screen names it where it can; an h3
  names one task, not two or three joined by "or".
  **Use:** `## Access methods` · `### Turn an unlock method on or off`
  **Not:** `## Set how people unlock from the Sentritec Pass app` · `### Turn Bluetooth Unlock or Remote Unlock on or off`
- **h4** (`Troubleshooting`, `Option A: …`) stays inside the task and out of
  "On this page".
- Start every task from the side menu, even though earlier tasks did too: a
  reader who jumps to a task has not read the ones above it.
- Link another task on the same page with its heading's anchor:
  `[Find a user](#find-a-user)`.
- To add a task to a page that already has a guide, add a section to that
  guide, never a new guide.
- An edit is its own task only when the change has a consequence (it has a
  **Warning:**, or changes access for other people), some fields cannot be
  changed or the dialog differs from adding, the Edit control is hard to find,
  or changing is the whole job (a setting, a password, a profile). Otherwise
  it is one line at the end of the add task:
  **Use:** `To change an alert rule later, click the **Edit rule** icon (the pencil) on its row. The dialog is the same.`
  **Not:** `### Edit an alert rule` with three steps that repeat [Create an alert rule](…).

Getting started guides and concept pages (`How … works`) are the exceptions to
one guide per page. The layout of each part is in "The parts of a guide" below.

## A guide split into sub-pages

Split a guide when its task groups are separate jobs: a reader comes for one
and not the others (adding a door, unlocking doors, preparing a lockdown).
Keep it one page when its tasks are one job done together (find an event,
export it). Length alone is not a reason.

- The guide becomes a short overview page: its opening and its
  `Prerequisites:` box, if any. The build adds **Pages in this guide**: a card
  for each sub-page with its title and summary. Do not list the sub-pages
  yourself.
- Each sub-page's `summary:` is one plain sentence saying what the reader does
  there, not its task names strung together.
  **Use:** `Let someone in from Sentritec One: unlock one door, override its schedule or unlock every door.`
  **Not:** `Unlock one door, override a door's schedule and unlock every door.`
- Each `##` group becomes a sub-page with `parent: <guide slug>` and the
  guide's `permission:`; its tasks become `##`, their parts `###`.
- One level of sub-pages only: section, guide, sub-page.
- `python toolkit/user-guide/split_guide.py products/<product>/user-guide <slug>`
  does the split and rewrites every link and the hub entry; read the result,
  then build. The build warns about any link to a missing page or heading.

## Where a guide sits

- `section` places the guide in the left list. It is one of the product's
  sections, listed in `user_guide_sections:` in its `product.yml` and described
  in its `house-style/user-guide.md`, grouped by what the reader is trying to
  do, not by the module's name. A new section goes in both places.
- `order` sets the guide's place within its section.

## A step

```markdown
3. Click **Create**.
   *The person's **Status** is Not invited: they have no invitation to the Sentritec Pass app yet.*
```

- One action per step, starting with the verb. A dialog or form is one step
  that names it (`In the **Add User** dialog:`), with its fields as sub-steps
  (a., b., …). Plain fields with nothing to explain share one sub-step:
  `Enter the person's **First Name**, **Last Name** and **Email**.`
- The steps then show the shape of the task: get there, fill in, save.
- The first step of a task goes to the page, by its side menu path, then
  clicks the button that starts the task:
  `Go to **Schedules › Door Schedules**, then click **New Schedule**.`
  "Go to" covers the clicks along the path; "click" is the action.
- The result goes on its own line after the action, written `*…*`: what opens,
  appears or changes. Leave it out when it only repeats the label just clicked
  (see "Results" in `writing-rules.md`).
- A field step names the field and what to enter:
  `In **Email**, enter the person's email.`
- Optional steps start with `(Optional)`.

## The parts of a guide

### Guide

One per side menu page. Start from `assets/template.md`; the parts and their
order are at the top of this file.
Model: `products/sentritec/user-guide/src/add-users.md`.

### Task

One `###` section: one thing the reader does, named as a verb phrase.

```markdown
### Add a user

When the reader does this, then what happens as a result (what changes,
what stays, what is sent, how to undo it).

> **Important:** Prerequisites:
> - Only what this task needs beyond the page's permission.

1. Go to **Users › User**, then click **Add User**.
2. …
```

It goes under the `##` group for what the reader is doing (`Add users`, `Look
after users`). Then, only if needed: a Next line, then Troubleshooting. Model:
`add-users.md`, "Add a user".

### Getting started guide

For a topic a new admin needs before any one page: signing in, finding the way
round, the first-day setup order, their own profile. It has one goal and plain
`##` sections instead of tasks, and its screenshots go in `ui/<guide>/`.

It never repeats a page's task: it says what the step is for in a sentence and
links the page's guide
(`[Users and user groups](manage-users-and-user-groups.html#add-a-user)`).
A page with no guide yet is named without a link.
Model: `sign-in-to-sentritec-one.md`.

### What the reader needs

What a reader needs before they start goes where they need it:

- **The permission** the page needs: one `permission:` line in the front
  matter. The build shows it under the summary, worded the same on every page
  (`You need <top admin role>, or a role that includes permission on <module>.`).
- **What one task needs** (data that must exist, a device that must be online):
  a `> **Important:** Prerequisites:` box at the start of that task.
- **What every task on the page needs**, beyond the permission: one
  `> **Important:** Prerequisites:` box at the end of the overview, before the first
  `##`. On a guide split into sub-pages, put it in each task that needs it
  instead, since a reader may land on a sub-page.

The wording (`Prerequisites:`, who to ask) is in `writing-rules.md`.
Model: `manage-temporary-keys.md`.

### Callouts

The bold label is not printed, so the first words must make sense on their own.

| Callout | Use it for |
| --- | --- |
| `> **Note:** …` | A fact that saves the reader time or a mistake, or a pointer to another guide. Never a side case the screen already shows (see "What the reader needs" in `writing-rules.md`) |
| `> **Important:** …` | Something that blocks the task or changes its result if missed: a prerequisite, a limit, a field that cannot be changed later |
| `> **Warning:** …` | An action that cannot be undone, or one that removes someone's access. Every permanent delete gets one |

Model of a Warning: `look-after-devices.md`, "Decommission a device".

### Download card

When a task starts from a file the app provides (a CSV template), offer the
same file right after the task's `Prerequisites:` box, so the reader can
prepare it before opening the product. List the files on their own, one per line, never
inside a sentence; the build turns the list into cards.

```markdown
- [users_template.csv](files/users_template.csv) - Import many people at once
```

The copies in `products/<product>/user-guide/files/` are read from the code by
`python toolkit/user-guide/export_csv_templates.py products/<product>`, never
retyped. Run it again when a template changes, and add a new template to
`csv_templates:` in `product.yml`.
Model: `add-users.md`, "Import users from a CSV file".

### Branching steps

When the steps differ by a choice, a role, a portal or an app.

```markdown
2. Do one of the following:

   #### Option A: Add a door to an access level
   1. …

   #### Option B: Give a user group an access level
   1. …

3. Click **Save**.
```

- Keep the shared steps in the main numbered list; go back to it once the
  paths meet again.
- Each path gets a `#### Option A: …` heading, or one named for where it
  happens (`#### In Sentritec Pass`, `#### In Sentritec One`). Never an "if …
  otherwise …" sentence.
- Mark the usual path `(Recommended)` only when the product recommends it.

Model: `manage-access-levels.md`, "Change an access level's doors or user groups".

### Troubleshooting

After the task's steps and its Next line, for a problem readers often hit, and
only when the screen does not give the reason and the fix. That is a control
that is missing or greyed out with no message, a fix on another page or with
another person, or a message that does not say what to do. Leave out a field
outlined in red with its message under it, a button that waits for a field in
the same dialog, a control whose tip gives the reason, and an empty list.

```markdown
#### Troubleshooting

**The person did not receive the invitation email**

- **Cause:** The email went to their spam folder, or the address has a typo.
- **Solution:**
  1. Open the person's profile and check **Email**.
  2. Click **Resend invitation**.
```

- Write each problem as a bold line, the way the reader would say it ("I
  can't see the Delete button"), or as the exact error text the screen shows.
- Give the **Cause** before the **Solution**, in one sentence. When the screen
  can show several messages, list them under the Cause, one per line.
- A Solution with more than one action is numbered steps.
- Only list causes the product can produce. A cause comes from the code, the
  same as every step.

Model: `add-users.md`, "Add a user".

### Concept page

A page that explains how things relate, so the guides can stay steps. It has
no tasks and no permission line: short sections, each one or two sentences
and a figure, then where to set each thing.

- **When:** an explanation of how things relate (who can open what, which
  setting wins) runs past about three sentences, or more than one guide needs
  it. A paragraph of "A is a set of B that C…" or "both X and Y must…" is the
  sign.
- **Where:** one per section at most, listed first in it (`order: 0`), titled
  `How <something> works`. Start from `assets/template-concept.md`.
- **Linked from** every guide that needs it, with one sentence or a Note:
  `Not sure who can open a door, or when? See [How door access works](…).`
  The guides do not repeat the explanation.
- **Figures:** one idea per figure, real names from the demo data and the
  product's example person, a short title as the caption, the full
  description in the figure's `aria-label`. How to draw one: `markdown.md`,
  Concept figures.
- A guide with sub-pages also opens with one figure when its parts relate to
  each other (a site holds buildings, a building holds floors, a door sits on
  a floor): the reader sees the whole module before choosing a sub-page. It
  shows how the parts fit, not the steps, and does not repeat a concept page's
  figure; link to the concept page instead.

Model: `how-door-access-works.md`.

### Next

When a task leaves the reader something to do, end the steps with one **Next:**
line, before Troubleshooting. Leave it out when there is nothing to do next.

```markdown
**Next:** give the person a credential. See [Give a user a credential](…).
```

Model: `add-users.md`, "Add a user".

### A fact the screen does not show

Put it where the reader needs it:

- About one control: in the step that uses it.
  **Use:** `Turn on **Overwrite existing users**. It never removes a group.`
- A problem readers run into: a Troubleshooting entry.

Leave out a fact the screen or the steps already show.
