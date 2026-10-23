# SRS writing rules

The one copy of the rules for writing an SRS. The values they refer to — the
example persona, the reference FR, the UI verbs, the banned words, the notation —
are in `house-style.md`. Read both before changing any word of an SRS, including a
one-word proofreading fix.

Examples come from the SentriTec product. Where an example names Ali, read it as
your house persona.

## What an SRS is for

Developers, QA, the product owner and stakeholders who read only sections 1 to 3
all rely on the SRS. It is good when it is:

- **Reliable** — every statement is true, and someone can test it.
- **Consistent** — one name per thing, and no two parts disagree.
- **Not repetitive** — each fact is stated once; other places link to it.
- **Easy to understand** — a reader who has never seen the screen gets it right on
  the first read.

**The final check is a reading, not a checklist.** Read each section as a
developer, a tester and a stakeholder in turn. If each would understand it
correctly on the first read, it is done. If not, it is not done, however many
rules it passes. When a rewrite makes the meaning more exact but the reading
harder, it is not finished: keep the exact meaning and restore the easy reading.

The seven principles below describe what that reading looks for. The examples
under each come from real reviews; they show the principle, they are not a list
to tick.

---

## The principles

### 1. Every statement has a source

Before writing a sentence, find what makes it true. If you cannot point at
anything, do not write it. When editing, check the source before changing the
words — most errors found in review were statements no one checked, not style.

| Kind of statement | Source |
| --- | --- |
| What the portal shows and does — columns, labels, defaults, a disabled control | the prototype's code |
| What the system enforces beyond the screen — a credential accepted at a door, which of schedule, exception, override and lockdown takes effect | the agreed product decision; the prototype cannot show it |

Where the prototype and a decision disagree about the screen, follow the code and
report the gap. Where nothing is decided, say so plainly — `Not yet settled`, naming who settles it (the decision
owner in `house-style.md`) — never fill the gap with a guess that reads as a decision.
`house-style.md` lists the team's references.

*Failed review:* a search box the page never renders; a field named for what it
is not; a status derived from the wrong column. All three read well and were wrong.

### 2. Every requirement can be tested

Someone who can only use the product must be able to do what the sentence says
and judge pass or fail without asking the author. Name the trigger, the result
and the boundary; give numbers their unit.

- `the list opens once three letters are typed`, not `when enough is typed`
- `six events`, not `a few`; `past its 60-second limit`, not `too long`
- Where behaviour differs by case, name the cases. A sentence true of every case
  but useful for none is worse than two that split them.
- Where two or more inputs together determine one result, use a decision table
  (see the reference section).

### 3. Every reference points at one thing

A reader cannot ask what `it`, `both` or `here` means. Name the thing.

- `both tabs` → `the Admins and Roles & Permissions tabs`
- `the back button returns here` → `the Admins tab opens` (the FR covered a list,
  a tab and a details page)
- `the Role list` was misread because the same document called a table `the
  Admins list`. A dropdown has options; a table is a list.

### 4. One name per thing, one place per fact

- Names match the UI letter for letter. The column is Status, so the SRS never
  says `account state`. One verb per action — never `narrows` here and `filters`
  there.
- A fact is stated once. Elsewhere, link to it (`See BR-04`). Where a sentence
  cannot make sense without the fact, reuse its exact wording.
- A fact belongs to the thing that owns it: permissions belong to the role, not
  the admin holding it.
- The document agrees with itself: an FR whose actor is Full Access Admin does not
  open `An admin can …`.

### 5. Say the whole fact

- Name the actor, the object and the recipient: `grant portal access to an
  existing user`, not `grant portal access`.
- Give a status its consequence, not only its cause: `Pending — invited, cannot
  sign in yet`.
- Where two things are easily confused, say what each does not affect: revoking
  portal access leaves door access untouched, and revoking door access leaves
  portal access untouched.
- One concrete example beats a second abstract sentence — use Ali where the rule
  has a part the reader will get wrong.

### 6. Describe it plainly

An SRS describes what the product does, in the present tense, in plain words.

- Describe, don't instruct: `The admin can schedule a notification`, not `Add a
  Notification section`.
- Present tense, no hedging: `The system sends`, not `shall send`, `will send` or
  `should send`. The house verbs are in `house-style.md`.
- The short common word, never slang or a fancier synonym: `sends`, not `blasts`;
  `grants`, not `confers`. The style gate blocks the house's banned words.
- Behaviour, not implementation: no file paths, routes, code or component names.

### 7. Easy to read

- One idea per sentence. An aside in the middle of a sentence, or two ideas joined
  by a semicolon, makes the reader hold half a sentence; make two sentences.
- Three or more actions or names line up as bullets, or open the text as its
  scope — not in the middle of a sentence.
- Delete what restates a heading, a table beside it or another section.
- Purpose and perspective paragraphs: two sentences at most.

*Worked example — a rewrite that fixed the meaning and lost the reader:*

> Original request: `Add this Notification section to all Details pages to give the
> admin option whether to blast the notification to the user. The system shall
> automatically send the respective notification to the selected user accounts on
> the configured date & time. Apply to all modules: Home Services, Community
> Features, Banners, Promotions, and Vouchers.`
>
> First rewrite (exact, but hard): `On the Details page of a Home Services,
> Community Features, Banners, Promotions or Vouchers item, the admin can schedule
> a notification about the item. The admin selects the users who receive it and
> sets a date and time; at that date and time, the system sends the notification
> to each selected user.`
>
> Passed: **Notification** — on the Details page of every Home Services, Community
> Features, Banners, Promotions and Vouchers item.
> - The admin can schedule a notification about the item.
> - The admin selects the users who receive it and sets a date and time.
> - At that date and time, the system sends the notification to each selected user.

---

## Reference: what goes where

Read the part you are writing.

### Sections

- **1.1 Purpose** starts `This document specifies …`; **3.1 Purpose** starts
  `To …`. One sentence each.
- **1.2 Scope** — what is covered, what this document defines outside the module,
  and what is left to another document (name it).
- **One FR per feature or behaviour**, with its own screens, data model and
  business rules. A flow diagram only where the flow branches or changes state.
- **Data model** whenever the module owns records. Say which values are derived
  and name their inputs. How the inputs combine is stated once — in the data model
  if one sentence says it, otherwise in a decision table, and the data-model row
  says `Derived — see BR-NN`.

### The FR (match the reference FR in `house-style.md`)

| Part | What it holds |
| --- | --- |
| **Claim** | What the actor can do, in on-screen order, including row actions — then at most one sentence for the limit the reader asks about next. Nothing the screen does not show. |
| **Main steps** | Actions only, one verb each, as few as possible. Link other FRs (`FR-05`) instead of re-describing them. An optional step starts `Admin may …`. No toast text or counts. Two flows become two bold UPPERCASE headings, each with its own list. |
| **Postcondition** | The new state after the main steps, in one sentence. `—` for a view-only FR. |
| **Alternate paths** | A different valid route that ends in a result — Cancel, an empty list, Save disabled because nothing changed. |
| **Error paths** | The user is stopped — invalid or missing input, no permission, a blocked action — and nothing is saved. Left out when there are none. |
| **Screens** | Several screenshots form one carousel. |

*Claim — failed review:* `can give an existing user portal access under an admin
role, and can change the role an admin already holds. On an admin who already
holds access, only the role can be changed.` *Passed:* `can grant portal access to
an existing user by giving them an admin role, and can later change which role an
admin holds. An admin's name and email are changed in the Users module, not on the
Admins tab.`

### Paths

- Shape: `Condition → what the user sees.` One situation per path; two symptoms on
  two screens are two paths.
- A path belongs to one FR. If the sentence could appear under a second FR, it is a
  business rule.
- A path and a rule pair when the rule states the law and the path shows it on
  screen (`an end date is required` / `the field is outlined in red`). When the
  path only repeats the rule, delete the path and link the rule.
- A failure the prototype cannot show is the agreed behaviour, or not yet settled.

*Failed review:* `The signed-in admin holds a custom role → Full Access Admin is not
offered in the Role field, and the Edit admin icon on a Full Access Admin's row is
disabled.` (two symptoms, ambiguous) *Passed:* `Ali holds a custom role → Full
Access Admin is hidden from the Role options.` and, separately, `Ali holds a custom
role → Edit admin is disabled on every row whose Admin Role is Full Access Admin.`

### Business rules

- A constraint, default, limit, derivation or open decision true across the module,
  named for what it governs.
- A status or enum is one rule, a per-value list: `<b>Value</b> — cause; effect.`
  When the value is worked out from two or more inputs, the list keeps each value's
  effect and a decision table below it shows how the value is worked out.

### Decision tables

For a result that two or more inputs determine together.

- Open with the result: `Whether a credential opens a door:`. Inputs first, result
  last, using the UI's values (`Enabled`, `Pending`), never `True / False`.
- Every combination is covered by exactly one row. `Any` merges rows (never `—`).
  One outcome per cell.
- Every row has a source. An undecided row says `Not yet settled` and who settles
  it; a missing or unknown input (reader offline, no schedule) gets its own row.
- Most common case first, `Not yet settled` rows last.
- A table about one module is a business rule there. A table whose inputs come
  from several modules is stated once, in the document that explains how the
  modules fit together; each module SRS links to it.

### Glossary

- An entry defines a thing: `A <category> that <what sets it apart>.` plus at most
  one sentence that stops a misreading. `Admin — A user who operates the portal.
  Every admin is also a user in Users.`
- Not behaviour, a constraint or a field's values — those are FRs and rules.
- Every term a new user admin could not work out on their first day gets an entry.

---

## Updating these rules

A correction is a lesson, not automatically a new rule.

1. **Find the principle it belongs to.** Nearly every correction does. Add the
   failed and passed wording there as an example.
2. **Add a new principle only when no existing one covers it**, and remove or merge
   one if the list grows past seven.
3. **A house value** (persona, verb, banned word, notation) goes in `house-style.md`.
4. Run `python build_skill_zip.py` in the template folder, and apply the lesson to
   the SRSs `house-style.md` allows to change.
