---
name: write-srs
description: Write, edit or proofread a module SRS (software requirement specification) for a product (Sentritec, iNeighbour, …) in products/<product>/srs/ — a functional requirement, its business rules, diagram, screens or data model. Use for any SRS work, even a one-word change.
---

# Writing an SRS

The rules live in one place: the shared rules in `toolkit/srs/rules/`, plus each product's `srs/_template/references/house-style.md`. This skill only loads them.

## Which product

Every task is for one product under `products/`. If the task does not name it,
ask. Before anything else, read `products/<product>/product.yml`: `sources:`
names the product's source repos (read only, cloned next to this repo) and
`owner:` names the person who settles open questions. Below, `<product>` is
that folder name, and a path such as `frontend/src/…` is inside the product's
prototype repo (`sources.prototype`), not inside this repo.

## Steps

1. Read in full, before writing or changing a word:
   - `toolkit/srs/rules/writing-rules.md`
   - `products/<product>/srs/_template/references/house-style.md`
   - `products/<product>/srs/_template/SKILL.md` (workflow, flows A/B/C, document structure)
   - the methods in `toolkit/srs/rules/methods/` for the parts you are writing (the "Which method" table in that SKILL.md)
2. Follow the workflow in that SKILL.md in this conversation, so the owner can correct the wording as it goes. Edit the generator (`products/<product>/srs/gen_<module>_srs.py`), never the HTML, and only a draft SRS unless the task names a confirmed one.
3. For a new SRS or a long first draft, hand the work to the `srs-writer` agent instead; for a proofread, to `srs-proofreader`.
