# Markdown the guide builder reads

**Job:** list exactly what `toolkit/user-guide/build_guides.py` turns into a
page, so a guide uses only what renders. **Read:** before drafting (workflow
step 4), and whenever a build warns or a page looks wrong.

The builder reads a small subset of Markdown and gives some of it a meaning of
its own (a result line, download cards, callouts). Anything not listed here is
not supported: it shows as plain text or breaks the layout.

## Front matter

Every guide starts with it. The build stops if a required key is missing.

```markdown
---
title: Manage users and user groups
portal: User Admin Portal
section: Managing people
order: 1
summary: One sentence: what the reader can do with this module.
---
```

| Key | Required | What it does |
| --- | --- | --- |
| `title` | Yes | The page's heading and its name in the left list |
| `portal` | Yes | The middle crumb above the title |
| `section` | Yes | The left list's group. Must be one of `user_guide_sections:` in `product.yml`, or the build stops |
| `summary` | Yes | The grey line under the title, and the page's search description |
| `order` | No | The guide's place within its section |

## Headings

| Write | Becomes | In "On this page" |
| --- | --- | --- |
| `## Add users` | A group of tasks | Yes |
| `### Add a user` | One task | Yes |
| `#### Troubleshooting` | A part of a task | No |

- The title is the page's only h1; never write `#`. A line starting with `#`
  that is not `##` to `####` stops the build.
- Each heading gets an anchor: lowercase, every run of other characters
  becomes `-` (`View a device's details` → `#view-a-device-s-details`). A
  repeated heading gets `-2`, `-3` … (`#troubleshooting-2`).

## Text

| Write | Becomes |
| --- | --- |
| `**Add User**` | Bold: a UI label |
| `*The dialog opens.*` | Italic |
| `` `SNTC-CR-100310` `` | Code: a value the reader types or sees |
| `[Find a user](#find-a-user)` | A link to a task on this page |
| `[Manage devices](manage-devices.html#add-a-device)` | A link to another guide (`.html`, not `.md`) |
| `Devices › Add Device` | `›` is styled as a path separator |

- Raw HTML is shown as text, not rendered.
- No strikethrough, footnotes, reference-style links or inline images.

## Steps and results

```markdown
1. Click **Users › Add User**.
   *The Add user dialog opens.*

   ![The Add user dialog, with Name and Email filled in](ui/manage-users-and-user-groups/add-a-user/02-add-user-dialog.webp)

2. In **Name**, enter the person's full name.
```

- Numbered and bulleted lists nest by indentation (three spaces under a number).
- **A line that is all italics, right after an action, is the step's result**
  and gets the result style. Italics inside a sentence are ordinary italics.
- A blank line followed by an indented screenshot or paragraph stays in the
  same step; it does not end the list.
- A list keeps its first number (`3.` starts at 3).

## Screenshots

```markdown
![What the shot shows](ui/<guide>/<task>/NN-what-it-shows.webp)
```

- On its own line only. A missing file is a build warning.
- The alt text is also printed under the shot as its caption, so write it as
  a caption: what the shot shows, with the control marked.
- Shown at half its pixel width, its real on-screen size (shots are captured
  at 2x), never stretched.
- `[Screenshot: what it will show]` on its own line is a placeholder for a shot
  not captured yet. It is a build warning, and never left in a guide that is
  handed over.

How to capture them: `screenshots.md`.

## Callouts

```markdown
> **Important:** Before you begin:
> - The person must already be a user.
```

| Write | Box |
| --- | --- |
| `> **Note:** …` | Theme colour, i icon |
| `> **Important:** …` | Yellow, ! icon |
| `> **Warning:** …` | Red, triangle |

- The bold label is not printed. A `>` line with no label is a Note.
- A callout can hold paragraphs and a list. No callout inside a callout.
- Which one to use: `content-types.md`.

## Download cards

A bulleted list of nothing but links into `files/` becomes download cards:

```markdown
- [users_template.csv](files/users_template.csv) - Import many people at once
```

The text after ` - ` is the card's second line. A `.csv` link anywhere else
downloads too, but shows as a plain link.

## Tables

Pipe tables with a header row and a `| --- |` line. Text formatting works
inside cells. No merged cells.

## Code blocks

Fenced with three backticks. Shown as code, and skipped by the style gate.

## Comments

- A line that is only `<!-- … -->` is left out of the page: a note to the
  next writer.
- `<!-- guide-style: ok -->` at the end of a line lets one banned word through
  the style gate (see `writing-rules.md`).

## Not supported

`#` and `#####` headings, raw HTML, Mermaid diagrams, maths, strikethrough,
footnotes, task lists (`- [ ]`), a callout inside a callout, an image inside a
sentence.
