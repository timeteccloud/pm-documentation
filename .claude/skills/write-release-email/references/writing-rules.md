# Writing rules: a release's client email

The reader is a client's administrator: they use the product every day and do not know
its code. They read the email to learn what changed for them, then return to work.

## Choosing changes

The release's data gives each change a `kind`. Use it as the first guide, then check
what the change does.

| Kind | Goes in when |
| --- | --- |
| `new` | Always, unless it is not yet visible to clients (turned off, or for staff only) |
| `fix` | A client could have met the problem: it showed on a screen, in a report or export, in an email, or on a device |
| `revert` | It removes something clients had in an earlier LIVE release |
| `internal` | Never: tests, documents, tidy-ups, tools and tech debt |

- A change clients cannot see (a speed-up they would not notice, a log, a check behind the
  scenes) stays out, whatever its kind.
- Two changes that do one thing for the client become one line, under the first one's key.
- When it is unclear whether a client would notice, leave the change out and ask the owner.

## A client line

**One sentence, in the present tense, from the client's side.** Say what they can do now,
or what now works as it should. Use "now" for a change in behaviour.

**Use:** A running roll call now adds people who badge in at an entrance after it has started.
**Not:** Added RollCallLateEntrantProcessor to add late entrants to running roll calls.

**Name the screen, report or button as the product spells it**, checked against the code.

**Use:** The Access Events and Denied Access reports, and Live Events on the Dashboard, now show "Unknown User" for a card or PIN that belongs to no user, instead of the card number or PIN.
**Not:** Access events now show Unknown User instead of the raw credential.

**For a fix, say what now happens, not what was wrong.** The client needs the result, not
the cause.

**Use:** Door schedules now open the door at the start time set for each day.
**Not:** Fixed a bug where the schedule worker used the wrong time zone.

**Formal, plain words.** Write as the user guides do: full sentences, "allows" not "lets",
no slang and no exclamation marks.

**Leave out** ticket numbers, PR numbers, branch names, people's names, internal names
(services, tables, jobs, code terms) and the version history of a change.

**Keep the size honest.** Describe the change as it is; do not sell it.

**Use:** Reports can now be exported to Excel.
**Not:** We are excited to introduce powerful new Excel exports!

## The fixed parts of the email

The subject ("<Product> update: <date>"), the opening ("<Product> was updated on <date>
(release <version>). Please find a summary of the changes below."), the headings, the
contact line and the sign-off are the same for every release. They are written by the
builder (`toolkit/release-notes/build_release_notes.py`); the sign-off is
`release_notes: sign_off:` in `product.yml`. Change them there, for every release, never
in one release's file.

## Updating these rules

A correction from the owner about one email is fixed in that email's file. A correction
that applies to every email goes here, as the rule to follow, with a **Use:** and **Not:**
example. Before adding a rule, check whether an existing one caused the mistake; changing
or removing it may be the fix.
