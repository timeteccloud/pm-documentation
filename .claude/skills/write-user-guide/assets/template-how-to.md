# Branching and troubleshooting templates

Use these layouts when a guide has more than one path, or when readers often hit
the same problem.

---

## 1. Branching steps

Use this when the steps differ by portal, by role, or by a choice the reader makes.
The labels below show the layout only; take every label in a real guide from the code.

```markdown
## Steps

1. In the side menu, click **Users**.
2. Click **Add user**.
   *The Add user dialog opens.*
3. Do one of the following:

   ### Option A: Add one person
   1. In **Name**, enter the person's full name.
   2. In **Email**, enter their work email.

   ### Option B: Import a list
   1. Click **Import**.
   2. Select the Excel file.

4. Click **Save**.
   *The person appears in the Users list.*
```

**Branching rules:**

- Keep the shared steps in the main numbered list.
- Each path gets a `### Option A: …` subheading (or one named for where the
  path happens, such as `### In Sentritec Pass` and `### In Sentritec One`) —
  never an "if … otherwise …" sentence.
- Go back to the main list once the paths meet again.
- Mark the usual path `(Recommended)` only when the product recommends it.

---

## 2. Troubleshooting

Add this after **Steps** when readers often hit the same problem.

```markdown
## Troubleshooting

### The person did not receive the invitation email
- **Cause:** The email went to their spam folder, or the address has a typo.
- **Solution:**
  1. Open the person's profile and check **Email**.
  2. Click **Resend invitation**.
```

**Troubleshooting rules:**

- Write the heading as the reader would say it: *"I can't see the Delete
  button"*, or the exact error text the screen shows.
- Give the **Cause** before the **Solution**, in one sentence.
- Only list causes the product can produce. A cause comes from the code, the
  same as every step.
