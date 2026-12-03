# User guide style guide — i-Neighbour 2.0

The rules every i-Neighbour user guide follows. `SKILL.md` has the workflow and
the structure; this file has the wording.

## Voice and tense

- Second person and the imperative: "Tap **Submit**." Not "The Submit button should be tapped."
- Present tense for results: "*The **Notices** screen opens.*" Not "will open".
- Keep sentences under 20 words. One idea per sentence.
- No filler and no reassurance: no "simply", "just", "easily", "please".

✅ `Tap **Submit**.`
❌ `Simply tap on the Submit button and you're done!`

## Every step has a source

- Every label, path, field and result comes from the source you were given: the
  app itself, its screenshots, or the existing PDF or Word guide.
- When the text of a source and its screenshot disagree, the screenshot wins.
  Write the label the screen shows, and list the difference when you hand over.

✅ The deck says "tap Save", the screenshot shows **Update** → write `Tap **Update**.`

- Never write a result the screen does not show.
- If a feature is not in the source, it is not in the guide. Never write "coming soon".

## Choices

- When the reader can do something more than one way, list the ways, each
  linked to its section. Don't narrate them as a sequence.

✅ `There are two ways to activate your account with it:` followed by a linked list.
❌ `You can activate in the app, or you can also use the email link.`

## Before you begin

- Write each prerequisite as something the reader needs, and say what to do
  if they lack it.

✅ `To add tenants, the unit's **Occupancy Status** must be **Rental**. To change it, contact your management office.`
❌ `Occupancy Status is Rental.`

## UI names

- Bold every label letter for letter as the screen spells it, capitals included:
  **Make an Appointment**, **Got It**, **Ok**, **Okay**. The app spells some
  buttons differently on different screens; copy each screen.
- Name where a control is when it is not obvious: "On the home screen, under
  **Quick Access**, tap **Notice**."
- Product name: **i-Neighbour** in prose (lowercase i, hyphen). Write
  **iNeighbour 2.0** only where you quote the store listing.
- A window that opens over the screen is a **pop-up**. A full page is a **screen**.

One word per thing:

| Use | Not |
| --- | --- |
| log in, log out (the app's own words) | sign in, sign out |
| pop-up | dialog, modal |
| screen | page (except the web pages opened from an email) |
| the home screen | the dashboard, the main page |
| your management, your management office | the admin team |
| your developer (only where the source or the screen names the developer) | the builder, the vendor |

## Verbs

One verb per kind of control:

| Control | Verb |
| --- | --- |
| Button, icon, tab, link, card, row | **Tap** |
| Option in a list, a radio button, a date or time slot | **Select** |
| Checkbox | **Select** / **Clear** |
| Switch | **Turn on** / **Turn off** |
| Text field | **Enter** (what to type) |

✅ `Turn off **Visible in Directory**.`
❌ `Toggle the Visible in Directory switch.`

## Results

- A result is in italics, on its own line after the action.
- Name what opens, appears or changes: "*The **Add User** screen opens.*"
- A status is written with what it means for the reader:
  "*The invitation shows **Pending Approval**, and no QR code is shared yet.*"

## Undecided or settings-dependent behaviour

- If a feature depends on what the management or developer has set up, say so
  in one sentence: "This option shows only if your developer turns it on."
- If what the app does is not known, leave it out. Never write "to be confirmed".

## No internal terms

Do not use the words developers or the support team use internally: payload,
endpoint, API, flag, toggle, backend, ticket numbers, Jira keys. Use the word
the screen uses.

## Banned words

`build_guides.py` reads this block and refuses to write a page while a match is
in the guide. One rule per line: `name :: pattern (regular expression,
case-insensitive) :: what to use instead`. A deliberate exception takes a
trailing `<!-- guide-style: ok -->` on its line.

```style-gate
filler :: \b(simply|just|easily|basically|actually|please)\b :: delete it
hedging :: \bshould\b :: state the fact: "The screen opens."
"tap on" :: \b(tap|click) on\b :: tap
click :: \bclick(s|ed|ing)?\b :: tap (the app is used on a phone)
vague verb :: \b(utili[sz]e\w*|leverage\w*|hit|press(es)?)\b :: tap / use
control verb :: \b(toggles?|ticks?|untick\w*|picks?|choose|chose|chosen|choosing)\b :: tap / select / turn on
sign in :: \bsign(s|ed|ing)? (in|out)\b :: log in / log out
dialog :: \b(dialog|modal)s?\b :: pop-up
internal term :: \b(payload|endpoint|API|backend)\b :: the word the screen uses
product name :: (?-i:\bI-Neighbour\b|\bi-neighbour\b|\bI-neighbour\b) :: i-Neighbour
future tense result :: \bwill (appear|open|show|be)\b :: present tense: appears / opens / shows / is
```
