# SRS template

Four files. Two you use here, two you carry to another machine or account.

| File | What it is |
| --- | --- |
| `gen_srs_template.py` | The generator. Copy it per module. |
| `srs-template-preview.html` | What the unfilled template produces. |
| `writing-srs-skill.zip` | The same generator plus a SKILL.md that teaches the method — for another Claude account. |
| `README.md` | This file. |

## Writing an SRS

```bash
cp gen_srs_template.py ../gen_users_srs.py
cd ..
python3 gen_users_srs.py users-srs.html            # screenshots read from ui/
python3 gen_users_srs.py users-srs.html --inline   # one self-contained file to send
```

No dependencies. Python 3.8+. Fill in the DOCUMENT CONTENT block at the top of the
copy; nothing below "PAGE" needs editing. The conventions are in a comment above
that block — read them first. Sections you leave empty are skipped.

`../org-admin-dashboard-srs.html`, `../org-admin-users-srs.html` and
`../org-admin-admins-roles-srs.html` are the worked examples, with their generators
beside them. Screenshots for all three live in `../ui/`.

**Edit the generator, never the generated HTML** — otherwise the next run overwrites
your changes.

## Writing style

The generator's CONVENTIONS comment carries the full checklist, in four named
sections — **ACCURACY** (is it true?), **CLARITY** (can it be followed on one
pass?), **STYLE** (the house register, partly enforced by the build) and
**COMPREHENSION** (does the document as a whole land?). Read it before filling
content. The short version:

- **A glossary entry defines a thing**, in the shape `A <category> that <what sets
  it apart>.` plus at most one sentence preventing a misreading. Not behaviour,
  not a constraint, and never the values of an enum — those go in one business
  rule as a per-value list.
- **Alt vs business rule.** An alt belongs to one FR and says what the user sees
  when the flow diverges; a rule is module-wide and says what is always true. If
  the sentence could appear under a second FR, it is a rule. They pair legitimately
  (rule: an end date is required — alt: the field outlines in red); they duplicate
  when the alt restates the rule and shows nothing new.
- **Verify first.** Before writing a sentence about behaviour, find the line of
  code that makes it true. If you cannot point at it, do not write it. When
  editing, verify before changing the words — most review findings are not style,
  they are statements no one checked.
- One idea per sentence, concrete subject, active verb. Name the actor.
- Keep a sentence in one straight line: no aside dropped into the middle
  between commas, no second colon. Split it into two short sentences.
- Use the defined term, not a casual stand-in: users are `users`, never
  `people`. (`how each door behaves` is fine in a purpose line.)
- Formal never means Latinate. `grants` not `confers`; `cannot be changed` not
  `immutable`. Reaching for a fancier word is the most common way to break this.
- **No ambiguity.** Every pronoun resolves to one noun; every reference names
  what it points at. Cover everything before the sentence — can it still be read
  only one way?
- **Testable.** Someone who can only use the product must be able to read the
  sentence, do it, and say pass or fail without asking you. Name the trigger, the
  observable result and the boundary. A requirement no one can fail is not one.
- **Precise, not merely correct.** Which, how many, from where — `six events`, not
  `a few`; `the Admins tab`, not `the page`. Name a derived value's inputs, and
  split a sentence that is true of every case but useful for none.
- **One name per thing, one phrasing per fact.** The UI column is Status, so the
  SRS never says "account state". One verb per action, one word per relationship,
  and claims must agree with the actor they declare.
- Reuse wording the document already has. Search the FRs, glossary, business
  rules and data model before inventing a phrase for a fact already stated.
- Say the whole fact: a verb that takes a recipient needs one (`grant portal
  access to an existing user`). Attach each fact to the thing that owns it —
  permissions belong to the role, not the admin holding it.
- Cut filler added for rhythm (`again`, `and no more`, `actually`), and never
  let a heading or pronoun depend on something introduced later.

Writing to be understood — the rules above make a sentence well formed; these
make the document followable:

- Lead with the rule, follow with the exception. A reader who stops after the
  first sentence must still be right.
- Define a term where it first appears; every term a first-day user admin
  could not infer gets a glossary entry.
- Where two things are confusable, show the contrast in both directions —
  state what each one does NOT affect.
- One concrete example (Ali) beats a second abstract sentence.
- Give a status its consequence, not only its cause.
- Numbers carry their unit and boundary: `six events`, never `a few`.
- Read it as someone who has never seen the screen.
- Say what the reader can see on screen; replace metaphors (carry, hold,
  drive) with the literal action.
- Name the thing, not a loose noun for it: `the times an access level grants
  access`, not `the hours` or `weekly hours`; `doors`, not `the door record`.
  An exception `uses` a calendar's dates, never `takes its dates from` one.
- One `and` per list, before the last item (`the tab, creating, editing and
  deleting`). Separate groups inside a list with semicolons. An item with its
  own `and` counts — `access levels and their times, and doors` has two.
- Purpose and perspective paragraphs: two sentences at most.
- Three or more actions in one sentence become a bullet list.
- Bullets in one list share one shape — verb, object, place — and stay short:
  `Views a door's schedule on the door's page.`
- Delete rather than explain — a sentence that restates a heading or a
  nearby table gets removed, not compressed.
- If a sentence needs a second read, rewrite it. If you wouldn't say it to
  a colleague at the next desk, it doesn't go in.
- The module box (section 3) always opens with one or two concept figures:
  simple diagrams of the module's core relationship, drawn with real demo-data
  names in `docs/srs/_concept_figures.py`. Never a screen mock-up.
- Examples always use the same persona: **Ali Rahman**, a user in the **Finance**
  group. Short and memorable; don't invent other example names.

The worked reference for tone is the Users SRS's **FR-01 (View user list)** —
match it: an actor-led claim that inventories the screen, steps that are
actions only, "—" postconditions for view-only FRs, per-value bullet lists for
status rules (value — cause; effect), vocabulary identical to the UI, and
every fact checked against the running code.

## House rules baked into the shell

Change these in the generator only, and apply the change to every SRS at once so the
set stays consistent:

- Masthead title on one line, 22.5px in every document — the size the longest title
  (ST220926-3) needs. A script shrinks it further if a future title is longer.
- Figures, screenshots and their captions centred. A lone half-width screenshot spans
  both columns, centred, capped at 560px.
- A4-proportioned sheets, light theme only, glossary with a search box. There is no
  KIV badge: an unsettled point is written as ordinary prose, naming what is
  undecided and who settles it.
- A refresh keeps the reader's place: a script in the page saves the scroll position
  (`srs.scroll:<path>` in localStorage) and restores it on load, unless the URL has
  a `#` anchor. Every generator carries it; copy it from the template.
- A pop-up screenshot (any shot not marked `wide`) is shown at its real on-screen
  size — its pixel width divided by the capture scale of 2 — never stretched to
  fill the column.

## Using it in another Claude account

Unzip `writing-srs-skill.zip` and read its README. Shortest path: attach
`gen_srs_template.py` to the chat there and say "write the SRS for *module* using this
generator". The zip also contains a SKILL.md that can be installed as a skill where
that account keeps skills on disk.

Keep the zip in step by hand if you change the generator — it carries its own copy.
