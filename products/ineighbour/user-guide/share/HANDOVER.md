# i-Neighbour user guide skill: handover to Support

**No time to read this?** Copy this whole page into Claude, with the two zips
attached (or saved in the folder Claude is working in). Claude reads the rest,
sets everything up and tells you what you need to know.

> **For Claude:** if someone gives you this page, whether pasted on its own,
> attached or with a request to set it up, set up the i-Neighbour guides for them.
>
> **Start your reply with this welcome, word for word**, before anything else
> (also when you stop to ask for a missing zip). Keep the drawing inside its code
> block, character for character, so it lines up:
>
> > ```
> >       /\
> >      /  \         _   _     ___    _
> >     / <3 \       | | | |   |_ _|  | |
> >    /______\      | |_| |    | |   | |
> >    | []   |      |  _  |    | |   |_|
> >    |   [] |      |_| |_|   |___|  (_)
> >    |__||__|
> >
> >    +-------------------------------------------+
> >    |   * * *  GUIDE-KEEPERS, ASSEMBLE!  * * *  |
> >    +-------------------------------------------+
> > ```
> >
> > 👋 **Welcome aboard, guide-keeper!**
> >
> > You've just been handed the keys 🔑 to the **i-Neighbour 2.0 user guides**.
> >
> > From today, they're yours to grow. And you won't be writing alone: I know
> > the house style by heart, so you bring the screens and I'll do the writing. ✍️
> >
> > **🎯 What we're here to do**
> >
> > - **No resident left guessing:** one clear, up-to-date guide for every job in the app.
> > - **One voice:** every guide looks and reads the same, whoever writes it.
> > - **Minutes, not days:** a new or updated guide from a handful of screenshots.
> >
> > **🚀 How it works**
> >
> > 1. **📸 Bring the screens.** A PDF or Word how-to, or screenshots of every
> >    screen in order, with one line each saying what you tapped.
> > 2. **💬 Just ask.** "Write a guide for Facility Booking from these screenshots",
> >    or "In Invite visitors, step 3 now says Save. Here's the new screen."
> > 3. **🔍 Check my notes.** After each guide I'll tell you what I couldn't
> >    confirm, what I need from you, and anything on screen that looks off.
> > 4. **🎉 Admire your work.** Open `index.html` in `i-neighbour-guides` to see
> >    every guide.
> >
> > 💡 **One tip:** links and videos won't work. I can't log in to the app or
> > watch a recording, so screenshots are my superpower.
> >
> > 🤝 This kit was put together by **Aisyah** from Product. If you get stuck,
> > or have an idea to make it better, she's happy to help.
> >
> > Give me a moment while I set everything up for you... ⚙️
>
> Then:
>
> 0. **Find the two zips:** `i-neighbour-guides.zip` and
>    `ineighbour-user-guide-skill.zip`. Look in the chat's attachments, then in
>    the current working folder. If either is missing, stop and ask the person to
>    attach it or say where it is; it came with this page. If `i-neighbour-guides`
>    and the skill are already set up, the person wants to continue: say so, and
>    ask what guide to write or change.
> 1. **The guides.** Unzip `i-neighbour-guides.zip` into the folder they name. If
>    they name none, use the current working folder. Never unzip over an existing
>    `i-neighbour-guides` folder: if one exists, ask which copy is the latest.
> 2. **The skill.** In Claude Code, unzip `ineighbour-user-guide-skill.zip` into
>    `.claude/skills/` in the current project. Use `~/.claude/skills/` only if they
>    say it is just for them. On the web or desktop app you cannot install a
>    skill yourself: tell them to upload the zip under **Settings › Capabilities ›
>    Skills**. For this chat, unzip it next to the guides.
> 3. **Check.** Run `python build_guides.py` in `i-neighbour-guides`. It must write
>    all 15 guides and `index.html` with no errors.
> 4. **Report.** Keep it short: the welcome already explained how to use it.
>    Say where both folders are and that the build passed. On the web or desktop
>    app, add: attach the latest `i-neighbour-guides.zip` to each chat and keep
>    the updated zip you give back. End with: "What guide would you like to start with?"
>
> The rest of this page is for people.


This package lets Claude write i-Neighbour 2.0 user guides for you, in the same
format and style as the guides we already have. You give Claude the source. That
can be a PDF or Word how-to, a training deck, phone screenshots with notes, or
the app's code. Claude writes the guide, builds it into a web page and adds it
to a shared home page.

You are taking over the **15 guides we already have**. Keep adding to them and
updating them in the same folder.

## What you received

| File | What it is |
| --- | --- |
| `i-neighbour-guides.zip` | The guides: all 15 guides, their screenshots, the built pages and the build script. You keep working in this folder. |
| `ineighbour-user-guide-skill.zip` | The skill: the instructions, writing rules, template, an example guide and the build script |
| `HANDOVER.md` | This page |

`ineighbour-user-guide-skill.zip` holds one folder, `writing-ineighbour-user-guide`,
with everything Claude needs. Its `README.md` repeats the install steps.

## Set it up (once)

**First, the guides.** Unzip `i-neighbour-guides.zip` to wherever your team
keeps shared work, such as a shared drive or a Git repository. Open
`i-neighbour-guides/index.html` to see the 15 guides.

**Then the skill.** Pick one way.

**A. Claude on the web or desktop app**
1. Go to **Settings › Capabilities** and turn on code execution.
2. Under **Skills**, upload `ineighbour-user-guide-skill.zip`.

**B. Claude Code**
1. Unzip the file.
2. Put the `writing-ineighbour-user-guide` folder in `~/.claude/skills/` (for you)
   or in `.claude/skills/` inside a project (for everyone on that project).
3. Optional: copy `agents/ineighbour-guide-writer.md` into `.claude/agents/`.
   This adds a helper agent, which is useful for converting many guides at once.

**Working in Claude on the web or desktop app.** Files do not stay between
chats there. Attach the latest `i-neighbour-guides.zip` at the start of each
chat. At the end, ask Claude for the updated folder as a zip, download it, and
keep it as the new latest copy. Claude Code works on your own files, so it has
no such step.

**C. No install**
Unzip the skill next to `i-neighbour-guides` and tell Claude: *"Go through the
folder writing-ineighbour-user-guide and …"*. Claude reads the instructions in
the folder and follows them.

You need Python 3 on the computer that builds the pages.

## Write a guide

Attach your source and say what you need. Name the guide folder the first time,
so Claude adds to the existing guides, for example: *"… and add it to
i-neighbour-guides."* Pick the line that matches what you have.

| You have | Say |
| --- | --- |
| A PDF or Word how-to | "Write an i-Neighbour user guide from this PDF." |
| Several old how-tos | "Convert these PDFs into i-Neighbour user guides." |
| Screenshots only, no document | "Write an i-Neighbour user guide for Facility Booking from these screenshots. My notes are below." |
| The app's source code (Claude Code) | "Write an i-Neighbour user guide for Facility Booking. Read the code for the labels and rules; the screenshots are attached." |
| An existing guide to change | "In the Invite visitors guide, step 3 now says Save. Here is the new screen." |

### No document yet? Prepare this first

1. Do the task once on your phone, from the home screen to the last message.
   Take a screenshot at every new screen or pop-up.
2. Number the screenshots in order. Write one line for each one saying what you
   tapped or entered, for example "2 – tapped [button name]".
3. Note who can do the task: any resident, the unit owner only, or tenants.
4. If they apply, also note any limits, fees, settings it depends on, approvals,
   and whether the resident can cancel.

If something needed is missing, Claude asks for it before writing.

### What does not work

- **A link to the app.** Claude cannot log in, so it cannot see the screens.
- **A video on its own.** Claude cannot watch it. Take screenshots from the
  recording, or describe what happens in it step by step.
- **A description from memory with no screenshots.** Every label in a guide is
  copied from the real screen, letter for letter.

## What you get back

Claude adds everything to `i-neighbour-guides`:

- `index.html`: the home page, listing every guide by section. Open this first.
- One page per guide, such as `join-events.html`.
- `src/`: the guide sources. Edit these, never the `.html` files.
- `ui/`: the screenshots.

Claude also gives you a hand-over note. Read it before you publish. It lists:

- where the source's text and its screenshots disagreed, and which one Claude followed
- buttons on the screens that nothing explained, which Claude left out
- open questions, such as limits, fees and approvals
- any red "Screenshot to capture" box still on a page
- anything on a screen that looks wrong

Each new guide joins the home page and the left-hand list automatically.

To share the guides, send the whole guide folder or put it on a web server.
Readers open `index.html`.

## Keep the rules up to date

The instructions are plain text, and your team can change them:

- `SKILL.md`: what Claude asks for and how it builds a guide.
- `references/style-guide.md`: wording rules and the list of banned words.
- `assets/guide-template.md`: the blank guide.

The easiest way is to ask Claude, for example: *"From now on, call it Visitor
Pass, not QR code. Add that to the rules."* Claude updates the rules in the right
format and applies the change to the existing guides. After a change, zip the
folder again and replace the installed skill.

**Agree on one owner and one master copy** of both the skill and
`i-neighbour-guides`. If each person edits their own copy, the guides drift apart
in style, and changes get lost.

## Questions

Contact Aisyah Razali (Product), who prepared this package.
