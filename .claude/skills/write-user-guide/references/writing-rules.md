# User guide writing rules

**Job:** how a guide is worded, for every product. **Read:** in full, before
any change to a guide, even one word. How a guide is put together is in
`format-rules.md`. Each product's own values — product names, the top
admin role, the example person, extra words to use or avoid — are in
`products/<product>/house-style/user-guide.md`, which every guide also follows.

The examples below use Sentritec's names; use your product's names from its
house style.

## Voice and tense

- Second person and the imperative: "Click **Save**." Not "The Save button should be clicked."
- Name the reader as "you" or "your" at most twice in a paragraph or step. For
  the rest, name the thing ("the account", "the email"), or start with the verb.
  The build warns on a third.
- Present tense for results: "*The user appears in the list.*" Not "will appear".
- Keep sentences short: most under 20 words, and none over 25. Split a longer
  sentence, or turn its list into bullets when it names three or more things.
  The build warns about any sentence over 25 words.
- One idea per sentence.
- No filler and no reassurance: no "simply", "just", "easily", "please".

**Use:** `Click **Save**.`
**Not:** `Simply click on the Save button and you're done!`

**Use:** `You will receive an email invitation once you are added as an admin. Activate the account from that email before the first sign-in.`
**Not:** `When your Full Access Admin adds you as an admin, Sentritec One emails you an invitation. Activate your account from it before you sign in for the first time.`

## Choices

- When the reader can do something more than one way, list the ways, each
  linked to its section. Don't narrate them as a sequence.
- Name each way in the fewest words that tell it apart, with no word that
  every item repeats. In a step's "Do one of the following", each way starts
  "To use …" or "To …" and the way, nothing more.

**Use:** `There are three ways to sign in:` followed by a linked list.
**Not:** `After you enter your email, you sign in with a link or with your password. You can also sign in with Google.`

**Use:** `- [Email link](…)` · `- [Password](…)` · `- [SSO](…)`
**Not:** `- [With a link sent to your work email](…)` · `- [Your password](…)` · `- [Your organisation's single sign-on](…)`

**Use:** `- To use an email link or SSO, click **Skip for now**. Set a password later from [your profile](…).`
**Not:** `- To sign in with an email link or SSO instead, click **Skip for now**. You can set a password later from your profile.`

## Every step has a source

- Every label, path, field and result comes from the product's code: its live
  app where it has one (see `documents: user-guide:` in `product.yml`), otherwise its prototype.
- Never write a result the screen does not show.
  **Use:** `Without **Edit** on **Doors**, the **Edit door** icon does not appear.`
  **Not:** `Without **Edit** on **Doors**, the **Edit door** icon is greyed out.`
  Check in the code whether a control the role cannot use is hidden or greyed out.
- If a feature is not built, it is not in the guide. Do not write "coming soon".

## What the reader needs

- Write a sentence only if the reader acts on it, decides with it, or would be
  surprised without it. How the system works behind the screen is none of these,
  and nor is a side case the screen already shows the reader: which page opens
  after a link, one button per organisation, a × that closes a reminder.
  **Not:** `> **Note:** If you came from a link, such as a report download in a scheduled report email, the link's page opens, not the **Dashboard**.`
  **Use:** `In **Serial number**, enter the serial number exactly as the label shows it.`
  **Not:** `… exactly as the label shows it. Sentritec One reads the model, such as **Access Core Pro**, from it.`
  **Use:** `Users can also issue, share and revoke their own keys in the Sentritec Pass app.`
  **Not:** `This guide covers every task on the Temporary Keys page. To open the page, click **Temporary Keys** in the side menu.`
- The page's permission is one `permission:` line in the front matter; the
  build writes the sentence, so do not write it yourself.
- Anything else goes in a `> **Important:** Prerequisites:` box. Each item is a
  whole sentence saying what must be true, then why or where to do it.

**Use:** `- Your sites, buildings and floors must exist. Every door goes on a floor. See [Sites, buildings and floors](…).`
**Not:** `- Your sites, buildings and floors, because every door goes on a floor.` A bare
  statement reads as a fact, not a requirement.
- A pointer to another page starts with the reader's question, in their own
  words, then names the page:
  **Use:** `Not sure who can open a door, or when? See [How door access works](…).`
  **Not:** `[How door access works](…) explains how access levels and door schedules decide who gets in.`
  The reader does not know the terms yet; the page they are pointed to explains them.
- A page that readers often mistake for another gets a `hatnote:` in its front
  matter: one pointer, in one sentence, shown under the summary. Only where the
  mix-up is real, and never more than one per page.
  **Use:** `hatnote: Looking to change when people can get in on selected dates? See [Door exceptions](…).`
- Only requirements go in the box. Facts about the page, such as its tabs, go
  in the overview.

**Use:** `permission: Users` (front matter)
**Not:** `Your admin role allows **Users**.`

- Label the list "Prerequisites:" once. Don't start every bullet with
  "You need".

**Use:** `Prerequisites:` · `- Note each device's serial number from its label first, then power the device on.`
**Not:** `- You need the serial number … - You need a list of …`

## A task's opening

The sentences under a task's heading, before the steps.

The whole opening is three sentences at most: one for when, one or two for the
result. The build warns on a longer one. Any other fact goes in the step it
belongs to, a callout, or a heading of its own after the steps.

- First, when the reader does this task.
- Then what happens as a result, if the steps do not show it: what changes,
  what stays, what is sent and to whom, and how to undo it if it can be undone.
  Every fact comes from the code.
- An action that cannot be undone is said once, in its **Warning:** callout
  (see `format-rules.md`, Callouts), not again in the opening.
- A task the reader can do more than one way lists the ways (see "Choices").
  That is not a list of the steps.
- Never list what the steps contain. The reader sees them a few lines down.

**Use:** `Add a user when a new person needs to get through your doors. They can open doors once they have a credential, such as a keycard, and a user group with an access level.`
**Not:** `Add a user when a new person needs to get through your doors. In the same dialog you can also: put the person in their user groups, limit their access…`

## UI names

- Bold every UI label, letter for letter as the screen spells it: **Add User**,
  not **Add user** or **"Add User"**.
- A path uses `›`, from the side menu item through its tabs to the page:
  **Settings › Admins & Roles**, **Schedules › Door Schedules**. The button
  that starts the task is clicked after it:
  **Use:** `Go to **Schedules › Door Schedules**, then click **New Schedule**.`
  **Not:** `In the side menu, click **Schedules**. Click the **Door Schedules** tab.`
- Call the menu on the left the **side menu**. Never "sidebar", "left menu" or "nav".
- Call a pop-up window a **dialog**. Never "modal" or "pop-up".
- Product and app names exactly as the product's house style spells them.

One word per thing (the product's house style adds its own rows):

| Use | Not |
| --- | --- |
| sign in, sign out | log in, log out |
| dialog | confirmation, pop-up |
| appears (a message, a page) | shows |
| greyed out | grey, disabled |
| your organisation | your company |
| email | work email |
| ready | to hand |
| is emailed, sends (an email) | goes out (an email) |

## Verbs

One verb per kind of control:

| Control | Verb |
| --- | --- |
| Button, link, icon, menu item, tab | **Click** |
| A page, from the side menu (its path) | **Go to** |
| Option in a list or dropdown, a row | **Select** |
| Checkbox | **Select** / **Clear** (the checkbox) |
| Switch | **Turn on** / **Turn off** |
| Text field | **Enter** (what to type) |
| Mobile screen | **Tap** |

**Use:** `Turn on **Door access**.`
**Not:** `Toggle the Door Access switch.`

**Use:** `Select the checkbox beside each network.`
**Not:** `Check each network.` "Check" also reads as "look at".

## Results

- A result goes on its own line after the action, written `*…*`.
- Write a result only when it tells the reader something the click does not:
  a dialog or page whose title differs from what they clicked, a default they
  will see, or what changes for people and what happens next.
  **Use:** `Click **New Exception**.` then `*The New Door Exception dialog opens.*`
  **Not:** `Click **Users**.` then `*The Users page opens.*` The page has the
  name they just clicked, and the screenshot shows it.
  **Use:** `In the box under a column heading, enter part of a value.` with no result line.
  **Not:** `*The list shows only the rows that match every filter you set.*`
- A message that only says the action worked is not a result: leave it out,
  and leave out "it appears in the list". Quote a message only when the reader
  must act on it or wait for it.
  **Use:** `Click **Create**.` then `*Floors Level 1 to Level 12 are created.*`
  **Not:** `Click **Create**.` then `*The message **P1V100AB00125 activated and added to your account** appears, and the device appears in the list.*`
- When a button needs something first, say what the input must be, not that
  the button stays greyed out until then. When the screen already lists what
  it needs, such as the rules a password must meet, say nothing. Keep
  "greyed out" for a Troubleshooting entry, where the reader is looking at it.
  **Use:** `Click **Create**. At least one date and one door must be selected.`
  **Not:** `… then click **Set password & continue**. **Set password & continue** stays greyed out until the password meets every rule under **Password must contain**.`
- Name what opens, appears or changes: "*The Edit role dialog opens.*"
- A status is written with what it means for the reader:
  "*Ali's status changes to Inactive. He can no longer open doors.*"

## Example people and data

Use the prototype's demo data, so the screenshots and the text match. Where the
guide needs a person, use the product's example person from its house style,
the same person its SRSs use.

## Technical terms

- Use the product's technical terms as they are (controller, relay, AUX,
  SCIM, DPI …). Do not add a plain-language explanation beside them: the
  reader who needs the term already knows it, and an explanation makes the
  step harder to read for everyone else.

## Undecided behaviour

- If what the product does is not decided, leave it out. Never write "not
  yet settled", "not decided" or "to be confirmed" in a guide.

## No internal terms

Do not use the words developers use for the screen: payload, endpoint, modal,
state, flag, toggle, CRUD, FR or BR numbers, component names. Use the word the
screen uses.

## Banned words

The guide builder reads this block, and the `style-gate` block in the product's
house style, and refuses to write a page while a match is in the guide. One
rule per line: `name :: pattern (regular expression, case-insensitive) :: what
to use instead`. A deliberate exception takes a trailing
`<!-- guide-style: ok -->` on its line.

```style-gate
filler :: \b(simply|just|easily|basically|actually|please)\b :: delete it
hedging :: \bshould\b :: state the fact: "The dialog opens."
"click on" :: \bclick on\b :: click
vague verb :: \b(utili[sz]e\w*|leverage\w*|hit|press(es)?)\b :: use / click / tap
control verb :: \b(toggles?|ticks?|untick\w*|uncheck\w*|picks?|choose|chose|chosen|choosing)\b :: click / select / clear / turn on (selected, not chosen)
side menu :: \b(sidebar|side bar|left menu|left nav\w*|navbar)\b :: side menu
dialog :: \b(modal|pop-?up)s?\b :: dialog
email :: \bwork email\b :: email
"goes out" :: \b(goes|go|went|gone) out\b :: is emailed / sends
internal term :: \b(payload|endpoint|CRUD|FR-\d+|BR-\d+)\b :: the word the screen uses
future tense result :: \bwill (appear|open|show|be)\b :: present tense: appears / opens / shows / is
```

## Updating these rules

When a product's owner corrects a guide's wording, the correction is a lesson.

Before writing it down, search every file in `references/`, `assets/` and the
product's house style for the topic. Change the rule that is already there
rather than adding a second one, and fix any example or template line the
change contradicts.

1. **It holds for any product** → add it here, as an example under the rule it
   belongs to. A new rule only when no existing rule covers it; at most three
   examples per rule.
2. **It is about one product's names or values** → add it to that product's
   `house-style/user-guide.md`.
3. **It is about how a guide is put together** → `format-rules.md`.
4. Apply it to every draft guide it affects, not only the one being corrected.
