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

The generator's CONVENTIONS comment carries the full checklist ("WRITING FOR
READABILITY") — read it before filling content. The short version:

- One idea per sentence, concrete subject, active verb. Name the actor.
- Formal never means Latinate. `grants` not `confers`; `cannot be changed` not
  `immutable`. Reaching for a fancier word is the most common way to break this.
- Reuse wording the document already has. Search the FRs, glossary, business
  rules and data model before inventing a phrase for a fact already stated.
- Say the whole fact: a verb that takes a recipient needs one (`grant portal
  access to an existing user`). Attach each fact to the thing that owns it —
  permissions belong to the role, not the admin holding it.
- Cut filler added for rhythm (`again`, `and no more`, `actually`), and never
  let a heading or pronoun depend on something introduced later.
- Say what the reader can see on screen; replace metaphors (carry, hold,
  drive) with the literal action.
- Purpose and perspective paragraphs: two sentences at most.
- Three or more actions in one sentence become a bullet list.
- Delete rather than explain — a sentence that restates a heading or a
  nearby table gets removed, not compressed.
- If a sentence needs a second read, rewrite it. If you wouldn't say it to
  a colleague at the next desk, it doesn't go in.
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
- A4-proportioned sheets, light theme only, glossary with a search box, KIV highlighted
  amber wherever it appears.

## Using it in another Claude account

Unzip `writing-srs-skill.zip` and read its README. Shortest path: attach
`gen_srs_template.py` to the chat there and say "write the SRS for *module* using this
generator". The zip also contains a SKILL.md that can be installed as a skill where
that account keeps skills on disk.

Keep the zip in step by hand if you change the generator — it carries its own copy.
