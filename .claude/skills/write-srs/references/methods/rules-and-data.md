# Method: Rules and data

**Covers:** an FR's business rules, decision tables and data model.
What the actor does on screen is `behaviour.md`. Whether the rules hold up in
every situation is `logic-check.md`.

**Reader and job:** a developer builds the logic from it, and a tester checks the
cases it covers. A business rule is a law of the module: it is true on every
screen, so a reader trusts it without checking the screen.

The principles in `writing-rules.md` apply throughout; this method does not
repeat them.

## Inputs

1. The functions that compute values, decide states or refuse an action, not
   only the ones that render. Derived values, defaults and precedence are where
   rules go wrong.
2. The agreed decisions, for what the system enforces beyond the screen.
3. The editor that saves each record, every pane of it. The data model lists what
   the record holds, not only what its list shows.
4. `products/<product>/srs/logic-checks/<module>.md`, if it exists: decisions already settled.

## Steps

1. **List the records the FR owns** and every field each one holds, from the
   editor that saves it.
2. **Write the data model**: one row per field. A thing and its state share one
   row.
3. **Find the rules.** Every constraint, default, limit, derivation or open
   decision that is true across the module is a rule. Ask of every record and
   field:
   - its default, including one the screen does not show;
   - its limit, and what happens exactly at it;
   - whether it must be unique, and across what;
   - which rule wins when two apply;
   - what happens to it, and to what links to it, on delete;
   - what a date in the past or the future does to it.
4. **Place each edge case.** Ask: would it still be true on a different screen?
   - **No** → an alternate or error path in that FR (`behaviour.md`).
     **Use:** `No group is selected → the user is created without access to any door.`
   - **Yes, and it bends a rule** → an exception inside that rule, after its main
     fact. **Use:** `A user whose end date has passed is Inactive even if they were never invited.`
   - **Yes, and it is a law of its own** → a new rule, named for the situation.
     **Use:** `Groups are only ever added`
   - **Yes, and two or more inputs decide it** → a row in a decision table.
5. **Name each rule for what it governs.** **Use:** `Deleting a role that admins hold`
   **Not:** `Deleting a held role settles what happens to its admins`
6. **Write each rule's main fact first**, then its exceptions as bullets.
7. **A status or enum is one rule**: a per-value list, each value with its cause
   and its effect. Then say what the status does not change.
8. **Two or more inputs decide one result → a decision table.** The rule keeps
   each value's effect; the table shows how the value is worked out.
9. **Link, do not restate.** A data-model row gives the meaning in one sentence
   and links the rule. A rule another FR needs is linked from that FR.
10. **Run the logic check** (`logic-check.md`) on the rules, and settle its gaps
    with the decision owner before the document goes further. Run it again
    whenever a rule is added or changed.

## Shape

**Data model** — one table per record: Field · Type · Required · Default · Rules.

- Types in plain words: Number · Text · Date · Date and time · Yes / No · Choice ·
  List · Link to <record>.
- An enum of two or three values stays in the Type cell as `(A · B · C)`; a longer
  one goes in the Rules cell as bullets.
- A derived field says `Derived — see BR-NN`, or how it is derived if one sentence
  says it.

**Business rule** — `BR-NN`, numbered across the whole document, and a title.

- Status or enum: `<b>Value</b> — cause; effect.`, one bullet per value.
- Default and who changes it, where they matter: `Default: …` · `Changed by: …`.

**Decision table** — for one result that two or more inputs decide together.

- Open with the result: `Whether a credential opens a door:`.
- Inputs first, result last, using the UI's values (`Enabled`, `Pending`), never
  `True / False`.
- Every combination in exactly one row. `Any` merges rows, never `—`. One outcome
  per cell.
- Every row has a source. An undecided row says `Not yet settled` and who settles it.
- Most common case first, `Not yet settled` rows last.
- A missing or unknown input (reader offline, no schedule) gets its own row.
- Inputs from several modules → the table is stated once, in the document that
  explains how the modules fit together. Each module SRS links to it.

## Model

**Users SRS** (`products/sentritec/srs/gen_users_srs.py`, `RULES`):

- **Status** (`'fr1'`): a per-value list with cause and effect, then what Status
  does not change (`Status does not change Door Access or App Access.`).
- **What a new user starts with** (`'fr2'`): a default stated in full, including
  the defaults the screen does not show.
- **A PIN is unique across the organisation** (`'fr5'`): the main fact, then one
  bullet per case.

There is no decision table in a confirmed SRS yet. Until there is, follow Shape.

## Rules

Only the rules this method adds to the principles.

- The data model lists everything the record holds.
  **Use:** a Privacy & Personal Info row beside Modules **Not:** only the list columns (the role editor sets Privacy & Personal Info on a pane of its own)
- A thing and its state share one row.
  **Use:** one `Module` row, default `Enabled`, whose rules list the modules and say what a disabled module does **Not:** a `Module` row and a separate `Module enabled — Yes / No` row
- A status gives its consequence and says what it does not change.
  **Use:** `App Access does not change Status: a user whose app access is revoked after signing in remains Active.`
- An undecided rule says `Not yet settled` and names who settles it. Never a guess that reads as a decision.

## Done when

- Every field the editor saves has a data-model row.
- Every rule is true on every screen of the module, and a tester could test it.
- Every decision table covers every combination of its inputs, once.
- Every edge case has one home: a path, an exception inside a rule, a rule, or a
  table row. None is written in two places.
- The logic check has been run, and its report is saved to
  `products/<product>/srs/logic-checks/<module>.md`.

## For the style gate

These rules are mechanical. Once the style gate checks them, they come off this
page:

- A decision-table cell does not say `True`, `False` or `—`.
- A data-model Type is one of the plain-word types.
- BR ids are continuous across the document.
