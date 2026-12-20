# SRS format rules

**Job:** how every SRS is put together: its sections, their order and the
shape of an FR block. **Read:** before drafting, and before adding a section or
an FR. Wording is in `writing-rules.md`; how to write each kind of section is
in `methods/`; the generator that builds the page is in `generator.md`.

## What an SRS is

One self-contained HTML page per module: numbered sections, then one printed
"sheet" per functional requirement with its own swimlane diagram, screenshots,
data model and business rules. A developer reads one FR block and has
everything for that requirement. A stakeholder reads sections 1–3 and stops.

## Sections

**1 Introduction** — 1.1 Purpose, 1.2 Scope, 1.3 Related documents.
**2 System Overview** — 2.1 Location, 2.2 User Roles, 2.3 Assumptions &
Constraints.
**3 Module Specification** — the module box with one or two concept figures,
then 3.1 Actors and 3.2 Functional Requirements.

- **1.1 Purpose** — why the module exists and for whom, in one sentence that
  starts `To …`. **Use:** `To let admins set who can open which doors, and when.`
- **1.2 Scope** — what is covered, what this document defines outside the module,
  and what is left to another document (name it). Where no document covers it
  yet, say only that it is out of scope. *Failed review:* `the Sentritec Pass
  screen where a person taps "I'm safe" … Which document specifies these two is
  not yet settled. Aisyah Razali settles it.` *Passed:* `Sentritec Pass is out of
  scope for now.`
- **1.3 Related documents** — the other SRSs and concept pages this one builds
  on, each linked, with what it takes from them. Left out when there are none.
  **Use:** `Users & User Groups SRS: who the users and user groups are.`
- **2.1 Location** — the module's place in the product, as a path from the
  portal to the page, each name as the side menu spells it. The product itself
  is not described: its name is in the title.
  **Use:** `User Admin Portal › Configuration › Sites`
- Scope, 2.3 Assumptions & Constraints and the business rules do not repeat
  each other; other places link.
- **3.2 Functional Requirements** opens with FR-01. No summary paragraph of how
  many FRs there are or what each covers; the table of contents shows that.
- **One FR per feature or behaviour**, with its own screens, data model and
  business rules.

## The FR block

In this order:

1. `FR-NN` and a verb-phrase name ("Add a user", not "User creation").
2. **The claim** — see `methods/behaviour.md`.
3. **The diagram** — a swimlane figure, only where the flow branches or changes
   state. How to draw one: `generator.md`.
4. **The spec table** — Actor · Surface · Trigger · Preconditions · Main steps ·
   Postcondition · Alternate paths · Error paths (only when the FR has one). Paths
   follow `methods/behaviour.md`.
5. **Screens** — the screenshots for this requirement, one carousel when there are
   several (`screenshots.md`).
6. **Data model** — one table per record, in the shape in
   `methods/rules-and-data.md`.
7. **Business rules** — BR-01, BR-02 ... numbered continuously across the document.
   A rule whose result depends on two or more inputs is a decision table; see
   `methods/rules-and-data.md`.

## Numbering

- FR ids are sequential, BR ids continuous across the document, and figure
  numbers match their captions.
- State names are identical across figures, tables and rules.
