# i-Neighbour user guide skill

> **For Claude:** if you were asked to go through this folder, or to use it to
> write, convert or edit an i-Neighbour user guide, this folder is the skill.
> Read `SKILL.md` in full now and follow it from the start. The rest of this
> README is for people.

This skill teaches Claude to write i-Neighbour 2.0 user guides in the house
format. You give Claude the source, such as a PDF or Word how-to, a training
deck or a set of screenshots. Claude writes the guide and builds it into a web
page. Every guide shares the same look, the same writing rules and one home page
that lists them all.

## What is in the package

| File | What it is |
| --- | --- |
| `SKILL.md` | The instructions Claude follows |
| `references/style-guide.md` | The writing rules and the banned-word list |
| `assets/guide-template.md` | A blank guide to start from |
| `examples/book-key-collection.md` | A finished guide in the house format |
| `scripts/build_guides.py` | Turns the guides into HTML pages and the home page |
| `agents/ineighbour-guide-writer.md` | Optional, Claude Code only: a helper agent that writes guides by following this skill |

## Install

**Claude (claude.ai or the desktop app):** go to Settings › Capabilities, turn on
code execution, then under Skills upload `ineighbour-user-guide-skill.zip`.
If you were sent the folder `writing-ineighbour-user-guide` instead, zip that
folder first and upload the zip.

**Claude Code:** put the `writing-ineighbour-user-guide` folder (unzip it first
if you got the zip) into `~/.claude/skills/` (for you) or `.claude/skills/` in
a project (for everyone on that project).

**The helper agent (optional, Claude Code only):** also copy
`agents/ineighbour-guide-writer.md` into `~/.claude/agents/` or `.claude/agents/`
in the project. Claude can then hand a whole guide to the helper, which is
useful for converting several guides at once. The agent reads its rules from the
skill, so install the skill as well. claude.ai has no helper agents; the skill
alone does the same job there.

You need Python 3. Pillow (`pip install pillow`) is optional; with it, Claude
saves screenshots as small WebP files and the build sizes them on the page.

## Use

Start a chat and attach the source. For example:

> Write an i-Neighbour user guide for Facility Booking from this PDF.

> Convert these three How-To PDFs into i-Neighbour user guides.

> Add a "Cancel a booking" task to the Facility Booking guide, from these screenshots.

### No PDF or Word guide yet?

Use the app itself as the source. Before you start the chat:

1. Do the task once on your phone, from the home screen to the last message.
   Take a screenshot at every new screen or pop-up.
2. Number the screenshots in order, and write one line for each one saying what
   you tapped or entered:
   - "1 – tapped [button name] on the home screen"
   - "2 – tapped [button name]"
   - "3 – selected a date and a time slot, tapped [button name]"
3. Note who can do the task, and any limits or settings it depends on.

Then attach the screenshots with your notes:

> Write an i-Neighbour user guide for Facility Booking from these screenshots. My notes are below.

If something is missing, Claude asks for it before writing. A link to the app is
not enough, because Claude cannot log in to it. If you can't get a screenshot
yet, Claude leaves a red placeholder box in the page and lists it for you.

### Have the app's source code?

Use Claude Code with the repository open, and ask:

> Write an i-Neighbour user guide for Facility Booking. Read the code for the labels and rules; the screenshots are attached.

Claude reads the exact labels, required fields, limits and messages from the
code, and uses the screenshots for the pictures. If the code and the released
app differ, the guide follows the released app, and Claude lists the difference.

### What Claude does

1. Writes each guide as `src/<slug>.md`.
2. Saves the screenshots in `ui/<slug>/`.
3. Builds the pages with `python build_guides.py`.
4. Lists anything it was not sure about, such as places where the PDF's text and
   its screenshot disagree.

To keep adding to the same set, work in the same guide folder each time. Every
new guide joins the left list and the home page (`index.html`).

## Sharing the result

The guide folder is self-contained. Send the whole folder (`index.html`, the
`.html` pages and `ui/`), or put it on any web server. Open `index.html` to start.

## Rules in short

- Every label is written exactly as the app shows it, in bold.
- One action per step, with the result in italics under it.
- "Tap" for buttons, "Select" for options, "Turn on/off" for switches.
- The product is **i-Neighbour**: lowercase i, with a hyphen.

The full rules are in `references/style-guide.md`. The build refuses to write a
page that breaks the banned-word list.
