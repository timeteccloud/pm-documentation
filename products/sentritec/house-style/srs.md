# House style — Sentritec

The values that the shared writing rules
(`.claude/skills/write-srs/references/writing-rules.md`) refer to. The writing
rules are the same for every product; this file is what a product swaps for its
own. A new product starts from `.claude/skills/write-srs/assets/house-style.example.md`.

## Product

- **Product:** Sentritec One. The app is Sentritec Pass. Lowercase t in both, in titles too.
- **Rule owner:** Aisyah Razali. A correction she makes to SRS wording is a
  lesson, added as "Updating these rules" in `writing-rules.md` says.
- **Decision owner:** Aisyah Razali settles every point written as `Not yet settled`.

## Document code

Every SRS has one, in its title: `<code> - Sentritec One - (<Module>) SRS`.
**Format:** `ST`, the date as DDMMYY, `-`, a number: `ST220926-3`.

## SRS references

An SRS draws on several references; the prototype is one of them. Which one
counts for a claim is set by principle 1, "Every statement has a source", in
`writing-rules.md`.

| Reference | Where | Source for |
| --- | --- | --- |
| The prototype | `frontend/src/features/user-admin/modules/<module>/` for a module, and the shared demo data it imports from `modules/shared/data/` | What the portal shows and does |
| Decisions agreed with Aisyah | the conversation or note where they were made. The SRS states the decision as fact: no `(agreed with …)` beside the claim, and nothing in the byline (the byline is `Prepared (by <name>) DD/MM/YYYY; Last Updated …` only) | What the system enforces beyond the screen, and anything the prototype does not yet build |
| Wireframes | `knowledge-base/` | Intended screens before the prototype builds them (Flow C) |
| Access Control Structure primer | `products/sentritec/srs/access-control-structure.html` | How the modules fit together; decision tables whose inputs come from several modules |
| Sibling SRSs | `products/sentritec/srs/` | Wording and rules to keep consistent |

## Example persona

**Ali Rahman, a user in the Finance group** (he/him). Every example in every SRS uses him.
Do not invent other example names. Where a path involves two people of the same
kind, Ali is the one acting.

## Reference FR

**The Users SRS's FR-01 (View user list)** — generator `products/sentritec/srs/gen_users_srs.py`,
page `products/sentritec/srs/org-admin-users-srs.html`. Every FR matches its tone and structure.

## Notation

One symbol per meaning:

- **`→` means condition → result**, and nothing else. It is used only in alternate
  and error paths and in the case bullets of a business rule. Written `{B}` in the
  generator. The path shape is in `.claude/skills/write-srs/references/methods/behaviour.md`.
- **`›` is a menu path:** `Settings › Admins & Roles`, `More actions › Edit`.
  Written `&rsaquo;` in the generator.
- **A hierarchy is written in words**, never with arrows: `Four levels, from largest
  to smallest: Site, Building, Floor, Door.` The concept figure shows it; the
  sentence is the fact.
- No symbol in an ordinary sentence: a claim, a step or a rule's text.
- **Requirement ids:** `FR-01`, `FR-02` …; business rules `BR-01`, `BR-02` …,
  numbered continuously across the document.
- **Empty value:** `—` (a view-only FR's postcondition, an FR with no alternate path).

## UI verbs

One verb per kind of control:

- **clicks** — buttons, links, icons and other labelled controls
- **selects / deselects** — options and rows
- **checks / unchecks** — checkboxes
- **toggles** — switches

States a tester checks for:

- **hidden** — an option or row the user cannot reach
- **disabled** — a control the user can see but cannot use

## Banned words

The style gate (`toolkit/srs/srs_style.py`) reads this block and refuses to write the page
while a match is in the document content. One rule per line:
`name :: pattern (regular expression, case-insensitive) :: what to use instead`.
A deliberate exception takes a trailing `# srs-style: ok` on its line.

```style-gate
banned UI verb :: \b(picks?|picker|ticks?|chooses?|choosing|reads)\b :: clicks / selects / checks / toggles
banned word :: \b(badges?|stamped|withdraw|withdrawn)\b :: revoke; name the literal action
"set up" :: \bset up\b :: sign in
decides :: \bdecid(e|es)\b :: determines
stays :: \bstays?\b :: remains
metaphor :: \b(carr(y|ies|ying)|lives? on|sits?|follows?|leads?|leading)\b :: the literal action (has, contains, belongs to, shows, applies to)
Latinate :: \b(confers?|immutable|utilis\w+|commence\w*|ascertain\w*)\b :: the short common word (grants, cannot be changed, use, start, check)
forward reference :: \bas (described|shown) below\b :: a link to the FR or BR
filler :: \b(actually|simply|basically|just)\b :: delete it
```

## Glossary

One shared glossary for every SRS: `products/sentritec/srs/_glossary.py`. A glossary change goes
to every SRS, confirmed ones included — regenerate every generator with `--inline`
and check that each confirmed document's diff touches only the glossary. A
glossary change is not logged in the revision history, so it needs no `--note`.

## Document status

- An SRS marked `draft: true` in `products/sentritec/index.html` is a draft. Any other SRS is
  confirmed.
- **A confirmed SRS is frozen.** Never change its generator, its HTML or its
  screenshots unless Aisyah names that document. A new rule applies to draft SRSs
  and new ones only; the glossary is the exception above.
