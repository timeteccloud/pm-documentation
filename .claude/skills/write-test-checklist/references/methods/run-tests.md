# Running the tests

**Job:** run the cases in the live app safely, record what happened with evidence,
and report the defects.
**Read:** at workflow step 4, and before the report (step 6).

## Where the tests run

Only in the live environment and the demo organisation named under
`screenshots: live:` in `product.yml`. Never in a customer's organisation.

- The owner signs in first, in their own browser. The run uses that session and
  never asks for, types or stores a password. If the session is signed out, stop
  and ask the owner to sign in again.
- Before the first case, and after anything that could change it, check that the
  organisation shown on the screen is the demo organisation. If it is any other,
  stop at once and tell the owner.
- The browser tools that drive the session are named `mcp__claude-in-chrome__*`.
  Work in a new tab. Never click a control that opens a browser alert or confirm
  dialog of the browser itself (as opposed to the app's own dialog): it stops the
  tools from working until the owner closes it.

## Ask first

List these in the plan (workflow step 3) and run them only when the owner
approves each one, for this run:

- anything that reaches the physical site: unlocking a door, a lockdown, a roll call
- anything that reaches a real person: an email, a notification, an invitation
- changing an organisation-wide setting, even one the run will put back
- deleting or editing data the run did not create

A case the owner does not approve is `not run`, with the reason.

## Data and settings

- Name everything a test creates so it can be found and removed: the prefix `QA`,
  then the case ID (`QA TC1`, `qa.tc1@example.com`). Use `example.com` addresses only.
- Before changing a setting, write down its value. Put it back after the case,
  even when the case fails.
- After the last case, delete what the run created, and check that the lists
  (users, keys, doors) show what they showed before the run.

## For each case

1. Check its precondition. If it cannot be met, the case is `blocked`; say why.
2. Do each step as written. Do not improvise around a fault: where the app differs
   from an expected result, stop the case there.
3. Take the evidence screenshot at the step that decides the result: the expected
   result seen, or the first one not seen. Take it with the screenshot action and
   `save_to_disk`, then copy the saved file to
   `products/<product>/qa/<module>/evidence/<release>/TC-<n>.png`. Before taking it, blur on
   the page (a CSS `filter: blur` through the page script tool) any other
   organisation's name and any personal data beyond the run's own `QA` data, and
   remove the owner's tag from the demo organisation's name as `screenshots: live:`
   in `product.yml` says.
4. Record `actual`, `result` and `comments` as `writing-rules.md` says.
5. On an F, try it once more to confirm it is repeatable, and say in `comments`
   if it is not.

What the run cannot reach (the mobile app, a door controller, a card reader, an
email inbox) is `not run`, with the reason. Never mark a case P from the code alone.

## Defects

Each F is a defect. Grade it:

| Severity | When |
| --- | --- |
| Blocker | The user cannot finish the task, data is lost, or access is wrong: a door, a key or a permission allows what the requirement refuses |
| Major | The result is wrong, but the user can finish another way |
| Minor | The wording, the layout or a message differs from the requirement, and the task still works |

## Report

Return, in this order:

1. The release, the module and the counts: P, F, blocked, not run, not actual,
   and the pass rate (P / (P + F + blocked)).
2. The defects, Blocker first: the case ID, the severity, one line on what is
   wrong, the steps to reproduce, the expected and the actual result, and the evidence file.
3. The requirements not covered, each with the reason.
4. What was not tested, and why (devices, approvals not given).
5. Whether the demo organisation was left as it was found, and anything that could
   not be put back.
