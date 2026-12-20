# House style — <Product>

<!-- A new product copies this file to products/<product>/house-style/srs.md,
     keeps every heading and replaces each <placeholder>. Sentritec's
     (products/sentritec/house-style/srs.md) is a filled-in example. -->

The values that the shared writing rules
(`.claude/skills/write-srs/references/writing-rules.md`) refer to. The writing
rules are the same for every product; this file is what a product swaps for its
own.

## Product

- **Product:** <the product's name, spelled as it is everywhere, and its apps>.
- **Rule owner:** <name>. A correction they make to SRS wording is a lesson,
  added as "Updating these rules" in `writing-rules.md` says.
- **Decision owner:** <name> settles every point written as `Not yet settled`.

## Document code

Every SRS has one, in its title: `<code> - <Product> - (<Module>) SRS`.
**Format:** <how the code is built, e.g. a prefix, the date as DDMMYY, a number>.

## SRS references

An SRS draws on several references; the prototype is one of them. Which one
counts for a claim is set by principle 1, "Every statement has a source", in
`writing-rules.md`.

| Reference | Where | Source for |
| --- | --- | --- |
| The prototype | `<folder in the prototype repo>` | What the portal shows and does |
| Decisions agreed with <decision owner> | the conversation or note where they were made. The SRS states the decision as fact | What the system enforces beyond the screen, and anything the prototype does not yet build |
| Sibling SRSs | `products/<product>/srs/` | Wording and rules to keep consistent |

## Example persona

**<Full name>, <who they are, e.g. a user in the Finance group> (<pronouns>).** Every example
in every SRS uses them. Do not invent other example names. Where a path involves
two people of the same kind, <first name> is the one acting.

## Reference FR

**<The SRS and FR every FR matches, e.g. the Users SRS's FR-01>** — generator
`products/<product>/srs/gen_<module>_srs.py`, page `products/<product>/srs/<page>.html`.
Until the product has one, use Sentritec's: `products/sentritec/srs/gen_users_srs.py`, FR-01.

## Notation

One symbol per meaning:

- **`→` means condition → result**, and nothing else. It is used only in alternate
  and error paths and in the case bullets of a business rule. Written `{B}` in the
  generator. The path shape is in `.claude/skills/write-srs/references/methods/behaviour.md`.
- **`›` is a menu path:** `Settings › <page>`. Written `&rsaquo;` in the generator.
- **A hierarchy is written in words**, never with arrows.
- No symbol in an ordinary sentence: a claim, a step or a rule's text.
- **Requirement ids:** `FR-01`, `FR-02` …; business rules `BR-01`, `BR-02` …,
  numbered continuously across the document.
- **Empty value:** `—`.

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
Start from these, and add the product's own (a misspelt product name, a word the
owner has corrected).

```style-gate
banned UI verb :: \b(picks?|picker|ticks?|chooses?|choosing)\b :: clicks / selects / checks / toggles
forward reference :: \bas (described|shown) below\b :: a link to the FR or BR
filler :: \b(actually|simply|basically|just)\b :: delete it
```

## Glossary

One shared glossary for every SRS: `products/<product>/srs/_glossary.py`, copied
from `.claude/skills/write-srs/assets/_glossary.example.py`. A glossary change goes
to every SRS, confirmed ones included — regenerate every generator with `--inline`
and check that each confirmed document's diff touches only the glossary.

## Document status

- An SRS marked `draft: true` in `products/<product>/index.html` is a draft. Any
  other SRS is confirmed.
- **A confirmed SRS is frozen.** Never change its generator, its HTML or its
  screenshots unless <rule owner> names that document. A new rule applies to draft
  SRSs and new ones only; the glossary is the exception above.
