# Content types

**Job:** say what to write when the product changes, and give the layout of
each kind of content a guide is built from. **Read:** before drafting
(workflow step 4), and whenever the product changes. How every guide is put
together is in `format-rules.md`; the Markdown is in `markdown.md`.

Find the change in the table, write the content type it names, then work
through **Then check**: those are the other places the same change reaches.
An existing guide with the same content type is a better model than the
layouts below; each layout names one.

## What to write for each change

### Something new

| The change | Content type | Where | Then check |
| --- | --- | --- | --- |
| A new side menu page is built | [Guide](#guide) | `src/<slug>.md` | Its section in `product.yml`, the hub entry, Getting started links |
| A new task on a page that has a guide | [Task](#task) | Under the right `##` group in that page's guide | The `summary:` line, the overview sentence, the shot list |
| A topic a new admin needs before any one page | [Getting started guide](#getting-started-guide) | The Getting started section | The first-setup guide's order |
| A task now starts from a file (a CSV template) | [Download card](#download-card) | Right after that task's `Prerequisites:` box | `csv_templates:` in `product.yml`, then run the export |

### Something changed

| The change | Content type | Where | Then check |
| --- | --- | --- | --- |
| A task's steps changed: a new field, a new step, a new order | Edit the [task](#task)'s steps | That task | "see step N" text |
| A label renamed: a button, menu item, field or tab | Edit every mention | Every guide that names it | Alt text, the shot list's `mark` and `CLICK_TEXT`, screenshots to retake, the SRS (report it; do not edit it). Open question 1 |
| A guide's task groups have become separate jobs a reader comes for one at a time | Split it into sub-pages | `format-rules.md`, A guide split into sub-pages | Every link to its tasks (the split tool rewrites them), the hub |
| A page moved in the side menu | Edit the path | The first step of every task on it | `section:`, the hub's `category` |
| A new prerequisite: a permission, a limit, data that must exist first | [What the reader needs](#what-the-reader-needs) | The guide's, or the task's Important callout | Every task it applies to |
| An action now cannot be undone, or removes someone's access | [Warning](#callouts) | Before the step | |
| The steps now differ by a choice, a role or a portal | [Branching steps](#branching-steps) | Inside the task | |
| The same task now exists in the mobile app too | [Branching steps](#branching-steps), one path per app | Inside the task | Mobile screenshots |
| A new error message, or a problem readers keep hitting | [Troubleshooting](#troubleshooting) | That task | |
| What the reader must do after the task | A [Next](#next) line | That task | One line |
| A surprise or a limit the screen does not show | [A fact the screen does not show](#a-fact-the-screen-does-not-show) | That task | |
| An explanation of how things relate (who can open what, which setting wins) runs past about three sentences | [Concept page](#concept-page) | First in the section | Replace the explanation in each guide with a one-line link |

### Something removed

| The change | Content type | Where | Then check |
| --- | --- | --- | --- |
| A task or a control removed | Delete the [task](#task) or its steps | The guide | Links to its anchor from other guides, its shots and their files |
| A whole page removed | Delete the [guide](#guide) | `src/` and the hub | Getting started links |

### Nothing to write

| The change | Why |
| --- | --- |
| Not built yet, or behind a flag | A guide describes only what is built. Never "coming soon" |
| Nothing the reader sees changes (a refactor, a speed-up) | The guide is still true |

### Open questions for the owner

1. **A renamed control:** also keep the old name findable, in the step
   that uses it ("**Add User** was called **New User** before <month year>")? Until the
   owner decides, change the name and add nothing.
2. **What's new:** a list of guide changes for readers? Until the owner
   decides, there is none.

## Guide

One per side menu page. Start from `assets/template.md`; the parts and their
order are in `format-rules.md`.
Model: `products/sentritec/user-guide/src/add-users.md`.

## Task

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

## Getting started guide

For a topic a new admin needs before any one page: signing in, finding the way
round, the first-day setup order, their own profile. It has one goal and plain
`##` sections instead of tasks, and its screenshots go in `ui/<guide>/`.

It never repeats a page's task: it says what the step is for in a sentence and
links the page's guide
(`[Users and user groups](manage-users-and-user-groups.html#add-a-user)`).
A page with no guide yet is named without a link.
Model: `sign-in-to-sentritec-one.md`.

## What the reader needs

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

## Callouts

The bold label is not printed, so the first words must make sense on their own.

| Callout | Use it for |
| --- | --- |
| `> **Note:** …` | A fact that saves the reader time or a mistake, or a pointer to another guide |
| `> **Important:** …` | Something that blocks the task or changes its result if missed: a prerequisite, a limit, a field that cannot be changed later |
| `> **Warning:** …` | An action that cannot be undone, or one that removes someone's access. Every permanent delete gets one |

Model of a Warning: `look-after-devices.md`, "Decommission a device".

## Download card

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

## Branching steps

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

## Troubleshooting

After the task's steps and its Next line, for a problem readers often hit.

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

## Concept page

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

## Next

When a task leaves the reader something to do, end the steps with one **Next:**
line, before Troubleshooting. Leave it out when there is nothing to do next.

```markdown
**Next:** give the person a credential. See [Give a user a credential](…).
```

Model: `add-users.md`, "Add a user".

## A fact the screen does not show

Put it where the reader needs it:

- About one control: in the step that uses it.
  **Use:** `Turn on **Overwrite existing users**. It never removes a group.`
- A problem readers run into: a Troubleshooting entry.

Leave out a fact the screen or the steps already show.
