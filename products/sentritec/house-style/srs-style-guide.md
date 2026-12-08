# SentriTec One SRS style guide

The rules for writing a SentriTec One SRS. Based on the Google developer
documentation style guide. The binding copy is `.claude/skills/write-srs/references/writing-rules.md`
and `srs.md` in this folder. If this page disagrees with them, they win.

**About the rule IDs:** the AI flags a broken numbered rule and cites its ID.
Unnumbered text is guidance only. New rules take the next free number (the highest is
G-71). Never renumber or reuse an ID. G-8 to G-17 are reserved for Google's grammar
and formatting rules.

**Google guide snapshot date:** Not yet settled. Aisyah Razali settles it.

---

## Introduction

An SRS is good when every reader can rely on it:

- **Reliable** — every statement is true and testable.
- **Consistent** — one name per thing; no two parts disagree.
- **Not repetitive** — each fact is stated once and linked elsewhere.
- **Easy to understand** — right on the first read, without seeing the screen.

When two rules disagree, this list settles which one wins.

## Audience and scope

**Readers:** developers, testers (QA), the product owner and stakeholders.
Stakeholders read sections 1 to 3 only.

**Writers:** the SentriTec product team and Claude. Every SRS is generated from
Python; nobody edits the HTML by hand.

**Covers:** the wording of every module SRS in `products/sentritec/srs/`, including a one-word fix.
The page layout rules are in `toolkit/srs/README.md`.

## About our Google base

Writers can check the Google guide for questions this page does not answer. The AI
enforces only this page.

---

## Voice and tone

Plain and exact. Describe what the product does, in the present tense, in the short
common word. Formal does not mean complicated.

**Final check:** would a developer, a tester and a stakeholder each understand it
correctly on the first read? If not, it is not done.

- **G-1:** No exclamation points.
- **G-2:** Contractions: not yet settled. Aisyah Razali settles it. The confirmed
  SRSs use none.
- **G-3:** No "please". **Use:** "The admin clicks Save." **Not:** "Please click Save."
- **G-26:** Present tense, no "shall", "will" or "should". **Use:** "The system sends."
  **Not:** "The system shall send."
- **G-27:** Describe, don't instruct. **Use:** "The admin can schedule a notification."
  **Not:** "Add a Notification section."
- **G-28:** Say who does what, not what something "means". **Use:** "The admin edits the
  role and unchecks the permission." **Not:** "Withholding it means unchecking it."
- **G-29:** No file paths, routes, code or component names.

---

## Word list

- **G-4:** Use the terms in the tables in this section.
- **G-5:** No filler: "simply", "easily", "just", "basically", "actually",
  "obviously", "of course". **Use:** "Run the import." **Not:** "Simply run the import."
- **G-6:** No time anchors: "currently", "at present", "is now available". A UI
  label keeps its words. **Use:** "Send invitation mailer now". "New" meaning "did not
  exist before" is fine. **Use:** "new users".
- **G-7:** "Click", not "click on".
- **G-30:** One verb per control: **clicks** a button, link or icon · **selects**
  an option or row · **checks** a checkbox · **toggles** a switch.
- **G-31:** **hidden** = the user cannot reach it. **disabled** = the user sees it
  but cannot use it.
- **G-32:** The style gate blocks these words:

  | Don't use | Use |
  | --- | --- |
  | picks, chooses, ticks, reads | clicks / selects / checks / toggles |
  | badge, stamped, withdraw | revoke, or the literal action |
  | set up | sign in |
  | decides | determines |
  | stays | remains |
  | carries, lives on, sits, follows, leads | has, contains, belongs to, shows, applies to |
  | confers, immutable, utilise, commence, ascertain | grants, cannot be changed, use, start, check |
  | as described below, as shown below | a link to the FR or BR |

- **G-33:** The short common word. **Use:** "sends", "grants". **Not:** "blasts", "confers".
- **G-34:** UI names letter for letter. **Use:** "Status". **Not:** "account state".
- **G-35:** State words match the UI. **Use:** "enabled", "disabled". **Not:** "on", "off".
- **G-36:** A dropdown has options; a table is a list.

| Term | Use | Don't use |
| --- | --- | --- |
| Product | SentriTec One | — |
| Example person | Ali Rahman, a user in the Finance group (he/him) | any other name |
| Open point | Not yet settled, naming who settles it | TBD, KIV, TBC |
| Empty value | — | N/A, None |

---

## Grammar and mechanics

- **G-37:** One idea per sentence. Split a semicolon or a mid-sentence aside into
  two sentences.
- **G-38:** No "it", "both" or "here" that could mean two things. **Use:** "the Admins
  and Roles & Permissions tabs". **Not:** "both tabs".
- **G-39:** Name the actor, object and recipient. **Use:** "grant portal access to an
  existing user". **Not:** "grant portal access".
- **G-40:** Give a status its consequence. **Use:** "Pending — invited, cannot sign in yet".
- **G-41:** For two things easily confused, say what each does not affect.
  **Use:** "Revoking portal access leaves door access untouched."
- **G-42:** Use the UI's word for the action. **Use:** "unchecks an admin to remove their
  admin access". **Not:** "unchecks an admin to take it away".
- **G-43:** Numbers have units; limits have boundaries. **Use:** "six events", "after
  three letters". **Not:** "a few", "when enough is typed".
- **G-44:** Items in one list share one subject and one direction.
- **G-45:** For a value that never changes, write "always".

## Formatting

- **G-46:** Three or more items go in bullets. Exception: an enum of up to three
  values in a Type cell, written `(A · B · C)`.
- **G-47:** If a sentence gives a count, number the list.
- **G-48:** Main fact first, then exceptions as bullets.
- **G-49:** For a thing with kinds, give each kind one example, not every member.
- **G-50:** Purpose and perspective paragraphs: two sentences at most.
- **G-51:** Delete what repeats a heading, a nearby table or another section.
- **G-52:** Paths read `Condition → what the user sees.`
- **G-53:** IDs: `FR-01`, `BR-01`. BR numbers run on across the whole document.
- **G-54:** An empty value is `—`.

---

## Writing an SRS

### Sources

- **G-55:** Every statement has a source:
  - **The screen** (columns, labels, defaults) → the prototype's code.
  - **What the system enforces** (door access, precedence) → the decision agreed
    with Aisyah Razali.
  - **A screen not built yet** → the wireframes in `knowledge-base/`.
- **G-56:** If the code and a decision disagree about the screen, follow the code
  and report the gap.
- **G-57:** If nothing is decided, write "Not yet settled. Aisyah Razali settles
  it." Never guess.

### Sections

- **G-58:** 1.1 Purpose starts "This document specifies …". 3.1 Purpose starts
  "To …". One sentence each.
- **G-59:** 1.2 Scope says what is covered and names the document that covers the
  rest.
- **G-60:** One FR per behaviour, named with a verb. **Use:** "Add a user". **Not:** "User
  creation".

### The FR block

Model every FR on FR-01 (View user list) in the Users SRS.

- **G-61:** Each part holds one thing:

  | Part | Holds |
  | --- | --- |
  | Claim | What the actor can do, in on-screen order, plus at most one sentence on the main limit. |
  | Main steps | Actions only, as few as possible. Link other FRs. No toast text. |
  | Postcondition | The new state, in one sentence. `—` if view-only. |
  | Alternate paths | Another valid route with a result: Cancel, empty list. |
  | Error paths | The user is stopped and nothing is saved. Left out if none. |

- **G-62:** A postcondition names the column that shows the result. **Use:** "Its Last
  Modified shows the admin who saved it, with the date and time."
- **G-63:** The document agrees with itself: the FR's actor is the actor in its text.

### Paths

- **G-64:** One situation per path.
- **G-65:** A path that fits two FRs is a business rule.
- **G-66:** A path that only repeats a rule is deleted; link the rule.

### Business rules and decision tables

- **G-67:** A rule's title names what it governs. **Use:** "Deleting a role that admins
  hold". **Not:** "Deleting a held role settles what happens to its admins".
- **G-68:** A status is one rule, one line per value: **Value** — cause; effect.
- **G-69:** A decision table opens with its result, puts inputs before the result,
  and uses UI values, not True / False.
  - Each combination appears in exactly one row. Merge rows with `Any`.
  - A missing input gets its own row.
  - Common case first; `Not yet settled` last.

### Data model and glossary

- **G-70:** List every field the record holds, one sentence each, linking its rule.
  **Use:** "The role may see the feature. See BR-09." Mark derived fields **Derived**.
- **G-71:** A glossary entry defines a thing in one sentence, plus at most one that
  prevents a misreading. **Use:** "Admin — A user who operates the portal. Every admin is
  also a user in Users."

---

## Writing procedures

In an SRS, procedures are an FR's main steps.

- **G-18:** Number the steps. A single step takes a bullet.
- **G-19:** Location before action. **Use:** "On the Admins tab, the admin clicks Add."
- **G-20:** One action per step. **Use:** "Admin clicks Save." **Not:** "Admin clicks Save, and
  then clicks OK."
- **G-21:** Name the actor in each step. **Use:** "Admin clicks Save." **Not:** "Click Save."

## Content types and templates

Every SRS has the same three sections: 1 Introduction · 2 System Overview ·
3 Module Specification. Each FR has: name, claim, diagram (only if the flow
branches), spec table, screens, data model, business rules.

| Writing… | Source of truth | Screenshots |
| --- | --- | --- |
| A built module | the code and agreed decisions | real, from the app |
| An edit | the same | recaptured if the UI changed |
| A module not built yet | the SRS itself | none |

## Accessible writing

- **G-22:** Every diagram gets one sentence of alt text.
- **G-23:** Name the element, not its colour or position. **Use:** "Save". **Not:** "the green
  button", "the panel on the right".
- G-16 applies here too: link text says where the link goes.

## Inclusive language

- **G-24:** Use "they" for anyone unnamed. Ali is "he".
- **G-25:** No ableist or violent idioms. **Use:** "confirmation check". **Not:** "sanity check".

---

## Ownership and updates

**Owner:** Aisyah Razali.

**Review cadence:** Not yet settled. Aisyah Razali settles it.

**To propose a change:**

1. Add the failed and passed wording under the rule it belongs to.
2. Add a new rule only if no rule covers it.
3. Make the same change in `.claude/skills/write-srs/references/writing-rules.md`
   or `srs.md` in this folder.
4. Apply it to every draft SRS.

**Revisiting:** a confirmed SRS (not `draft: true` in `docs/index.html`) is frozen
unless Aisyah names it. New rules apply to drafts only. Glossary changes apply to
every SRS.

---

## Decision log

| Date | Decision | Rule | Why |
| --- | --- | --- | --- |
| 2026-10-27 | "just" is banned in every sense. | G-5 | The style gate blocks every "just". |
| 2026-10-27 | No "shall". | G-26 | "Shall", "will", "should" read as hedging. |
| 2026-10-27 | Steps name the actor instead of giving commands. Replaces Google's G-21. | G-21 | An SRS has several actors; a tester needs to know who acts. |
| 2026-10-27 | One action per step, with no "and then". Narrows Google's G-20. | G-20 | Each step is one thing a tester can check. |
| 2026-10-27 | UI labels and "new" (did not exist before) are exempt from G-6. | G-6 | UI names must match the screen. |
| 2026-10-27 | Ali is "he"; anyone unnamed is "they". | G-24 | One named persona in every example. |
| 2026-10-27 | Only four UI verbs. | G-30 | A tester knows which control a step means. |
| 2026-10-27 | Open points say "Not yet settled". No KIV badge. | G-57 | A guess gets built as if it were a decision. |
| Open | Contractions. | G-2 | Not yet settled. Aisyah Razali settles it. |
