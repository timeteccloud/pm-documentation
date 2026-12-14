# User guide format rules

**Job:** how every guide is put together: its parts, their order, the heading
levels and a step's shape. **Read:** in full, before any change to a guide.
Wording is in `writing-rules.md`; what to write for a change, and the layout of
each part (task, callout, troubleshooting …), is in `content-types.md`; the
Markdown is in `markdown.md`.

## One guide per side menu page, one section per task

A guide covers one side menu page (Users) and has one section for each task on
it (Add a user), so a reader jumps straight to the task they need. When the
page holds several kinds of thing, the title names them
(`Sites, buildings and floors`) and each gets its own `##` group.

- A guide about one kind of thing is titled with its name, as the screen
  spells it; a guide for one job starts with the verb. No title starts with
  "Manage": in the left list, every page would start the same way.
  **Use:** `Devices` · `Door schedules` · `Add users` · `Unlock doors`
  **Not:** `Manage devices` · `Manage door schedules`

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

Getting started guides and concept pages (`How … works`, see `content-types.md`)
are the exceptions to one guide per page. Each part's
layout is in `content-types.md`.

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
  `In **Email**, enter the person's work email.`
- Optional steps start with `(Optional)`.
