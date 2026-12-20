# Designing the test cases

**Job:** choose the cases that prove a release's requirements, and show none is missed.
**Read:** at workflow step 2.

## Inputs

- The release note: each item is a requirement, `RN-<n>` in its order in the note.
- The URS or SRS of each module the release note touches: the FRs and business
  rules the items change, and the ones next to them that the change can break.
- The live repo at the release's tag (`documents: user-guide:` in `product.yml`
  names the repos): the routes, the screens, the messages, the permissions and each
  setting's starting value. Read the starting value from the **latest** migration
  that sets it, not the first one that added it.
- The module's last release file, if it has one: its cases are the regression set.

## Steps

1. **List the requirements.** Each release note item, and each FR and business rule
   it changes, one per line, with where it is written (the note's item, the SRS's FR).
2. **Write the cases for each requirement**, using the techniques below. Write the
   expected results now, from the requirement.
3. **Add the regression cases.** From the last release's file, keep each case whose
   module or flow the release note touches. Mark a case whose requirement the
   release removed `not actual`, saying what replaced it.
4. **Check the coverage.** Next to each requirement, its case IDs. A requirement
   with none is written into the report as not covered, with the reason (for
   example: needs a door controller).

## Techniques

Use each one that the requirement gives a reason for, not all of them every time.

| Technique | Write a case for |
| --- | --- |
| Main flow | The task done the normal way, from start to the result the requirement names |
| Required fields and limits | Each required field left empty; each limit at its edge and one past it (a name of 80 characters, then 81) |
| Invalid input | A wrong format, a duplicate (an email already used), a date in the past where only future dates are allowed |
| Permissions | The task done by a role that has the permission, and refused for a role without it. The top admin role (`top_admin_role:` in `product.yml`) is not enough on its own |
| Starting state | A new organisation, with each setting at its starting value: does the flow work, or is something off that the reader must turn on first? |
| Dependencies | A setting that works only when something elsewhere is set: the case with that thing set and with it not set |
| Change and undo | Edit, then delete or cancel: the list, the counts and anything that used the item update |
| Time | Anything with a schedule, an expiry or a time zone: just before, at, and just after the time |
| Messages | Each error and confirmation the requirement names, word for word |

## Model

| Requirement | Cases |
| --- | --- |
| RN-1: An admin can set when a temporary key expires | TC-1 (sets a time), TC-2 (a time in the past is refused), TC-3 (the key stops working after it) |
| FR-4: Only an admin with Manage Users can add a user | TC-4 (with it), TC-5 (without it: the Add User button does not appear) |
| RN-2: The door opens with a temporary key | Not covered: needs a door controller. Not run |
