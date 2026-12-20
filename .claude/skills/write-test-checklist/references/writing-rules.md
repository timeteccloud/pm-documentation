# Writing rules

**Job:** how a test case is worded.
**Read:** before writing or changing a test case (workflow step 0).

A test case is read by someone running it for the first time, often in a later
release. They must be able to run it and decide P or F without asking anyone.

## Summary

State the behaviour checked, as a fact that is true when the case passes.

**Use:** An admin cannot save a user without an email
**Not:** Check email validation

## Steps

- One action per step, starting with the verb: Go to, Click, Enter, Select, Turn on.
- Name each control by its label on the screen, letter for letter, in double quotes
  when it holds the value typed: Enter Email "qa.tc1@example.com".
- Give every value the step types or selects. A tester must not invent data.
- The last step is the action under test. Checking is the expected result's job, not a step's.

**Use:** Click Save
**Not:** Click Save and verify the user is created

## Expected results

- One result per step, in the same order, so a tester can see where a case failed.
- Say what the tester sees: the page, the message word for word, the row in the list.
  Take the message from the requirement or the live code, never from memory.
- A result is observable and has one reading. Not "works", "correct",
  "appropriate", "properly" or "successfully": say what correct looks like.

**Use:** The message "Email is required" appears under Email, and the dialog stays open
**Not:** Validation works correctly

## Actual result

- `As expected` when every expected result was seen.
- Otherwise, what was seen instead, at the first step that differed, word for word:
  the step number, what appeared and what did not.

**Use:** Step 4: the dialog closed and the user was saved with no email. No message appeared
**Not:** Failed

## Comments

For an F, the defect in one line, with its severity:
`Major: a user can be saved without an email`. For `blocked`, `not run` and
`not actual`, the reason.
