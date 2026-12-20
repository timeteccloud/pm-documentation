# Method: Behaviour

**Covers:** an FR's name, claim, trigger, preconditions, main steps,
postcondition, alternate and error paths, and its notes.
Business rules, decision tables and the data model are `rules-and-data.md`.

**Reader and job:** a developer builds the FR from it, and a tester writes the
test cases from it. Each reads one FR on its own, so the FR must be complete
without the rest of the document.

The principles in `writing-rules.md` apply throughout; this method does not
repeat them.

## Inputs

Read these before writing a word:

1. The module's code, for what the screen shows and does
   (its folder in the prototype; the path is under SRS references in the house style). Read the handlers and
   the functions that compute values, not only the ones that render.
2. The agreed decisions, for what the system enforces beyond the screen.
3. The FR's screenshots, open beside you.

## Steps

1. **Name the FR** with a verb phrase. **Use:** `Add user` **Not:** `User creation`
2. **Write the claim** from the screen: what the actor can do, in on-screen
   order, including row actions. Add at most one sentence for the limit the
   reader asks about next. Nothing the screen does not show.
3. **Fill in the trigger and the preconditions.** The trigger is the click or
   event that starts the FR. A precondition is a state that must be true before
   it, not a step.
4. **Walk the main flow** on the running screen and write one step per action,
   one verb each, as few steps as possible. An optional step starts `Admin may …`. Another FR's flow is a
   link (`FR-06`), not a re-description.
5. **Write the postcondition**: the new state, in one sentence. `—` for a
   view-only FR.
6. **Find the alternate paths.** For each choice the actor can make (a checkbox,
   an option, Cancel, an empty list, Save disabled because nothing changed), ask:
   does it lead somewhere valid but different? Each one is a path.
7. **Find the error paths.** For each field and button, ask: what stops the
   action (invalid or missing input, no permission, a blocked action)? Then confirm that nothing is saved. If the action still goes through,
   it is an alternate path.
8. **Place each path** by the routing in `rules-and-data.md` (step 4): a case
   that would still be true on a different screen is a business rule, not a
   path. If a path only repeats a rule, delete it and link the rule.
9. **Add notes** where they are needed: a note for developers after a statement
   the prototype does not match yet, and a note for readers for a limit no reader
   may miss.

## Shape

| Part | Form |
| --- | --- |
| Name | `FR-NN` and a verb phrase |
| Claim | Two or three sentences |
| Main steps | Numbered, one action each; two flows are two bold UPPERCASE headings, each with its own list |
| Postcondition | One sentence, or `—` |
| Path | `Condition → result.` One situation per path (see below). No error paths → the row is left out |
| Screens | Several screenshots form one carousel |
| Note for developers | `<blockquote class="dev-note"><b>Note for developers:</b> what is missing. What to add, and where.</blockquote>` |
| Note for readers | `<blockquote class="reader-note"><b>Note:</b> …</blockquote>`, one or two per document |

**A path** is `Condition → result.`, with the arrow written `{B}` in the generator.

- **Condition** — the state or action that makes this path differ from the main
  steps. **Use:** `No group is selected` · `Ali holds a custom role`
- **Result** — what the actor sees, then what the system saves, sends or refuses.
  Not "what the user sees": the actor is usually an admin, and a user is someone
  else.
  - Alternate path: a valid result. **Use:** `→ the user is created without access to any door.`
  - Error path: nothing is saved. **Use:** `→ the field is outlined in red and nothing is created.`

## Model

**Users SRS, FR-02 Add user** (`products/sentritec/srs/gen_users_srs.py`, `'fr2'`). Read it
before writing an FR with a form. It shows optional steps (`Admin may …`), an
alternate path for each checkbox, error paths that end `nothing is created`,
and links to FR-06 instead of describing the invitation again.

For a view-only FR, the model is **FR-01 View user list** in the same file.

## Rules

Only the rules this method adds to the principles.

- The claim's limit sentence answers the question the reader asks next.
  **Use:** `An admin's name and email are changed in the Users module, not on the Admins tab.`
  **Not:** `On an admin who already holds access, only the role can be changed.`
- Main steps are actions only. **Not:** toast text · counts
- A step gives the location before the action. **Use:** `On the Admins tab, the admin clicks Add.`
- A flow of one step is a bullet, not a numbered list.
- Two symptoms on two screens are two paths.
  **Use:** `Ali holds a custom role → Full Access Admin is hidden from the Role options.` and, separately, `Ali holds a custom role → Edit admin is disabled on every row whose Admin Role is Full Access Admin.`
  **Not:** both in one path
- A path and a rule pair when the rule states the law and the path shows it on screen (`an end date is required` / `the field is outlined in red`). A path that only repeats a rule is deleted, and the rule is linked.
  **Not:** `Ali holds a custom role → every permission his own role does not grant is disabled.` (repeated BR-08 and BR-22; nothing was refused)
- A failure the prototype cannot show is the agreed behaviour, or `Not yet settled`.
- A note for developers sits right after the statement it concerns. **Use:** `Note for developers: the role editor does not list a Roll Call permission yet. Add it under Reports in Roles & Permissions.`
- A note for readers is short and plain.
  **Use:** `Note: This list shows only people the system has recorded. Wardens must still check every floor.`
  **Not:** `The roll call list shows the people the system has recorded. It does not replace a physical sweep of each floor by the wardens.` (formal words)
- A note is not a revision note. `--note` goes in the revision history, not on the page.
- A fact the reader can act on is a business rule, not a note for readers.

## Done when

- A tester could write a pass/fail test from every step and every path, without
  asking anyone.
- Every choice and every field on the screen has been asked "what if?" in steps
  6 and 7.
- No sentence in this FR could belong to another FR.

## For the style gate

These rules are mechanical. Once the style gate checks them, they come off this
page:

- A path contains `→` (the `{B}` arrow in the generator).
- The postcondition is one sentence, or `—`.
- An error path ends with nothing saved (`nothing is created`, `nothing is saved`).
