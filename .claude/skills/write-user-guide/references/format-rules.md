# User guide format rules

**Job:** how a guide is put together: its parts, their order, a step's shape,
callouts and files to download. **Read:** in full, before any change to a
guide. Wording is in `writing-rules.md`; the Markdown that renders each part is
in `markdown.md`.

## One guide per module, one section per task

A module guide covers one page of the product (Users) and has one section for
each task on it (Add a user). A reader jumps straight to the task they need.

```markdown
---
front matter (see markdown.md)
---

Overview: one or two sentences. What the module is for.

## Before you begin
- what every task needs: role or permission

## Add users                       <- a group of related tasks (h2)

### Add a user                     <- one task (h3)
One sentence: when and why.
> **Important:** Before you begin:      (only what this task adds)
> - …
1. Numbered steps, one action each.
#### Troubleshooting               <- optional; problems the reader often hits
#### Good to know                  <- optional, at most five bullets

### Import users from a CSV file
…
```

- **h2** groups tasks by what the reader is doing (`Add users`, `Look after
  users`, `Manage user groups`), in the order a new admin needs them.
- **h3** is one task, named as a verb phrase. "On this page" lists h2 and h3,
  so every task is one click away.
- **h4** (`Troubleshooting`, `Good to know`, `Option A: …`) stays inside the
  task and out of "On this page". Troubleshooting comes before Good to know.
- Start every task from the side menu, even though earlier tasks did too: a
  reader who jumps to a task has not read the ones above it.
- Link another task on the same page with its heading's anchor:
  `[Find a user](#find-a-user)`.
- No "What's next": the next task is already on the page.
- To add a task to a module that already has a guide, add a section to that
  guide, never a new guide.

Branching steps and troubleshooting have their own layouts: `shapes.md`.

## Where a guide sits

- `section` places the guide in the left list. It is one of the product's
  sections, listed in `user_guide_sections:` in its `product.yml` and described
  in its `house-style/user-guide.md`, grouped by what the reader is trying to
  do, not by the module's name. A new section goes in both places.
- `order` sets the guide's place within its section.

## Getting started guides

The exception to one guide per module. A Getting started guide covers a topic a
new admin needs before any one module: signing in, finding the way round, the
first-day setup order, their own profile. Each is one goal with plain `##`
sections.

A Getting started guide never repeats a module's task: it says what the step is
for in a sentence and links the module guide
(`[Manage users and user groups](manage-users-and-user-groups.html#add-a-user)`).
A module with no guide yet is named without a link.

## A step

```markdown
3. Click **Users › Add User**.
   *The Add user dialog opens.*
```

- One action per step, starting with the verb.
- The first step of a task is the side menu item or its path:
  `Click **Devices › Add Device**.` (The path already starts at the side menu,
  so "In the side menu" is not written.)
- The result goes on its own line after the action, in italics: what opens,
  appears or changes.
- A field step names the field and what to enter:
  `In **Email**, enter the person's work email.`
- Required fields are named as required: `**Name** and **Email** are required.`
  The form marks a missing required field with a red border, so the guide says
  that, never an error message the screen does not show.
- Optional steps start with `(Optional)`.

## Callouts

Three kinds. The bold label is not printed, so the first words must make sense
on their own.

| Callout | Use it for |
| --- | --- |
| `> **Note:** …` | A fact that saves the reader time or a mistake, or a pointer to another guide |
| `> **Important:** …` | Something that blocks the task or changes its result if missed: a prerequisite, a limit, a field that cannot be changed later |
| `> **Warning:** …` | An action that cannot be undone, or one that removes someone's access. Every permanent delete gets one |

## Files to download

When a task starts from a file the app provides (a CSV template), offer the
same file under that task's "Before you begin", so the reader can prepare it
before opening the product. List the files on their own, one per line; the
build turns the list into download cards (see `markdown.md`). Never put the
link inside a sentence.

The copies live in `products/<product>/user-guide/files/` and are read from the
code by `python toolkit/user-guide/export_csv_templates.py products/<product>`,
never retyped. Run it again when a template changes, and add any new template
to `csv_templates:` in the product's `product.yml`.
