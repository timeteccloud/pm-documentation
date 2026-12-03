---
name: writing-user-guide
description: Write, edit or proofread a task-based user guide for a product (Sentritec, iNeighbour, …) (help article, how-to, walkthrough) in products/<product>/user-guide/. Use for any user guide work, even a one-word change.
---

# Writing a user guide

The rules live in one place: the shared rules in `toolkit/user-guide/rules/`, plus each product's `house-style.md`. This skill only loads them.

## Which product

Every task is for one product under `products/`. If the task does not name it,
ask. Before anything else, read `products/<product>/product.yml`: `sources:`
names the product's source repos (read only, cloned next to this repo) and
`owner:` names the person who settles open questions. Below, `<product>` is
that folder name, and a path such as `frontend/src/…` is inside the product's
prototype repo (`sources.prototype`), not inside this repo.

## Steps

1. Read in full, before writing or changing a word:
   - `toolkit/user-guide/rules/SKILL.md` (principles, workflow, structure, screenshots)
   - `toolkit/user-guide/rules/style-guide.md`
   - `toolkit/user-guide/rules/template-how-to.md`
   - `products/<product>/house-style.md` and `products/<product>/product.yml`
2. Follow the workflow in that SKILL.md in this conversation, so the owner can correct the wording as it goes.
3. For drafting several guides at once, or a long first draft, hand the work to the `guide-writer` agent instead.
