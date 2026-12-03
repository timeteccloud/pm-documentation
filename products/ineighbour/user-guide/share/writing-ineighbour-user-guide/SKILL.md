---
name: writing-ineighbour-user-guide
description: Write, extend or proofread a task-based user guide for the i-Neighbour 2.0 resident app, from a PDF or Word guide, a training deck, screenshots or notes — numbered steps with the exact screen labels, screenshots, built from Markdown into an HTML page with a shared home page. Use when asked to write, convert, add, edit or proofread an i-Neighbour user guide, help article, how-to or walkthrough, even a one-word change.
---

# Writing an i-Neighbour user guide

A user guide tells a resident how to do one job in the i-Neighbour 2.0 app, such
as booking key collection or inviting a visitor. Each guide is one Markdown file.
`build_guides.py` turns every guide into an HTML page, and builds `index.html`,
the home page that lists them all.

## Before you write a single word

Read `references/style-guide.md` in full — before a new guide, before an edit,
and before a one-word fix. It is the only copy of the wording rules. Then read
`examples/book-key-collection.md`: it is a finished guide in the house format.

The rules come down to five principles:

1. **Every step has a source.** Labels, paths and results come from what you were
   given: the app, its screenshots, its source code, or an existing PDF or Word
   guide. Where a document's text and its screenshot disagree, the screenshot
   wins. Never invent
   a label, a result or a feature.
2. **One guide per job, one section per task.** The title names the job
   (`Invite visitors`). Each task (`Invite a visitor`) is its own section, so a
   reader can jump straight to it.
3. **One action per step.** The step names the control letter for letter, in
   bold. The result goes after the action, in italics.
4. **Write for a resident, not a developer.** Second person, present tense, the
   short common word, no internal terms.
5. **One name per thing.** The same word everywhere, spelled as the screen
   spells it. The product is **i-Neighbour**.

**The final check is a reading:** could a resident who has never used the app
jump to any task and follow it to the end without asking anyone?

## The guide folder

All guides live in one folder:

```
<guides folder>/
  build_guides.py              <- copied from scripts/ in this skill
  references/style-guide.md    <- copied from references/ in this skill
  src/<slug>.md                <- one file per guide; you write these
  ui/<slug>/NN-what.webp       <- the guide's screenshots
  index.html, <slug>.html      <- built; never edit by hand
```

If the folder does not exist yet, create it and copy those two files in. If it
does, add to it: every guide in `src/` appears on every page's left list and on
the home page, so a new guide joins the existing set.

**Where it goes.** Use the folder the person names. If they name none, look for
an existing guide folder (one with `build_guides.py` and `src/`) near the
skill folder or the current folder, and add to it. If there is none, create
`i-neighbour-guides/` in the current working folder. If you were only pointed
at this skill folder, not working in a project, create it in the folder that
holds this skill folder (its parent) instead. Never create it inside a
`.claude/` folder. Say where it is when you hand over. Never write guides inside the skill folder itself.

## When the request comes with nothing

If someone asks for a guide but gives no source and no feature ("write a user
guide", "I want to make a guide"), do not guess. Ask two things in one short,
friendly message, then wait:

1. **Which feature or guide?** For example Facility Booking, or an existing
   guide such as Invite visitors. List the guides in `src/` if they want to
   update one.
2. **What do you have?** Offer these four choices.
   - **In Claude Code,** ask with the `AskUserQuestion` tool, so the choices
     appear as clickable options in the chat box. Put both questions in one call:
     question 1 with up to four example features or guides, question 2 with the
     four choices below. The tool adds "Other" by itself, where they can type
     something else, such as "the app's source code".
   - **Anywhere else,** show this table and ask them to reply with the number:

   | # | Choice | What to send next |
   | --- | --- | --- |
   | 1 | 📄 A PDF or Word how-to | Attach it. |
   | 2 | 📸 Screenshots from the app | Attach them in order, with one line each saying what you tapped. |
   | 3 | ✏️ Update an existing guide | Name the guide, say what changed, and attach the new screen. |
   | 4 | 🤷 Nothing yet | I'll explain how to take the screenshots. |

   Below the table, add: "Have the app's source code instead? Tell me where it is."
   For the source code, see "When you have the source code"; for nothing yet,
   explain how to take screenshots (see "When there is no PDF or Word guide").

When they answer, carry on with the matching section of this skill.

## When there is no PDF or Word guide

The app itself is then the source, and the person asking is the one who can
use it. Never fill a gap from what the app probably does.

**Ask for (needed).** If any of these is missing, ask for all the missing ones
in one message, and wait for the answer before drafting:

1. **Screenshots, in order.** Do the task once on a phone, from the home screen to
   the last message, and take a screenshot at every new screen or pop-up.
   Number them in the order taken (1, 2, 3 …).
2. **What you tapped on each one.** One line per screenshot, for example
   "1 – tapped [button name] on the home screen", "2 – entered [field], tapped [button name]".
   A screen recording does not replace this: describe what happens in it the same way.
3. **Who does this task.** Any resident, the unit owner only, tenants?

**Ask about (if they apply).** These never hold up the draft. When the needed
items are there, write the guide from what you have, and put these questions
in the hand-over:

- Limits: how many, how large, how long (files, items, slots, deadlines).
- Payment: a fee or deposit, and the payment screens it opens.
- What depends on the management's or developer's settings, and what the
  reader sees when it is turned off.
- What happens next: an approval, a notification, a status the reader should watch.
- Cancelling or undoing: whether the reader can, and any deadline.
- Any message or error the reader might see, and what to do about it.

**What does not work as a source:**

- A link to the app or the web portal. You cannot log in, and the page behind
  the login is not what the reader sees.
- A description from memory with no screenshots at all. The labels must be
  copied from the screen, letter for letter. Screenshots for most steps, with a
  description of the few you could not capture, is fine.

If the person cannot get a screenshot for a step yet, write the step from their
description and put a placeholder line where the image goes:

```markdown
   [Screenshot: what the screen shows, with the control marked]
```

The build shows it as a red dashed box and warns about it, so it is not
forgotten. List every placeholder when you hand over.

## When you have the source code

The app's code is the most exact source for what the app does. Use it with
screenshots: the code gives the facts, and the screenshots show the reader what
to look for. Work in Claude Code with the repository open, or from a zip of the
relevant folders.

**Which source wins**

| For | Use | Over |
| --- | --- | --- |
| Labels, messages, required fields, limits, who sees what | the code | a PDF, a deck or notes |
| What the reader sees on screen | a screenshot of the released app | the code, when the two differ |

When the code and a released screenshot disagree, the app may not be updated
yet, or the code may not be released yet. Write what the released app shows,
and list the difference when you hand over.

**What to read**

1. **The screen.** Find the screen or page for the feature: in the router or
   navigation file, or by searching for its title. Follow it from the home
   screen, and write down the path the reader takes.
2. **The labels.** Copy every label from the language file, not from a variable
   name. Search for the English text file: for example `en.json`, `app_en.arb`,
   `strings.xml` or `Localizable.strings`. A label hard-coded in the screen counts too.
3. **The fields.** For each field, note whether it is required, its limits
   (characters, files, file size, number of items) and its default value. Read
   the validation, not only the layout.
4. **The results.** For each button, note what happens next: the screen it
   opens, the pop-up, the success or error message, the status that changes.
5. **Who and when.** Note any condition that hides or disables a control: the
   reader's role (owner, tenant), the unit's occupancy status, or a setting the
   management or developer turns on. Write it as the reader experiences it:
   "This option shows only if your developer turns it on." Name whoever the
   source or the screen names: your management or your developer.
6. **Screenshots.** The code gives no pictures. Use screenshots of the released
   app (see "When there is no PDF or Word guide"). If you can run the app in an
   emulator, capture the screens there. Leave a `[Screenshot: …]` placeholder
   for any screen you cannot capture.

**What stays out of the guide**

- Code names: variable, screen, API and setting names (`isVpEnabled`,
  `DefectItemScreen`). Use the words the screen shows.
- Anything the reader cannot see or do: background jobs, admin-only screens,
  retries, logging.
- Features behind a switch that is off for everyone, or not released yet.
- Secrets: keys, URLs of internal servers, test accounts.

## Workflow

1. **Name the job, its tasks and the reader.** One job (`Book key collection`),
   the tasks in it (`Book an appointment`, `View or cancel your appointment`)
   and who does it (a unit owner, a tenant, any resident). Ask before drafting
   only when you cannot tell which feature is meant, or a needed item is missing
   (see "When there is no PDF or Word guide"). Everything else goes in the hand-over.
   Two versions of the same task (booking the court or the BBQ pit) are one
   task, with a sentence where they differ.
2. **Read the source.** With the source code, follow "When you have the source
   code". With no PDF, Word guide or code, first collect what "When there is no
   PDF or Word guide" lists. With a PDF and a Word copy of the same guide, take
   the screenshots from the Word file (see "Screenshots"). From the source,
   write down exactly as the screens spell them:
   - how to reach the feature from the home screen
   - every button, tab, field and menu item the reader touches
   - which fields are required, and any limits (file size, number of items, time)
   - the result of each action: the screen or pop-up that opens, the message, the status
   - what depends on the management's or developer's settings
3. **Draft** `src/<slug>.md` from `assets/guide-template.md`. The slug is the
   title in lowercase with hyphens: `Book key collection` → `book-key-collection`.
   Set `section` and `order` yourself (the template's values are placeholders):
   `order` comes after the guides already in that section in `src/`.
   - **What to keep.** Text in the source that no screenshot contradicts stays
     in the guide; list the claims no screenshot shows in the hand-over, so
     someone can check them.
   - **What to leave out.** Controls a screenshot shows but no source explains
     (a filter, an icon, a second button) stay out of the guide; list them in
     the hand-over.
4. **Add the screenshots** (see "Screenshots").
5. **Build.** In the guide folder: `python build_guides.py`. The style check
   refuses to write a page while a banned word is in the guide; fix the words it
   lists and build again. It also warns about any screenshot file it cannot find.
6. **Hand over** with:
   - the list of pages built
   - every place where the source's text and its screenshot disagreed, and which one you followed
   - claims in the text that no screenshot shows, and controls on a screenshot that no source explains
   - anything in the source you left out, and why
   - every `[Screenshot: …]` placeholder, and the "Ask about" questions you could not answer
   - anything on a screen that looks wrong, such as a message that does not fit the task

## Guide structure

```markdown
---
title: Book key collection
portal: Resident App
section: Property handover
order: 1
summary: One sentence: what the reader can do with this guide.
---

One or two sentences: what the feature is for.

## Before you begin              <- only if the reader needs something first
- what the reader needs, and what to do if they lack it

## Book an appointment           <- one task (h2), named as a verb phrase
1. Numbered steps, one action each.
   *The result, in italics.*

   ![What the shot shows](ui/book-key-collection/03-make-an-appointment.webp)

#### Good to know                <- optional, at most five bullets
#### Troubleshooting             <- optional: a bold problem, then Cause and Solution
```

- **h2** is one task, or a group of tasks when a guide has many (then each task is
  an **h3**). "On this page" lists h2 and h3.
- **h4** (`Good to know`, `Troubleshooting`, `Password rules`) stays inside the
  task and out of "On this page".
- Start every task from the home screen: a reader who jumps to a task has not
  read the ones above it.
- Link another task on the same page by its heading: `[Activate in the app](#activate-in-the-app)`.
  Link another guide by its file: `[Invite visitors](invite-visitors.html)`.
- Never repeat another guide's steps; link it.

### Front matter

| Key | What it holds |
| --- | --- |
| `title` | The job, as a verb phrase in sentence case: `Report defects` |
| `portal` | `Resident App` |
| `section` | One of the sections below |
| `order` | The guide's place within its section: 1, 2, 3 … |
| `summary` | One sentence, shown under the title and on the home page card |

`section` places the guide on the left list and on the home page:

| Section | Guides about |
| --- | --- |
| Getting started | Activating an account, logging in, your own account |
| Your unit | Family members, tenants, intercom, vehicles, pets |
| Visitors | Inviting visitors, check-ins |
| Payments and requests | Bills, feedback, e-forms, facility booking |
| Community | Notices, documents, contacts, events |
| Safety | Panic button, emergency contacts |
| Property handover | Vacant possession, key collection, defects |

A new section goes in `SECTIONS` in `build_guides.py` and in this table.

## Writing a step

- Start with the verb: `Tap **Make an Appointment**.`
- Bold the exact label, letter for letter, capitals included.
- Say where the control is when it is not obvious:
  `On the home screen, under **Quick Access**, tap **Notice**.`
- The result goes on its own line, in italics, indented under the step:

  ```markdown
  3. Tap **Make an Appointment**.
     *The **Make an Appointment** screen opens, with a calendar.*
  ```

- A field step names the field and what to enter: `In **Email**, enter the email address your account was registered with.`
- A step that offers a choice lists the options as bullets under the step.

## Screenshots

**Where they come from.** Use the screenshots you were given. Never draw or mock up a screen.

- **A Word file:** a `.docx` is a zip. Its images are in `word/media/`, and
  `word/document.xml` lists them in reading order (the `r:embed` ids, matched
  through `word/_rels/document.xml.rels`). Prefer the Word file over the PDF
  for images.
- **A PDF only:** take the text with `pdftotext -layout` if it is installed.
  If you cannot get the images out, ask for the Word file or the screenshots.
- **Slides or a mock-up with a phone frame drawn around the screen:** crop to
  the phone screen and drop the frame.
- **Screenshots taken on a phone:** use them as they are, status bar and
  rounded corners included.

**Naming.** Save each one as `ui/<slug>/NN-what-it-shows.webp`. NN counts the
shots through the whole guide in reading order (01, 02, 03 …), not the step
number, which restarts in each task. Convert to WebP with Pillow when it is
installed, because it keeps the folder small. Otherwise keep PNG or JPG.

**Placing them.**

- Put the image under the step that acts on that screen, indented, after a
  blank line. A pop-up goes under the step that taps its button.
- The alt text says what the shot shows:
  `![The Confirm Booking pop-up](ui/book-key-collection/04-confirm-booking.webp)`
- A shot that only shows a result (the screen after the last tap) goes under
  the last step, after the step's italic result.
- One shot per screen the reader has not seen yet. Keep a second shot of the
  same screen only when it shows a new state the reader must notice (a new
  status, a new button).

**Red boxes.** Keep a red box around a control if the source has one. Do not draw new ones.

**Size.** The build shows a phone screenshot at most 300 px wide on the page,
whatever its size, and never stretches it. A wide image (a slide, a table) shows
at half its width.

## Callouts

Three kinds, each a coloured box. The bold label is not printed, so the words
after it must make sense on their own.

- `> **Note:** …` (blue) — a fact that saves the reader time or a mistake.
- `> **Important:** …` (yellow) — something that blocks the task or changes its
  result: a deadline, a limit, a booking that cannot be changed.
- `> **Warning:** …` (red) — an action that cannot be undone, such as
  submitting something that can no longer be edited or withdrawn.

## Quoting the screen

Quote a message only as far as the reader needs it, in bold:
`*The **Ticket Submitted** pop-up opens.*` The style check bans "please", so
leave it out of a quote: write what the message tells the reader to do in your
own words. If the exact wording matters, add `<!-- guide-style: ok -->` at the
end of that line.

## Turning an existing PDF or Word guide into this format

The old guides use "Part A / Step 1" headings and a closing "Quick Reference"
table. Convert them like this:

| Old guide | New guide |
| --- | --- |
| Cover page, date | Front matter (`title`, `summary`) |
| Overview | The opening one or two sentences |
| Important box at the top | A callout (see "Callouts": Warning if it cannot be undone), or a `Before you begin` bullet |
| Part A, Part B … | `##` sections, one per task — merge Parts that are one task |
| Step 1, Step 2 … | A numbered list inside the section |
| Figure N + caption | `![caption](ui/<slug>/NN-….webp)` under its step |
| Note under a step | The step's italic result, or `#### Good to know` |
| Quick Reference table | Drop it: "On this page" does that job |
| Important Notes list | `#### Good to know`, keeping only facts not already in the steps |

Drop empty headings (an "Important:" with nothing after it) and repeated
figures (the same screenshot shown twice).

## Updating these rules

The team that uses this skill owns it, and changes it as it learns.

- **A correction is a lesson.** When someone corrects a guide's wording, add the
  correction to `references/style-guide.md` as a ✅/❌ example under the rule it
  belongs to. Add a new rule only when no rule covers it, and keep each rule to
  at most three examples. Then apply it to every guide in `src/`, not only the
  one corrected.
- **A word to ban** goes in the ```style-gate block, one line:
  `name :: regular expression :: what to use instead`. Build every guide after
  the change; fix the guides it now flags.
- **A new section** goes in `SECTIONS` in `build_guides.py` and in the section
  table above, in reading order.
- **A change to the steps Claude follows** (what to ask for, how to convert a
  source) goes in this file.

After a change, zip the skill folder again and replace the installed skill, so
everyone works from the same rules. Keep one master copy, with one owner, and
say in its first line what changed and when.
