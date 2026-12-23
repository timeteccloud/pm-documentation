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
title: Users and user groups
portal: User Admin Portal
section: Managing people
order: 1
summary: Add people to Sentritec One and organise them into user groups.
---
```

| Key | Required | What it does |
| --- | --- | --- |
| `title` | Yes | The page's heading and its name in the left list |
| `portal` | Yes | The middle crumb above the title. When `product.yml` has `user_guide_lists:`, it also picks the guide's list: the one whose `portal:` matches |
| `section` | Yes | The left list's group. Must be one of `user_guide_sections:` in `product.yml`, or of the `sections:` of the guide's list, or the build stops |
| `summary` | Yes | Starts with a verb: `Add people one at a time, or many at once from a CSV file.` Under the title the build shows it as "Learn how to add people…"; the cards and the hub show it as written. A concept page starts with `Learn` (`Learn who can open which door…`), and the build leaves it as it is |
| `order` | No | The guide's place within its section |
| `permission` | No | The module a reader's role needs, as the role editor spells it (`Doors / Access Levels`). Shown under the summary as `You need <top admin role>, or a role that includes permission on <module>.` For several, write them in bold in quotes: `"**Users** and **Schedules**"` |
| `hatnote` | No | One sentence under the summary for a reader who may be on the wrong page: `Looking to add a door? See [Add a door](add-doors.html#add-a-door).` See "What the reader needs" in `writing-rules.md` |
| `parent` | No | On a sub-page: the slug of the guide it belongs to. It is listed, indented, under that guide in the side menu, and its crumb links back |
| `keywords` | No | Words a reader may type in the search that the title, summary and headings do not use, separated by commas: the reader's own words for the problem (`lost card, stolen card, misplaced card`) and other names for the thing (`badge, access card`). Not shown on the page; only the search reads them. Leave out a word the page already uses |
| `beta` | No | `yes` on a guide for a page the product marks **Beta**. A **Beta** tag shows beside the title and in the left list, and the guide is listed, and published on the public site, before it is checked. Mark each of its sub-pages too |
| `checked` | No | `live` once the guide has been followed in the live app and its shots taken there. When `product.yml` sets `user_guide_list: checked`, only checked guides are in the left list; with `mark`, every guide is, and the others are labelled **Not checked** |

A value that holds a colon followed by a space goes in double quotes
(`summary: "The order to set up: sites, devices …"`); otherwise GitHub cannot
read the front matter and shows an error at the top of the file. The quotes
are not shown on the page.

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
| `[Devices](manage-devices.html#add-a-device)` | A link to another guide (`.html`, not `.md`) |
| `Devices › Add Device` | `›` is styled as a path separator |

- Raw HTML is shown as text, not rendered.
- A small image inside a sentence, such as an icon:
  `Click the ![Settings icon](ui/<guide>/icons/settings.webp) icon.` It is shown
  at the height of the text. A missing file is a build warning.
- No strikethrough (see Not supported) and no reference-style links: write each link in full.

## Steps and results

```markdown
1. Go to **Users › User**, then click **Add User**.
2. In the **Add User** dialog:
   1. Enter the person's **First Name**, **Last Name** and **Email**.
   2. (Optional) In **User Groups**, select each group the person belongs to.

   ![The Add User dialog filled in for Ali Rahman](ui/manage-users-and-user-groups/add-a-user/02-add-user-dialog.webp)

3. Click **Create**.
   *The person cannot open doors until they have a credential.*
```

- Numbered and bulleted lists nest by indentation (three spaces under a number).
  Write every numbered list with numbers (`1.`, `2.`); the page shows a step as
  a numbered circle, a step inside it as a., b., and one level further as i., ii.
- Use a numbered list when the order matters, and bullets when it does not (any
  order, or only the ones the reader needs).
- A main step's first sentence, its action, is shown in bold; anything after
  it is regular.
- **A line that is all italics, right after an action, is the step's result**
  and gets the result style: a smaller sentence in a softer colour.
  Italics inside a sentence are ordinary italics.
- A blank line followed by an indented screenshot or paragraph stays in the
  same step; it does not end the list.
- A list keeps its first number (`3.` starts at 3).

## Screenshots

```markdown
![What the shot shows](ui/<guide>/<task>/NN-what-it-shows.webp)
```

- On its own line only. A missing file is a build warning.
- The alt text is for screen readers: say what the shot shows, with the
  control marked.
- Shown at half its pixel width, its real on-screen size (shots are captured
  at 2x), never stretched.
- Shots on back-to-back lines, with no blank line between them, show side by
  side in the order written, each in its own frame, with an arrow between
  them: for one page that hands over to the next, such as the SSO hand-over to
  the identity provider's sign-in page. Never draw two pages into one file.
- `[Screenshot: what it will show]` on its own line is a placeholder for a shot
  not captured yet. It is a build warning, and never left in a guide that is
  handed over.

How to capture them: `screenshots.md`.

## Concept figures

An `.svg` file placed like a screenshot becomes a concept figure. The builder
puts the SVG into the page itself, so its text uses the guide's font and its
colours follow the product's theme.

```markdown
![Who can open a door](figures/how-door-access-works/who-opens-a-door.svg)
```

- Files go in `products/<product>/user-guide/figures/<guide>/`, named for what
  they show.
- The text in the brackets is the caption: a short title. Leave the brackets
  empty (`![](…)`) when the heading just above already names the figure, as on
  a concept page.
- The `<svg>` takes `class="cf"`, a `viewBox` about 660 wide, `role="img"` and an
  `aria-label` that says in a sentence what the figure shows.
- Draw with the shared classes, never fixed colours, so every product's
  figures take its own colour:

  | Class | For |
  | --- | --- |
  | `group` | A dashed box round members, such as a user group |
  | `box` | A brand-tinted box for the thing in the middle, such as an access level |
  | `person`, `person on` | A person; `on` fills it in the brand colour for the example person |
  | `door`, `knob` | A door |
  | `arrow`, `head` | An arrow and its head (a `<marker>`) |
  | `neutral`, `granted`, `opens` | Bars: grey, green, brand colour |
  | `muted`, `small`, `strong`, `on-brand` | Text: grey, small, bold, white on the brand colour |

- Copy the model's icons rather than drawing new ones:
  `figures/how-door-access-works/` in Sentritec.
- On a phone the figure shrinks to fit, so keep labels short.

## Callouts

```markdown
> **Important:** Prerequisites:
> - The person must already be a user.
```

| Write | Box |
| --- | --- |
| `> **Note:** …` | Theme colour, i icon |
| `> **Important:** …` | Yellow, ! icon |
| `> **Warning:** …` | Red, triangle |

- The bold label is not printed. A `>` line with no label is a Note.
- A callout can hold paragraphs and a list. No callout inside a callout.
- Which one to use: `format-rules.md`, Callouts.

## Troubleshooting

`#### Troubleshooting` (or `###` on a sub-page) and the problems under it show
as a list, set apart by a dashed line. Each problem is written as a bold line
followed by its two bullets:

```markdown
**I can't see the Edit icon**

- **Cause:** Your admin role does not include **Edit** on this page.
- **Solution:** Ask your Full Access Admin to add **Edit** to your role.
```

Each problem is a row with **+** that opens its **Cause** and **Solution**,
shown as small grey labels beside their text (above it on a phone). A Solution
can hold numbered steps. A printed or saved page shows every answer. A link to
the Troubleshooting heading (`#troubleshooting`) lands on the list. The layout
of the entry is in `format-rules.md`.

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
A table is a grid with a light border round every cell and a grey header row.
One too wide for a phone scrolls sideways on its own; the page does not.

## Code blocks

Fenced with three backticks, and skipped by the style gate. It looks like a
code editor: a dark panel, a bar with the language and a **Copy** button that
copies the code. Name the language after the backticks (```` ```json ````,
```` ```bash ````, ```` ```http ````) and the code is coloured; with no language
it is plain, labelled Text. A page with code loads its code font and the
colouring from the web.

## Diagrams

A code block marked `mermaid` is drawn as a diagram (Mermaid 11):

````markdown
```mermaid
flowchart LR
    Pending --> Active --> Inactive
```
````

Use one only where a screenshot cannot show the idea, such as how statuses
follow each other. A page with a diagram loads Mermaid from the web.

- It is drawn in the product's colour (`theme: brand:` in `product.yml`): soft
  tinted boxes with rounded corners, curved arrows, the guides' font.
- It is shown at full size. A left-to-right flow (`flowchart LR`) too wide
  for the screen is redrawn top to bottom, so it fits a laptop and a phone
  without scrolling; one still slightly too wide shrinks to fit (never below
  70%). Only a diagram wider than that scrolls, in its own box.
- Keep box labels short, like a step: `Invitation sent`, not a sentence.

## Maths

Between `$$` signs: inside a sentence (`$$t \le 5$$`), or as a block, with
`$$` on its own line above and below it. Typeset with KaTeX; a page with maths
loads it from the web. A single `$` is an ordinary dollar sign.

## Footnotes

```markdown
The limit is 500 users[^limit].

[^limit]: Per organisation, set by your plan.
```

The note's text goes on its own line anywhere in the guide. The notes are
listed at the end of the page, numbered in the order the text refers to them,
each with a link back. A note never referred to, or a reference with no note,
is a build warning.

## Task lists

```markdown
- [x] Add your sites
- [ ] Add your users
```

A bulleted item that starts with `[ ]` or `[x]` shows a checkbox, ticked for
`[x]`. The reader cannot tick it: it shows what is done or still to do, as in
a first-day setup checklist.

## Comments

- A line that is only `<!-- … -->` is left out of the page: a note to the
  next writer.
- `<!-- guide-style: ok -->` at the end of a line lets one banned word through
  the style gate (see `writing-rules.md`).

## Not supported

Each of these is left out on purpose:

| Not supported | Why |
| --- | --- |
| `#` heading | The `title:` is the page's only top-level heading; a second would break "On this page" and screen readers. The build stops |
| `#####` and smaller | A guide uses three levels: `##` group, `###` task, `####` part. A fifth means the task should be split. The build stops |
| Raw HTML | Shown as text, so every guide looks the same and nothing in a guide can break the page |
| A callout inside a callout | A box in a box is hard to read; write a second callout |
| Strikethrough | A guide describes the product as it is now, never crossed-out old behaviour |
