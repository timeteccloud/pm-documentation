# Method: Logic check

**Covers:** whether a module's behaviour holds up in every situation: its
business rules, its flows and the states they leave a person or a thing in.
Wording and sources are `writing-rules.md`. How a rule is written is
`rules-and-data.md`.

**Reader and job:** the decision owner in the house style. The check finds gaps
and proposes fixes; the decision owner settles them. A design can read well, cite
every source, and still leave a person in no state.

**When:** on a planned module (Flow C) before the data model, and whenever a
business rule is added or changed. A proposed fix stays `Not yet settled` in the
SRS until the decision owner approves it.

## Inputs

1. **The design under check** — a proposal, or a draft SRS read through its
   generator (`products/<product>/srs/gen_<module>_srs.py`).
2. **The prototype**, when the module exists
   (its folder in the prototype; the path is under SRS references in the house style). A gap the code already
   closes is not a gap.
3. **The earlier runs** in `products/<product>/srs/logic-checks/<module>.md`, if the file exists.
4. **The settled decisions.** A point the SRS states as decided is not raised
   again, unless the decision itself leaves a case undefined.

## Steps

1. **List the states.** Every thing the rule touches, and every state it can be in.
   **Use:** `Person: not on the list · Unknown · Safe` **Not:** `a person is tracked`
2. **Walk actor × event × timing.** Each actor, each thing they can do, before,
   during and after the process.
   **Use:** `Ali taps I'm safe — before start / while running / after end`
3. **Every case ends in a defined state, for a stated reason.** No case falls
   through.
   **Use:** `Not on the list + taps I'm safe → added, Safe, "Added by check-in"`
   **Not:** the rule says what happens on the list and nothing about off it
4. **Run the traps** (below) against every rule.
5. **Test each new or changed rule against the existing ones**, in this SRS and
   in the sibling SRSs it touches. Two rules that give one case two answers are a
   gap. **Use:** `one rule: the latest event determines the status; another: Safe is
   final → which applies when Ali is Safe and then enters again?`
6. **Flag loose terms.** A term two readers could draw differently gets a
   definition, stated once.
   **Use:** `access to the site = an access level with at least one door on that site`
   **Not:** `users at the site`
7. **Simplify.** A fix per gap piles up rules. Group the cases by their answer;
   where several share an answer, one general rule replaces their rules. Prefer
   one rule with no exceptions over several special cases. Count the rules before
   and after.
   **Use:** `the latest event decides the status` **Not:** a precedence table with a row for each pair of states
   **Use:** `everyone starts Unknown` **Not:** `Safe at the start if an Exit Door was used before it, unless …`
8. **Say where each fix goes**, by the routing in `rules-and-data.md` (step 4):
   a path in FR-NN, an exception inside BR-NN, a new BR, or a decision-table row.

## Traps

- **Switched off** — a setting, toggle or permission is off. **Use:** `check-in unchecked → no prompt; Add person is the fallback`
- **Missing data** — no reader, no record, no app, no network. **Use:** `left by a door with no reader`
- **Not in the system** — a person or thing with no record. **Use:** `contractor → Add person takes a typed name`
- **Duplicate** — the same thing twice. **Use:** `already on the list → not offered`
- **Wrong input** — a mis-tap, a lie, a stale screen. **Use:** `taps I'm safe from home → added as Safe, labelled; harmless`
- **At the same time** — two processes or two actors at once. **Use:** `two sites run roll calls → one prompt per site`
- **Too late / too early** — an action after the end or before the start. **Use:** `tap after end → prompt closed; ended report never changes`
- **On the boundary** — exactly at a limit. **Use:** `starts exactly at 08:00 → counts from yesterday`
- **The safe default** — when unsure, which state protects people? **Use:** `unsure → remains Unknown, never removed silently`

## Shape

One table, most serious first, at most 20 findings:

| # | Situation | Gap | Proposed fix | Where the fix goes |

Every situation is concrete and names an actor (the house persona in
the house style). **Use:** `Ali taps I'm safe after the roll call ends` **Not:** `late check-ins`

Then:

- **Simplest rule set** — the fewest rules that close every gap, numbered, with
  the count before and after (`Rules: 25 → 5`). Map each finding to the rule that
  closes it.
- **Terms to define** — each loose term and a proposed definition.
- **Cases that already work** — one line each, so the reader sees what was covered.
- **Earlier findings** — when a log exists: closed, still open, made worse.

## Model

**`products/sentritec/srs/logic-checks/roll-call.md`** — the Roll Call runs, newest first. Its
final design shows where the checks ended: six rules, each case settled. The
entries below it show the method at work, including the simplify step
(`Rules: 25 → 5`).

## Done when

- Every state listed in step 1 is reached by at least one case, and every case
  ends in one of them.
- Every trap has been tried against every rule.
- No two rules give one case two answers.
- Every finding says where its fix goes.

## Log

Every run is saved to `products/<product>/srs/logic-checks/<module>.md`, newest first: the date,
what was checked, the findings and the simplest rule set. The next run reads it
first, so it can say which findings are closed. The logic-checker agent is
read-only; whoever runs it saves the report.
