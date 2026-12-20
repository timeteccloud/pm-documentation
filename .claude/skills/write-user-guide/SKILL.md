---
name: write-user-guide
description: Write, edit or proofread a task-based user guide for a product (Sentritec, iNeighbour, …) (help article, how-to, walkthrough) in products/<product>/user-guide/. Use for any user guide work, even a one-word change.
---

# Writing a user guide

A user guide covers one side menu page of the product (such as Users) and
tells the reader how to do each task on it. An SRS says what the system must
do; a guide says what to click. Both describe the same screens, so a guide
never contradicts the SRS or the code.

This skill is shared by every product. A product adds only its own values:
names, the top admin role, the example person, extra banned words
(`products/<product>/house-style/user-guide.md`), and its sources, owner,
sections and theme colour (`products/<product>/product.yml`).

**What wins when they disagree:** the product's house style, then
`writing-rules.md`, then `format-rules.md`, then an existing guide of the same
kind, then `assets/template.md`.

## Which product

Every task is for one product under `products/`. If the task does not name it,
ask. Before anything else, read `products/<product>/product.yml`: `sources:`
names the product's source repos (read only, cloned next to this repo) and
`owner:` names the person who settles open questions.

For several guides at once, a long first draft or an update, hand the work to
the `doc-writer` agent; for a proofread, to `doc-proofreader`.

## The five principles

1. **Every step has a source.** Every label, menu path, field and result comes
   from the product's code: the repos under `documents: user-guide:` in its
   `product.yml`, on the branch under `branches:`, or its prototype while it has
   no live code. A feature that is not built has no guide.
2. **One guide per side menu page, one section per task**, so a reader can jump
   straight to the task they need.
3. **One action per step.** The control's label, letter for letter, in bold;
   the result on its own line after it. A dialog is one step, its fields sub-steps.
4. **Write for the reader, not the developer.** Second person, present tense,
   the short common word, no internal terms.
5. **One name per thing**, spelled as the screen spells it.

**The final check is a reading:** could someone who has never seen the product
jump to any task and follow it from the first step to the end without asking anyone?

## Workflow

Follow it in this conversation, so the owner can correct the wording as it goes.

| Step | Do | Read first |
| --- | --- | --- |
| 0 | Before any change, even one word | `references/writing-rules.md`, `references/format-rules.md`, the product's `house-style/user-guide.md` — in full |
| 1 | **Name the page, its tasks, the portal and the reader's role.** Unclear? Ask the owner before drafting | |
| 2 | **Read the code.** Check out and pull the branches in `product.yml`; find the route and components (where to look is in the house style). Write down, as the code spells them: the menu path, every control the reader touches, required fields and defaults, each action's result, and who cannot do the task | |
| 3 | **Check the SRS** in `products/<product>/srs/`, if the module has one, and use its names. Where it and the code disagree, the code wins for the screen; tell the owner, do not fix the SRS | |
| 4 | **Draft** `products/<product>/user-guide/src/<slug>.md` (slug: the title in kebab case; it stays the same when the title changes later). What to write for the change is in `content-types.md`: a new page starts from `assets/template.md`; a new task is a section in the page's existing guide | `references/content-types.md`, `references/format-rules.md`, `references/markdown.md` |
| 5 | **Capture screenshots** from the running product. Never mock a screen up | `references/screenshots.md` |
| 6 | **Build:** `python products/<product>/user-guide/build_guides.py <slug>`. Fix every style error by rewording, never by changing the gate; clear every warning | |
| 7 | **Add a new guide to `products/<product>/index.html`**: `folder: 'user-guide'`, `category` = its `section`, `file`, `label`, `description`, `draft: true`, in the same order as the guide list. The owner removes `draft` when confirming it | |
| 8 | **Check, then hand over** (below) | |

## Before you hand over

Read the built page as someone who has never seen the product:

- Each step has one action, starts with the verb, and bolds the label exactly as
  the screen spells it. A dialog's fields are sub-steps under one step.
- Each step whose result is not obvious has the result on its own line after it; no
  result only repeats the label just clicked.
- Every permanent delete or loss of access has a **Warning:** callout.
- No `it`, `this` or `they` that could point at two things.
- Every link to another task points at a heading that exists, and every task
  starts from the side menu.

Then reply with the guide's path and hub entry, the screenshots captured,
**differences found** between the SRS and the code, and **open questions** for
the owner: anything the code could not answer.

A correction from the owner is a lesson: "Updating these rules" in
`references/writing-rules.md` says where it goes.

## Files

| File | Job |
| --- | --- |
| `references/writing-rules.md` | How a guide is worded; the shared banned words |
| `references/format-rules.md` | How every guide is put together: parts and the layout of each, headings, a step |
| `references/markdown.md` | The Markdown the builder reads |
| `references/content-types.md` | What to write for each kind of change, and what else it reaches |
| `references/screenshots.md` | Which shots, and how to capture and name them |
| `references/proofread.md` | How to proofread a written guide, and the shape of the findings |
| `assets/template.md` | The guide a new page starts from |
| `assets/template-concept.md` | The concept page (`How … works`) a section's explanation starts from |
| `assets/template-preview.html` | What `template.md` looks like built. Rebuild it with `python toolkit/user-guide/build_template_preview.py` after changing the template, the builder or the look |
| `assets/house-style.example.md` | The house style a new product starts from |
| `assets/capture_guide_ui.py` | Captures a guide's screenshots from the prototype's build, while a product has no live app. Copied into `products/<product>/user-guide/` |
