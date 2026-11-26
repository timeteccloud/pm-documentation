# User guide style guide — Sentritec

The rules every user guide follows. `SKILL.md` has the workflow and the structure;
this file has the wording. Aisyah Razali owns these rules.

## Voice and tense

- Second person and the imperative: "Click **Save**." Not "The Save button should be clicked."
- Present tense for results: "*The user appears in the list.*" Not "will appear".
- Keep sentences under 20 words. One idea per sentence.
- No filler and no reassurance: no "simply", "just", "easily", "please".

✅ `Click **Save**.`
❌ `Simply click on the Save button and you're done!`

## Every step has a source

- Every label, path, field and result comes from the prototype's code.
- Never write a result the screen does not show. If the code shows no toast, the
  guide says what the reader sees instead (the row in the list, the changed status).
- If a feature is not built, it is not in the guide. Do not write "coming soon".

## Before you begin

- Write each prerequisite as something the reader needs, and say what to do
  if they lack it. A bare statement reads as a fact, not a requirement.
- Only requirements go here. Facts about the page (its tabs, how to open it)
  go in the overview.

✅ `You need an admin role that includes **Users**. If you are not sure, ask the admin who manages roles in **Settings › Admins & Roles**.`
❌ `Your admin role allows **Users**.`

## UI names

- Bold every UI label, letter for letter as the screen spells it: **Add User**,
  not **Add user** or **"Add User"**.
- Menu paths use `›`: **Settings › Admins & Roles**.
- Call the menu on the left the **side menu**. Never "sidebar", "left menu" or "nav".
- Call a pop-up window a **dialog**. Never "modal" or "pop-up".
- Product names: **Sentritec One** (the portal), **Sentritec Pass** (the mobile
  app). Lowercase t, in titles too.

## Verbs

One verb per kind of control:

| Control | Verb |
| --- | --- |
| Button, link, icon, menu item, tab | **Click** |
| Option in a list or dropdown, a row | **Select** |
| Checkbox | **Check** / **Uncheck** |
| Switch | **Turn on** / **Turn off** |
| Text field | **Enter** (what to type) |
| Mobile screen | **Tap** |

✅ `Turn on **Door access**.`
❌ `Toggle the Door Access switch.`

## Results

- A result is in italics, on its own line after the action.
- Name what opens, appears or changes: "*The Edit role dialog opens.*"
- A status is written with what it means for the reader:
  "*Ali's status changes to Inactive. He can no longer open doors.*"

## Example people and data

Use the prototype's demo data, so the screenshots and the text match. Where the
guide needs a person, use **Ali Rahman** in the **Finance** group, the same
person every SRS uses.

## No internal terms

Do not use the words developers use for the screen: payload, endpoint, modal,
state, flag, toggle, CRUD, FR or BR numbers, component names. Use the word the
screen uses.

## Banned words

`build_guides.py` reads this block and refuses to write a page while a match is in
the guide. One rule per line: `name :: pattern (regular expression,
case-insensitive) :: what to use instead`. A deliberate exception takes a trailing
`<!-- guide-style: ok -->` on its line.

```style-gate
filler :: \b(simply|just|easily|basically|actually|please)\b :: delete it
hedging :: \bshould\b :: state the fact: "The dialog opens."
"click on" :: \bclick on\b :: click
vague verb :: \b(utili[sz]e\w*|leverage\w*|hit|press(es)?)\b :: use / click / tap
control verb :: \b(toggles?|ticks?|untick\w*|picks?|choose)\b :: click / select / check / turn on
side menu :: \b(sidebar|side bar|left menu|left nav\w*|navbar)\b :: side menu
dialog :: \b(modal|pop-?up)s?\b :: dialog
internal term :: \b(payload|endpoint|CRUD|FR-\d+|BR-\d+)\b :: the word the screen uses
product name :: (?-i:SentriTec (One|Pass)|Sentritec one|Sentritec pass) :: Sentritec One / Sentritec Pass
future tense result :: \bwill (appear|open|show|be)\b :: present tense: appears / opens / shows / is
```
