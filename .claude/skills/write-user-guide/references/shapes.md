# Branching and troubleshooting

**Job:** the layout for a task whose steps branch, and for its troubleshooting.
**Read:** when a task has more than one path, or readers often hit the same
problem.

Use these layouts inside a task (an h3 in a module guide, or an h2 in a Getting
started guide) when the steps have more than one path, or when readers often
hit the same problem. Both go under h4 headings, so they stay inside the task
and out of "On this page". The labels below show the layout only; take every
label in a real guide from the code.

---

## 1. Branching steps

Use this when the steps differ by portal, by role, or by a choice the reader makes.

```markdown
### Revoke temporary keys

1. In the side menu, click **Temporary Keys**.
   *The Temporary Keys page opens.*
2. Do one of the following:

   #### Option A: Revoke one key
   1. On the key's row, click the **Revoke** icon.
      *The Revoke guest key? dialog opens.*

   #### Option B: Revoke several keys
   1. Check the box at the start of each key's row.
   2. Click **Revoke** in the bar above the list.

3. Click **Revoke**.
   *The keys are no longer in the list.*
```

Model: `products/sentritec/user-guide/src/manage-temporary-keys.md`.

**Branching rules:**

- Keep the shared steps in the main numbered list.
- Each path gets a `#### Option A: …` subheading (or one named for where the
  path happens, such as `#### In Sentritec Pass` and `#### In Sentritec One`) —
  never an "if … otherwise …" sentence.
- Go back to the main list once the paths meet again.
- Mark the usual path `(Recommended)` only when the product recommends it.

---

## 2. Troubleshooting

Add this after the task's steps (and before "Good to know") when readers often
hit the same problem.

```markdown
#### Troubleshooting

**The person did not receive the invitation email**

- **Cause:** The email went to their spam folder, or the address has a typo.
- **Solution:**
  1. Open the person's profile and check **Email**.
  2. Click **Resend invitation**.
```

Model: `products/sentritec/user-guide/src/manage-users-and-user-groups.md`, "Add a user".

**Troubleshooting rules:**

- Write each problem as a bold line, the way the reader would say it: *"I
  can't see the Delete button"*, or the exact error text the screen shows.
- Give the **Cause** before the **Solution**, in one sentence.
- Only list causes the product can produce. A cause comes from the code, the
  same as every step.
