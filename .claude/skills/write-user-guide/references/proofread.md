# Proofreading a guide

**Covers:** checking a written guide, or one task in it, against the product's
code and these rules, and proposing a rewrite for each problem found.

**Reader and job:** the product's owner reads the findings and decides which to
apply. A proofread does not edit the guide.

## Inputs

Read these in full before you check a word:

1. `writing-rules.md` and `format-rules.md`.
2. The product's house style, `products/<product>/house-style/user-guide.md`.
3. `markdown.md`, for the Markdown the builder reads.
4. The guide's Markdown (`products/<product>/user-guide/src/<slug>.md`), not
   the built HTML. Report locations as Markdown line numbers.

Check `products/<product>/index.html`. If the guide is confirmed (no
`draft: true`), say so at the top: findings are for information only, because a
confirmed guide is changed only when the owner names it.

Do not run the builder. Running it rewrites the HTML.

## Steps

The first two passes find the errors that matter most. Spend most of your effort
there.

1. **Source** (principle 1). Check out and pull the branches under `branches:`
   in `product.yml`, then check each step against the code of the repos under
   `documents: user-guide:`. Flag:
   - a label, menu path or field the code does not have, or spells differently;
   - a required field or a default that differs from the code;
   - a result the code does not produce;
   - a step for a feature that is not built;
   - a role that cannot do the task, where the guide says it can.
2. **Repeats and contradictions** (principle 5). The same task explained in
   two guides. A name that differs from the module's SRS or a sibling guide. A
   screenshot or figure that disagrees with the text.
3. **Reading** (principles 3 and 4). Read each task as someone who has never
   seen the product, jumping straight to it from the side menu. Flag:
   - a step with two actions, or one that does not start with its verb;
   - a dialog's fields written as separate steps instead of sub-steps;
   - a task opening that lists the steps instead of saying what happens;
   - a label not in bold, or not spelled letter for letter as the screen spells
     it;
   - a step whose result is not obvious and is not given on its own line, or a
     result that only repeats the label just clicked;
   - a permanent delete or loss of access with no **Warning:** callout, or a
     Warning placed after the step it is about;
   - a task that leaves the reader something to do, with no **Next:** line;
   - a Troubleshooting cause that runs several messages into one sentence;
   - an `it`, `this` or `they` that could point at two things;
   - a link to a task heading that does not exist;
   - an internal term or a developer's word where the reader's word exists.
4. **Mechanics** (`format-rules.md`, `markdown.md`). Parts, headings and the
   shape of a step; the front matter and Markdown the builder reads; which
   screenshots the guide has (`screenshots.md`): a shot that is not worth it,
   or a control the words cannot point to with no shot. Grep the guide for
   each pattern in the `style-gate` blocks of `writing-rules.md` and the
   product's house style; the gate itself only runs when the builder does. A
   line ending in `<!-- guide-style: ok -->` is a deliberate exception.

Do not flag taste. Every finding names the principle or rule it breaks. If you
cannot name one, leave the finding out.

## Shape

A table ranked most serious first: source errors, then contradictions, then
reading, then mechanics.

| # | Where (Markdown line, task) | Problem (the principle or rule it breaks) | Current text | Proposed text |

Keep each proposed rewrite in these rules: second person, present tense, one
action per step, UI names exact.

Then list:

- **Lessons to add**: findings that are a new kind of mistake not yet shown as
  an example in `writing-rules.md`. Give one **Use:** and **Not:** line each and
  name the rule it goes under, or say "new rule" and why no existing rule covers
  it, so the owner can approve adding it (see "Updating these rules" in
  `writing-rules.md`).
- **Same issue in other drafts**: other draft guides (`draft: true`) where the
  same pattern appears, with file and line.

Report at most 40 findings. If there are more, say how many are left and which
kinds they are.

## Done when

- Every step in the part checked was compared with the code.
- Every finding names a principle or rule and has a proposed rewrite.
- A confirmed guide is marked as such at the top.
