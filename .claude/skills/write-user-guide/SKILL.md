---
name: write-user-guide
description: Write, edit or proofread a task-based user guide for a product (Sentritec, iNeighbour, …) (help article, how-to, walkthrough) in products/<product>/user-guide/. Use for any user guide work, even a one-word change.
---

# Writing a user guide

A user guide covers one module (one page of the product, such as Users) and
tells the reader how to do each task on it. An SRS says what the system must
do; a guide says what to click. Both describe the same screens, so a guide
never contradicts the SRS or the prototype.

These rules are shared by every product. Each product adds its own values —
product names, the top admin role, the example person, its guide sections and
extra banned words — in `products/<product>/house-style/user-guide.md`. Its sources,
owner, sections, theme colour and CSV templates are in
`products/<product>/product.yml`.

| File in this skill | What it is |
| --- | --- |
| `references/style-guide.md` | The shared writing rules: voice, verbs, UI names, the banned words every product's style gate enforces. |
| `assets/guide-template.md` | The guide to copy for a new module. |
| `assets/template-how-to.md` | Layouts for a task that branches, and for troubleshooting. |
| `assets/house-style.example.md` | The starter house style for a new product. |

## Which product

Every task is for one product under `products/`. If the task does not name it,
ask. Before anything else, read `products/<product>/product.yml`: `sources:`
names the product's source repos (read only, cloned next to this repo) and
`owner:` names the person who settles open questions. Below, `<product>` is
that folder name, and a path such as `frontend/src/…` is inside the product's
prototype repo (`sources.prototype`), not inside this repo.

For drafting several guides at once, or a long first draft, hand the work to
the `guide-writer` agent instead.

## Before you write a single word

Read, in full — before a new guide, before an edit, and before a one-word fix:

- `references/style-guide.md` and `assets/template-how-to.md` in this skill
- the product's `house-style/user-guide.md` and `product.yml`

They are the only copy of the rules. Follow the workflow below in this
conversation, so the owner can correct the wording as it goes.

The rules come down to five principles:

1. **Every step has a source.** The product's code is the source for every
   label, menu path, field and result: the repos named under
   `documents: user-guide:` in its `product.yml` (the live app, on the branch
   named under `branches:`), or its prototype while it has no live code. The
   product's `house-style/user-guide.md` says where in those repos to look. A guide
   describes only what is built. If a feature is not built, there is no guide
   for it yet.
2. **One guide per module, one section per task.** The guide's title names the
   module's job (`Manage users and user groups`). Each task (`Add a user`) is its
   own section with its own steps, so a reader can jump straight to it.
3. **One action per step.** The step names the control letter for letter, in
   bold. The result goes after the action, in italics.
4. **Write for the reader, not the developer.** Second person, present tense,
   the short common word. No internal terms (`payload`, `endpoint`, `modal`,
   `state`, `FR-03`).
5. **One name per thing.** The same UI word everywhere, spelled as the screen
   spells it; the product names exactly as the product's `house-style/user-guide.md` spells
   them.

**The final check is a reading:** could someone who has never seen the product
jump to any task and follow it from the first step to the end without asking anyone?

## Workflow

1. **Name the module, its tasks and the reader.** One module (`Users`), the
   tasks on it (`Add a user`, `Edit a user` …), one portal, one role (`an admin
   whose role allows Users`). If the request is unclear about either, ask the
   product's owner (`owner:` in its `product.yml`) before drafting.
2. **Read the code.** Check out and pull the branch named in `product.yml`,
   then find the route and component in the user guide sources (see the
   product's `house-style/user-guide.md`). Write down, exactly as the code spells them:
   - the side menu path to the page
   - every button, tab, field and menu item the reader touches
   - which fields are required, and what the defaults are
   - the result of each action: the dialog that opens, the toast text, the row
     that appears, the status that changes
   - who cannot do the task (the permission that hides or disables the control)
3. **Check the SRS.** If the module has an SRS in `products/<product>/srs/`, read
   its FRs for the task. Use the same names. Where the SRS and the code
   disagree, the code wins for what the screen shows — tell the owner about the
   difference; do not fix the SRS from here.
4. **Draft** `products/<product>/user-guide/src/<slug>.md` from
   `assets/guide-template.md` in this skill. Follow the structure below. Use
   `assets/template-how-to.md` when the task branches or needs a troubleshooting section.
5. **Capture screenshots.** Add the shots to the guide's shot list,
   `user-guide/shots/<guide>.py`, and run the capture (see "Screenshots").
   Never mock a screen up.
6. **Build.** `python products/<product>/user-guide/build_guides.py <slug>`. The
   style gate refuses to write the page while a banned word is in the guide.
7. **Add the guide to `products/<product>/index.html`** with
   `folder: 'user-guide'`, `category` set to the guide's `section` (e.g.
   `'Getting started'`) and `draft: true`, in the same order as the guide list.
   The owner removes `draft` when confirming it.
8. **Hand over** with a list of anything you could not confirm from the code.

## Guide structure

One guide per module. Front matter, then:

```markdown
---
title: Manage users and user groups
portal: User Admin Portal
section: Managing people
order: 1
summary: One sentence: what the reader can do with this module.
---

Overview: one or two sentences. What the module is for.

## Before you begin
- what every task needs: role or permission, how to reach the page

## Add users                       <- a group of related tasks (h2)

### Add a user                     <- one task (h3)
One sentence: when and why.
> **Important:** Before you begin:      (only what this task adds)
> - …
1. Numbered steps, one action each.
#### Good to know                  <- optional, at most five bullets
#### Troubleshooting               <- optional; each problem as a bold line,
**I click Create and the dialog stays open**     then Cause and Solution
- **Cause:** …
- **Solution:** …

### Import users from a CSV file
…
```

- **h2** groups tasks by what the reader is doing (`Add users`, `Look after
  users`, `Manage user groups`), in the order a new admin needs them.
- **h3** is one task, named as a verb phrase. "On this page" lists h2 and h3,
  so every task is one click away.
- **h4** (`Good to know`, `Troubleshooting`, `Option A: …`) stays inside the
  task and out of "On this page".
- Start every task from the side menu, even though earlier tasks did too: a
  reader who jumps to a task has not read the ones above it.
- Link another task on the same page with its heading's anchor:
  `[Find a user](#find-a-user)`.
- No "What's next": the next task is already on the page.

`section` places the guide in the left list. It is one of the product's
sections, listed in `user_guide_sections:` in its `product.yml` and described
in its `house-style/user-guide.md` — grouped by what the reader is trying to do, not by
the module's name. A new section goes in both places.

`order` sets the guide's place within its section.

**Getting started is the exception to one guide per module.** Its guides cover
a topic a new admin needs before any one module: signing in, finding the way
round, the first-day setup order, their own profile. Each is one goal with
plain `## Steps` sections. A Getting started guide never repeats a module's
task: it says what the step is for in a sentence and links the module guide
(`[Manage users and user groups](manage-users-and-user-groups.html#add-a-user)`).
A module with no guide yet is named without a link.

## Writing a step

- Start with the verb. `Click **Add user**.` — not `You can now click on Add user.`
- Bold the exact label, letter for letter, including its capitals.
- Menu paths use `›`: `In the side menu, click **Settings › Admins & Roles**.`
- The result goes at the end of the step, in italics, on its own line:

  ```markdown
  3. Click **Add user**.
     *The Add user dialog opens.*
  ```

- A field step names the field and what to enter:
  `In **Email**, enter the person's work email.`
- Required fields are named as required: `**Name** and **Email** are required.`
  The form marks a missing required field with a red border, so the guide says
  that — never an error message the screen does not show.

## Screenshots

Screenshots come from the running product, never a mock-up: the test
environment named under `screenshots: live:` in `product.yml`, or the
prototype's build while the product has none.

```
cd frontend && npx vite build              # in the prototype repo, once or after a UI change
python products/<product>/user-guide/capture_guide_ui.py <guide> [<task>]
```

One shot list per guide: `user-guide/shots/<guide>.py`, with one key per task
(the task's heading, such as `add-a-user`). Helpers the lists share, such as
steps that fill a dialog, are in `shots/_helpers.py`. The shot fields (`route`,
`crop`, `mark`, `steps` …) are listed at the top of the shared engine,
`toolkit/screenshots/capture.py`.

Files go in `user-guide/ui/<guide>/<task>/`, named `NN-what-it-shows.webp`
where NN is the step number. A Getting started guide has no tasks: its list has
one key, named after the guide, and its files go in `ui/<guide>/`. Use `mark` to
draw the red box around the control the step names.

In the guide: `![The Add User button, top right of the Users list](ui/manage-users-and-user-groups/add-a-user/03-add-user-button.webp)`.
The alt text says what the shot shows.

**Every task has at least one screenshot.** Readers want to see the screen
they are looking for. Each task (each h3 in a module guide, each section in a
Getting started guide) shows:

- the main dialog or page the task works in, once, and
- the control the reader must find, marked with the red box, when it is small
  or hidden (an icon, a row menu, a control inside a menu).

Still leave out, because they add upkeep without helping:

- confirmation dialogs (the step already quotes their title and button)
- a second shot of the same dialog or page in the same task
- results the step already describes in italics, unless the result is a
  screen the reader has not seen yet

Every screenshot must be recaptured when the screen changes, so keep to what
the reader needs. Delete a shot's `SHOTS` entry and its file when the guide
stops using it.

A prototype whose `frontend/node_modules` is a Windows install is built from
Windows, not WSL.

## Templates and other files

When a task starts from a file the app provides (a CSV template), offer the
same file under that task's "Before you begin", so the reader can prepare it
before opening the product. Never put the link inside a sentence: list the
files on their own, one per line, and the build turns the list into download
cards:

```markdown
- [users_template.csv](files/users_template.csv) - Import many people at once
```

The copies live in `products/<product>/user-guide/files/` and are read from the
code (the repo each entry names) by
`python toolkit/user-guide/export_csv_templates.py products/<product>`, never
retyped. Run it again when a template changes, and add any new template to
`csv_templates:` in the product's `product.yml`.

## Callouts

Three kinds. Each shows as a coloured box with an icon; the bold label is
not printed, so the first words must make sense on their own.

- `> **Note:** …` (theme colour, i icon) — a fact that saves the reader time or
  a mistake, or a pointer to another guide.
- `> **Important:** …` (yellow, ! icon) — something that blocks the task or
  changes its result if missed: a prerequisite, a limit, a field that cannot
  be changed later.
- `> **Warning:** …` (red, triangle) — an action that cannot be undone, or one
  that removes someone's access. Every permanent delete gets one.

## Updating these rules

When a product's owner corrects a guide's wording, the correction is a lesson.
If it holds for any product, add it to `references/style-guide.md` in this skill
as an example under the rule it belongs to (a new rule only when no existing
rule covers it; at most three examples per rule). If it is about that
product's own names or values, add it to the product's `house-style/user-guide.md`. Then
apply it to every draft guide it affects, not only the one being corrected.
