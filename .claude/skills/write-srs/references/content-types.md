# What to write for each change

**Job:** say what to do when the product or a decision changes, and which
other places the same change reaches. **Read:** before starting any SRS work.

Find the change, do what it says, then work through **Then check**.

| The change | Do | Then check |
| --- | --- | --- |
| A module is built and has no SRS | Flow A in `SKILL.md`: read the code, draft the FR list, capture, then fill a copy of `assets/template.py` | Register it in `index.html` with `draft: true` |
| A module is planned, not built | Flow C in `SKILL.md`: the FRs and the data model together, then the logic check (`methods/logic-check.md`) | No screenshots; a flow diagram instead |
| The prototype changed: a label, a field, a screen | Flow B: check each claim against its source before changing any words | The `srs-sync` agent lists what the change made out of date. Recapture shots for draft SRSs (`screenshots.md`) |
| A business rule is added or changed | `methods/rules-and-data.md` | Run the logic check again (`methods/logic-check.md`) |
| A decision is agreed for behaviour beyond the screen | Write it, with the decision as its source (principle 1 in `writing-rules.md`) | Every FR and rule it reaches |
| Something is not decided | Write `Not yet settled`, naming the person who settles it | List it as an open question |
| A new term a reader could not work out | Add it to `products/<product>/srs/_glossary.py`, the one list every SRS shares | The glossary rule in `writing-rules.md` |
| A confirmed SRS needs a change | Only when the task names it. Change it, then give each changed part a revision note (`generator.md`, `writing-rules.md`) | Commit `changelog/<page>.json` with the page |
| The owner corrects the wording | "Updating these rules" in `writing-rules.md` | The other draft SRSs the lesson applies to |
| A new product needs SRSs | Copy `assets/house-style.example.md` to `products/<product>/house-style/srs.md` and `assets/_glossary.example.py` to `srs/_glossary.py` | The product's `CLAUDE.md` names its pages |
