# Logic checks — Roll Call

Newest first. Findings are proposals; decisions live in the SRS
(`products/sentritec/srs/gen_roll_call_srs.py`). Method: `.claude/skills/write-srs/references/methods/logic-check.md`.

---

## FINAL DESIGN — agreed 17 November 2026 (Aisyah)

The build and the SRS follow this section. The entries below it are the history.

### Template

Name · Site · Start Time Format (Hours Ago / Time of Day) · Start Time · Timezone ·
Entrance Doors (at least one) · Exit Doors (at least one) · Select Who To Notify ·
Allow Sentritec Pass users to mark themselves Safe. A door cannot be both an
Entrance Door and an Exit Door in one template.
- Entrance Doors step: guidance that Entrance Doors lead from outside into the site;
  a warning on each door with no exit reader: "<door> has no exit reader. People
  who leave by it stay on the list. Use a short Start Time, for example 8–12 hours."
- Exit Doors step: "Use only doors people leave by in an evacuation."
- Help text: recommend Hours Ago for sites with night shifts.
- Demo: rename "KL HQ Fire Drill" to "KL HQ Fire Evacuation"; internal doors (Finance &
  Legal Entry, Executive Suite Door) out of Entrance Door lists; Reception Door out of
  Exit Door lists.

### Rules (6)

1. **On the list** (each person once):
   - (a) inside at the start: the latest granted read at an Entrance Door, since the
     Start Time and before the start, is at its entry reader. A later granted read at
     an Entrance Door's exit reader, or a read on another site, takes the person out.
     A read made while a roll call ran on the site never takes anyone out.
   - (b) anyone read at any reader on the site, any outcome, from the start of the
     look-back to the end.
   - (c) anyone an admin adds: search users and temp key holders not on the list, or
     Add by name (name required, optional note); status Unknown (default) or Safe;
     labelled "Added by <admin> · <time>" ("Added by name" for typed names);
     removable with Remove from list.
   - (d) everyone on the list of a roll call this one ended, as Unknown, labelled
     "From <ended roll call>".
   - A roll call keeps its template's settings as they were at its start.
2. **Status** = the latest event by when it happened, from 10 minutes before the start
   to the end, never before the moment an admin ended the site's last roll call. No
   event → Unknown.
   - Granted read at an Exit Door's exit-side reader → Safe
   - I'm safe (app) / Mark Safe → Safe
   - Any other read on the site, any outcome → Unknown
   - I'm not on site (app) / Mark not on site → Not on site
   - Mark Unknown → Unknown
   - App events only when check-in is ticked; marks, taps and added rows count only
     on their own roll call; prompts close when their roll call ends. Every event is
     kept with source, time happened and time arrived.
3. **Order:** Unknown, Not on site, Safe; within each, most recently seen first; never
   seen last. Applied when the list opens, the view or a filter changes, and on
   Refresh; a row marked in between remains where it is, showing its new status and
   Undo.
4. **One running roll call per site**, checked at the moment one starts. Only an admin
   ends a roll call. Emergency outranks Drill:
   - an Emergency started while a Drill runs ends the drill at once ("Ended by an
     emergency roll call"); Run first confirms: "Start an emergency roll call?
     <template> drill ends.";
   - Run as drill is disabled while an Emergency runs on the site;
   - the same type shows: "<template> is running · Since <date, time> · by <admin> ·
     <n> Safe · <n> Unknown · Starting a new one ends it." [Start new] [Open];
     Open uses the running roll call's own settings; nothing but people (rule 1d)
     moves to a new roll call.
   - An ended roll call keeps its list; admins may still mark and add after the end.
     A report that ended while open says so; marking on it asks first.
5. **Only Unknown needs action.** Counts, Records and export show Safe · Not on site ·
   Unknown. Empty views: "No one is Unknown." / "No one is Safe yet." / "No one has
   come in through an Entrance Door since <Start Time>. Use Add person to add people."
   The banner and preview show "Counting people who came in since <Start Time>".
6. **Type** (Emergency / Drill) is set at the start and never changes. Run and the
   top-bar Start roll call → Emergency; Run as drill (Templates row) → Drill. Shown on
   the banner, Records Type column and filter, export, template Status, and every
   notification and prompt ("Drill:" / "Emergency:"). Top-bar dot green if any
   Emergency runs, otherwise amber.

### Other

- Only an admin whose role enables the Roll Call permission reaches Roll Call (one
  permission covers drills).
- Notes for readers: "This list shows only people the system has recorded. Wardens
  must still check every floor." and "People who enter without using their card at
  an Entrance Door are not on the list, unless they use a card later or an admin
  adds them."
- Times in the template's Timezone for Start Time; elsewhere the admin's device time.
- Anti-passback: later phase. Sentritec Pass prompt: later phase (out of scope).
- Known limits: free passage / tailgating (note); Entrance Doors with no exit reader;
  Time of Day just after the Start Time (banner).

---

## Run 8 — 20 November 2026 — the rewritten business rules (logic-checker)

Checked `gen_roll_call_srs.py` after the section 3.3 rewrite, mainly BR-03, BR-09,
BR-10, BR-11, BR-12, BR-14 and BR-15, against the FINAL DESIGN and the prototype.
Proposals only; nothing here is decided.

| # | Situation | Gap | Proposed fix | Where the fix goes |
| --- | --- | --- | --- | --- |
| 1 | Two admins open the same "is running" confirmation; the first clicks Start new, the second clicks Start new seconds later | The second click ends roll call 2, which that admin never saw; the first admin's marks are lost. R5-3's "acts only on the roll call named" never reached the design, SRS or code | A confirmation acts only on the roll call it names; if another is running when the admin confirms, nothing ends and the check runs again | Exception in BR-10; path in FR-06 |
| 2 | An Emergency ends the Tower A drill, which notifies different users | The drill's notified users are never told the drill ended or that an Emergency runs | An Emergency that ends a drill also notifies the drill's notified users, "Emergency:" prefix | Bullet in BR-08 |
| 3 | Ali leaves by Loading Bay Door, the only Exit Door of both KL HQ templates | It has one reader, an entry reader. By BR-12 no read ever makes anyone Safe; by the prototype a read by someone coming in makes them Safe (reopens R5-5 / R4-4) | Keep "only an exit reader sets Safe"; warn on each Exit Door with no exit reader; give the KL HQ demo an In / Out Exit Door | Path in FR-03; settles BR-12 open question |
| 4 | Start new, or an Emergency over a drill, 3 minutes after Ali's exit read | If a replacement counts as "ended by an admin", the window shrinks to zero and everyone becomes Unknown | The window never starts before an End Report end; a replacement keeps the 10-minute look-back (as the prototype does) | Clause in BR-12; settles BR-12 open question |
| 5 | The admin works the Unknown view while people reach Safe every few seconds | BR-14 removes a row at once on any non-mark change; rows shift under the cursor | Until the next sort, no row moves or leaves; new rows go at the end; counts update at once | BR-14, replaces last bullet |
| 6 | Admin A's open report is replaced by admin B; A then adds a contractor | The contractor lands only on the ended roll call; the ended-while-open confirmation covers marks only | Every change on a roll call that ended while open asks first; the banner names the replacing roll call with Open | BR-15; paths in FR-09, FR-07 |
| 7 | A drill is left running over the weekend; on Monday an Emergency starts | The list moves on as Unknown, full of people at home | Known limit in BR-11 (d); optional amber for a roll call running over 24 hours (Aisyah to decide) | Note in BR-11 |
| 8 | An admin clicks End on a roll call another admin already replaced | The prototype overwrites Ended, Ended by and the reason | Already ended → nothing changes; the banner shows how it ended | Error path in FR-10 |
| 9 | Ali's 11:59 read arrives at 12:10, after a 12:00 end; he was marked Safe at 11:58 | "After the end" reads two ways; Ali silently becomes Unknown on the ended report | "After the end" means happened after Ended; a read that happened before the end updates the report whenever it arrives | Clause in BR-15 |
| 10 | "Ali R." added by name by mistake, then the drill is replaced | The name moves on and cannot be removed | Remove from list also shows for a person on the list only because they were moved | Path in FR-09; BR-11 (d) |
| 11 | An unlinked card is read at Server Room Door | BR-11 (b) says any read; the prototype adds no row | Known limit in the BR-11 note | Note in BR-11 |
| 12 | Ali taps I'm safe in Sentritec Pass | Pass is a later phase, but BR-12, Roles and the FR-03 checkbox describe taps as current | No tap event until the Pass prompt is built; the checkbox takes effect with it | Clause in BR-12 |
| 13 | An Entrance Door of a saved template is deleted | R7-10 / R4-16 settled "No Entrance Door / No Exit Door"; not in the SRS; the prototype shows the raw id | A deleted door is left out; an empty side shows No Entrance Door / No Exit Door; Run still starts | Paths in FR-02, FR-07 |
| 14 | An admin on UTC opens a Time of Day 07:00 Asia/Kuala_Lumpur template | Details show 11:00 PM beside "From 07:00"; daylight saving can name a time that does not exist | Show the Start Time in the template's Timezone with the zone named; daylight saving `Not yet settled` | Clause in BR-05 |

**Simplest rule set:** Rules 15 → 15. No new BR; each gap closes with a clause in
BR-05, BR-08, BR-10, BR-11, BR-12, BR-14 or BR-15, or a path in FR-02, FR-03,
FR-07, FR-09 or FR-10. BR-14 loses one clause.

**Terms to define:** Ended by an admin (End Report only) · After the end (happened
after Ended, whenever it arrives) · Status window (10 minutes before the start to
the end, both included) · Exit reader (the second reader of an In / Out door) ·
Running on the site (the Site the roll call kept at its start) · Read (a credential
linked to a user or a temp key holder).

**Earlier findings:** closed — most of runs 4 to 7. Still open — R7-10 / R4-16
(finding 13), R6-7 for adds (finding 6), R5-11 (a door moved mid roll call),
R4-19 (no warning when a controller goes offline), R1-12 (Start roll call icon
without the permission). Made worse — R6-5 and R5-3 (finding 1). At risk — R5-5 /
R4-4 (finding 3).

---

## Run 7 — 17 November 2026 — industry-standard list, combined design (logic-checker)

Rules: 7 → 6 (the old "everyone starts Unknown" folds into the status rule:
no event → Unknown).

1. **On the list** (each person once): (a) inside at the start — latest granted
   read at an Entrance Door since the Start Time is an entry read; a later granted
   read at an Entrance Door's exit reader, or a read on another site, takes them
   out; a read made while a roll call ran on the site never does; (b) anyone read
   on the site, any reader, any outcome, from the start of the look-back to the end
   *(needs Aisyah — she chose Entrance Doors only)*; (c) anyone an admin adds;
   (d) everyone on the list of a roll call this one ended, as Unknown. A roll call
   keeps its template's settings as at its start.
2. **Status:** latest event, 10-minute look-back, no event → Unknown. Unchanged.
3. **Order**, 4. **One per site / Emergency outranks Drill**, 5. **Only Unknown
   needs action**, 6. **Type**: unchanged.

| # | Situation | Fix |
| --- | --- | --- |
| R7-1 | Ali leaves the Finance office by its exit reader; dropped while inside | Only an Entrance Door's exit reader takes people out; internal doors out of demo Entrance lists |
| R7-2 | Tailgater read at the Server Room or the Exit Door during the fire | Needs decision: add anyone read on the site during the roll call |
| R7-3 | Denied exit read during a lockdown drops Ali | Only a granted read takes people out |
| R7-4 | Drill exit, walk back in, real fire | Reads while a roll call runs never take people out |
| R7-5 | Entrance Doors with no exit reader: hundreds stay listed | **Decided (keep):** warning in the Entrance Doors step recommending a short Start Time; Mark not on site and, later, I'm not on site clear people at home |
| R7-6 | Exit Door used daily; internal Exit Door (Reception) | Exit Doors step says evacuation only; Reception out of demo Exit Doors |
| R7-7 | Time of Day 07:00, fire at 07:05: almost no one listed | Needs decision; recommended: banner and preview show "Counting people who came in since 07:00" |
| R7-8 | Out at 12:00, in at 13:00 | Inside = latest Entrance read is an entry read |
| R7-9 | Empty message mentions 30 days | "No one has come in through an Entrance Door since <Start Time>. Use Add person to add people." |
| R7-10 | No Entrance Door, or it is deleted | Required at save; "No Entrance Door" shown; Run never blocked |
| R7-11 | Carried-over and new rows for the same person | Each person once; carried row labelled "From <ended roll call>" |
| R7-12 | Template doors edited mid roll call | Roll call keeps settings as at its start |
| R7-13 | Exit 3 minutes before vs after Run | Accepted; both safe |

Earlier findings closed by the new list: R5-10, R2-5, R4-3 scope, R1-2. Reopened:
R1-13 (R7-7). Made worse without R7-2: R1-10, R2-2.

---

## Decisions — 17 November 2026, later (Aisyah): industry standard list

- **The list follows the industry standard** (area occupancy, as in Gallagher,
  Paxton, Genetec, Verkada): everyone whose credential was read at an Entrance
  Door's entry reader since the Start Time and not read going out since, plus
  anyone an admin adds. **Only Entrance Doors count as coming in** (not any
  reader on the site) for now.
- **Kept in the template:** Start Time Format, Start Time, Timezone, Entrance
  Doors, Exit Doors. **Replaced:** the 30-day scope, the access-based list and
  the "seen today" count.
- **Anti-passback:** Sentritec will support it in a later phase.
- **Note for readers (agreed):** people who enter without presenting a
  credential at an Entrance Door are not on the list unless an admin adds them.
- Everything else decided on 17 November stands (three states, latest event
  with the 10-minute look-back, Add person, marks, rows in place, empty-view
  messages, one running roll call per site, Open / Start new, drills).

---

## Run 6 — 17 November 2026 — drills (logic-checker)

Rules: 12 (six roll call + six drill) → 7.

1. **On the list:** seen on the site in the 30 days before the start; seen during;
   anyone an admin adds; everyone on the list of a roll call this one ended, as
   Unknown (people move; statuses and marks do not).
2. **Everyone starts Unknown.**
3. **Status = latest event by when it happened, from 10 minutes before the start
   to the end.** The window never starts before the moment an admin ended the
   site's last roll call. Door reads count whatever was running. Marks, taps and
   added rows count only on their own roll call, while it runs. Each prompt closes
   when its roll call ends.
4. **Order:** unchanged, with the re-sort clause.
5. **One running roll call per site, checked at start. Emergency outranks Drill:**
   higher ends lower at once ("Ended by an emergency roll call"); same type shows
   Open it / End it and start a new one; lower is refused. Only an admin ends a
   roll call. A report that ended while open says so; marking on it asks first.
6. **Only Unknown needs action:** unchanged.
7. **Type (Emergency or Drill) is set at the start and never changes.** Run and
   the top-bar Start roll call → Emergency; Run as drill on a Templates row →
   Drill. Shown on the banner, Records Type column and filter, export, template
   Status, and every notification and prompt ("Drill:" / "Emergency:"). Top-bar
   dot green if any Emergency runs, otherwise amber.

| # | Situation | Fix |
| --- | --- | --- |
| R6-1 | Tap on an old drill prompt after the real one starts | Prompt closes at its end; tap counts only on its own roll call |
| R6-2 | Added contractor lost when the drill is ended | Ended list's people carry over as Unknown |
| R6-3 | Drill ended, everyone walks back in, real fire 4 minutes later | Look-back never before an admin-ended roll call |
| R6-4 | Drill evacuee's Exit Door read before the real start | Counts — door history, not drill data |
| R6-5 | Run and Run as drill at the same moment | Type check at start; drill refused after emergency |
| R6-6 | Real notice looks like more of the drill | Prefix every message "Drill:" or "Emergency:" |
| R6-7 | Warden marks on the ended drill report | Report says ended; marking asks first |
| R6-8 | Drill over drill | Same type → Open it / End it prompt |
| R6-9 | Run as drill by mistake in a real fire | Run is the conversion; open option: look-back covers the drill's start |
| R6-10 | Run by mistake during a drill | Open: (a) no confirmation or (b) confirm only when Run ends a drill |
| R6-11 | "Last run" mixes types; interrupted drill distorts results | Status shows type; interrupted drills left out of results |
| R6-12 | Dot colour with a drill and an emergency on different sites | Green if any Emergency runs |

Permission: one Roll Call permission covers drills (a drill-only admin would be
unsafe). Terms: seen on the site = a reader read the credential, any outcome, drill
or not; type names Emergency / Drill ("real" not used in the UI).

---

## Decisions — 17 November 2026 (Aisyah)

- **Confirmed:** rule 1 scope is "used a door on the site in the last 30 days"
  (plus seen during the roll call, plus Add person).
- **Confirmed:** the Unknown count also shows how many were seen today.
- **Confirmed:** a marked row stays in place, shows its new status and an Undo;
  the list re-sorts only when the admin changes view, filters or clicks Refresh.
  Closes the rows-jump mis-click risk and R1-6's short Undo.
  No new rule. Rule 4 gains a clause: "The order is applied when the list opens,
  when the view or a filter changes, and on Refresh. A row marked in between
  remains where it is, showing its new status and Undo." Replaces SRS BR-13
  (sort) and BR-14 (6-second Undo) when the redesign is written.
- **Decided:** Exit Doors stay in the template (not a door setting, and not the
  door's Emergency exit flag, which can be an upstairs escape route such as
  Executive Suite Door). R5-2 is handled by "Open it" using the running roll
  call's own Exit Doors.
- **Aisyah is reluctant to remove Start Time Format, Start Time and Timezone.**
  Proposed job: they set "seen since", which decides the priority group and its
  count (replaces the fixed "seen today"); the list itself remains the 30-day
  scope. Timezone makes a Time of Day mean site time.
- **Decided — drills:** "drill" is a choice when starting, not a kind of
  template. Run and the top-bar Start roll call always start a real roll call;
  Run as drill is a separate action on the template's row. A drill is labelled
  everywhere (report banner, Records Type column and filter, notifications and
  app prompt start "Drill:", export). A real roll call on a site with a running
  drill starts at once and ends the drill, labelled "Ended by an emergency roll
  call" (option B). Run as drill is disabled while a real roll call runs on the
  site. An admin ends a drill the normal way. The top-bar dot is amber while a
  drill runs. Later: drill results (time until no one is Unknown; Safe at 5 and
  10 minutes). Rename the demo template "KL HQ Fire Drill" to "KL HQ Fire
  Evacuation" (proposed).
- **Confirmed 17 November 2026:** remove "card at another site → Not on site";
  a denied read on the site counts as seen (Unknown), never Safe; keep Start Time
  Format, Start Time and Timezone (they set "seen since"); remove Entrance Doors;
  remove "Everyone is accounted for" and use the three empty-view messages; rename
  the demo template to "KL HQ Fire Evacuation". R6-10: Run confirms only when it
  would end a running drill ("Start an emergency roll call? <template> drill
  ends."). R6-9: no — the look-back never reaches back over a mistaken drill;
  wardens use Last Seen and mark by hand. Confirmed labels for the running prompt:
  Open (primary) and Start new, with the line "Starting a new one ends it."
- **Earlier proposals (now confirmed above):**
  - remove "card at a reader on another site → Not on site" (only a person or an
    admin sets Not on site; Last Location shows the last read anywhere);
  - a denied read on the site counts as seen (Unknown), never Safe;
  - remove Start Time Format, Start Time, Timezone and Entrance Doors from the
    template;
  - "Open it" uses the running roll call's own Exit Doors (R5-2 option b);
  - times in the admin's device time; a site timezone later, on the Site;
  - remove "Everyone is accounted for"; empty views say "No one is Unknown.",
    "No one is Safe yet." and "No one has used a door on this site in the last 30
    days. Use Add person to add people."

---

## Run 5 — 16 November 2026 — final check of the six rules (logic-checker)

**Decided by Aisyah, 16 November 2026:** only an admin ends a roll call (no
automatic end; Run on a site with a running roll call offers Open it / End it and
start a new one); the status look-back is a fixed 10 minutes.
**Proposed, not yet confirmed:** 30-day scope; template loses Start Time Format,
Start Time, Timezone and Entrance Doors; a denied read counts as seen.
The checker found none of the three unsafe.

Rules: 6 → 6 (gaps closed by clauses inside the rules).

### Six rules (proposal)

1. **On the list:** seen on the site in the 30 days before the start; anyone seen
   on the site during the roll call; anyone an admin adds (search or typed name;
   people already on the list not offered; an admin-added row can be removed).
2. **Everyone starts Unknown.**
3. **Status = the latest event by when it happened, from 10 minutes before the
   start to the end, both inclusive, whenever it arrives:** granted read at an Exit
   Door's exit-side reader → Safe · I'm safe / Mark Safe → Safe · any other read on
   the site, any outcome → Unknown · any read on another site → Not on site ·
   I'm not on site / Mark not on site → Not on site · Mark Unknown → Unknown. App
   events only when check-in is ticked; a tap counts on the site's running roll
   call. Every event kept with source, time happened and time arrived.
4. **Order:** Unknown, Not on site, Safe; within each, last seen on the site (any
   event in the 30-day scope), most recent first; never seen last.
5. **One running roll call per site**, checked at the moment one starts. Only an
   admin ends it. Run on any template of the site shows "<template> has been
   running since <date, time>" with its Safe and Unknown counts: Open it (uses
   nothing from the selected template) / End it and start a new one (acts only on
   the roll call named; nothing moves to the new one). An ended roll call keeps its
   list as it ended; admins may still mark and add.
6. **Only Unknown needs action.** Counts, end prompt ("Everyone is accounted for"),
   Records column and export show all three states.

### Findings

| # | Situation | Gap | Fix |
| --- | --- | --- | --- |
| R5-1 | End it and start a new one during a real fire | All marks and Safe statuses lost | Rule 5: nothing moves; prompt shows counts, Open it first |
| R5-2 | Run Tower A while KL HQ Fire Drill runs; Tower A's Exit Doors differ | Ali Unknown at Tower A's Exit Door | Open question: (a) Exit Door becomes a door setting, template 4 fields; (b) Open it uses the running template only |
| R5-3 | Two admins click Run at once | Two roll calls on one site | Rule 5: checked at start |
| R5-4 | Old report still open after replace; app tap on old prompt | Marks land on the ended roll call | Rule 3: taps go to the running one; replaced report says so |
| R5-5 | Exit Door with one outside reader and an exit button | Walking in makes Ali Safe | Rule 3: exit-side reader only; Exit Doors step lists only such doors |
| R5-6 | Old reports after template fields are removed | Recalculated, rows empty | Rule 5: ended roll call keeps its list; old reports keep their rows |
| R5-7 | `locked` outcome; read denied on another site | Not covered | Rule 3: any outcome counts |
| R5-8 | Alarm 11:30, exit 11:31, Run 11:46 | Outside 10 minutes, Unknown | Display: Last seen shows the exit; warden marks Safe |
| R5-9 | Offline upload after the end | "After the end" ambiguous | Rule 3: by when it happened |
| R5-10 | 500 seen in 30 days, 60 in today | Unknown count hides the real search | Display: also show "seen in the last 24 hours" |
| R5-11 | Exit Door moved to another site mid roll call | Matches two rules | Door's site at the time of the read; Exit Door test first |
| R5-12 | Running roll call's template deleted | Nothing broken | No change |
| R5-13 | End it and start a new one | Notified twice | A new roll call notifies again |
| R5-14 | Preview while a roll call runs | Meaning undefined | Preview = the list if it started now |

Open: R5-2 option; timezone of the prompt's date and time. Known limit: R4-17.
Accepted risk: R4-13. Outside the rules: R1-12, R1-16, R2-17.

---

## Run 4 — 16 November 2026 — check of the run 3 five rules (logic-checker)

The prototype still builds the run 1 design. Rules: ~25 → 5 (run 3) → 6 (this run).

### Simplest rule set (proposal)

1. **On the list:** every user and temp key holder seen on the site in the 30 days
   before the start; anyone seen on the site during the roll call; anyone an admin
   adds (search or typed name; people already on the list are not offered; an
   admin-added row can be removed).
2. **Everyone starts Unknown.**
3. **The latest event, by the time it happened, from 10 minutes before the start
   until the end, determines the status:** Exit Door's exit reader → Safe ·
   I'm safe / Mark Safe → Safe · any other reader on the site, granted or denied →
   Unknown · a door on another site → Not on site · I'm not on site / Mark not on
   site → Not on site · Mark Unknown → Unknown. App events only when check-in is
   ticked. Every event is kept with its source and time.
4. **Order:** Unknown, then Not on site, then Safe; within each, last seen on the
   site, most recent first; never seen last.
5. **One running roll call per site, for at most 24 hours.** Run on any template of
   the site opens it. After the end, events no longer change a status; admins may
   still mark and add.
6. **Only Unknown needs action.** Counts, the end prompt ("Everyone is accounted
   for"), the Records column and the export show all three states.

### Findings

| # | Situation | Gap | Closed by |
| --- | --- | --- | --- |
| R4-1 | Alarm 11:40, Ali out by the Exit Door 11:42, Run 11:46 | Rule 2 makes evacuees Unknown | Rule 3 (10-minute look-back) |
| R4-2 | Twenty people Safe at the Exit Door | Sort by last seen puts Safe on top | Rule 4 |
| R4-3 | Scope still "access to the site"; someone outside scope seen mid roll call | Whole company / missing row | Rule 1 |
| R4-4 | Ali comes in through an Exit Door's entry reader | Becomes Safe walking in | Rule 3 (exit reader only) |
| R4-5 | Last week's Tower A drill never ended | Blocks the whole site | Rule 5 (24 hours) |
| R4-6 | Run Tower A while KL HQ Fire Drill runs | Undefined | Rule 5 |
| R4-7 | Ends with Not on site, no Unknown | Counts, prompt, Records, CSV undefined | Rule 6 |
| R4-8 | Wrong Mark Safe after Undo closes | No way back | Rule 3 (Mark Unknown) |
| R4-9 | After the end, Ali phones from home | Only Mark Safe allowed | Rule 5 |
| R4-10 | Lockdown denies Ali's card | Denied credential not an event | Rule 3 |
| R4-11 | Offline controller uploads late | "Latest" undefined | Rule 3 (by event time) |
| R4-12 | Typed name, then the real person | Typed row Unknown forever | Rule 1 |
| R4-13 | Ali taps I'm not on site while inside | Wardens stop looking | Rule 6; remaining risk accepted |
| R4-14 | Person never seen | Cannot be sorted | Rule 4 |
| R4-15 | Check-in unticked; person joins mid roll call | Prompt undefined | Rule 3 |
| R4-16 | Exit Door deleted after save | No path to Safe | Display: "No Exit Door"; Run never blocked |
| R4-17 | Ali walks back in through free passage | No event; stays Safe | Known limit |
| R4-18 | Credential exactly at start or end | Edges undefined | Rule 3 |
| R4-19 | Controller offline during the roll call | No sign events stopped | Display: offline warning |
| R4-20 | R1-12, R1-16 | Outside the rules | Carry forward |

### Scope comparison

- **(a) Home site per user:** leaves off roamers (Sales, Executive, IT, Site
  Operations) and anyone whose field is unset — fails toward missing people at the
  burning site. Needs a new field kept up to date.
- **(b) Seen on the site in the last 30 days (recommended):** leaves off only people
  who use nothing but free passage and anyone away 30+ days; they join when any
  reader sees them, or through Add person. Wrongly includes recent visitors, who
  sort near the bottom. No new field; resolves R2-16.

### Template simplification

The counting window has no job under these rules. Remove Start Time Format, Start
Time, Timezone and Entrance Doors (template 9 → 5 fields, 4 → 3 steps) and BR-04,
BR-05, BR-10, BR-13. Closes R1-13.

### Earlier findings

Closed: R1-3, R1-7, R1-11, R1-13, R1-14, R1-17, R2-1, R2-2, R2-3, R2-7, R2-9, R2-11,
R2-12, R2-13, R2-16 (under b). Still open in the five rules, closed by the six:
R1-1 (made worse by rule 5, closed by 24 hours), R1-2, R1-4, R1-5, R1-6, R1-8,
R1-9, R1-10, R1-15, R2-4, R2-5, R2-6, R2-8, R2-10, R2-14, R2-15. Outside the
rules: R1-12, R1-16, R2-17 (later phase), R2-18 (rule 3).

---

## Run 3 — 16 November 2026 — simplified rule set (proposal, not yet checked)

Grouping runs 1 and 2 by answer replaced about 25 rules with five (`Rules: 25 → 5`).
Next run: check these five rules, and whether they close every finding below.

1. **On the list:** everyone with access to the site (users and temporary key
   holders), plus anyone an admin adds. Scope still open: a home site per user, or
   a door used on the site in the last 30 days.
2. **Everyone starts Unknown.**
3. **The latest event during the roll call decides the status:**
   Exit Door → Safe · I'm safe / Mark Safe → Safe · any other door on the site →
   Unknown · a door on another site → Not on site · I'm not on site / Mark not on
   site → Not on site.
4. **The list is sorted by last seen on the site**, most recent first.
5. **One running roll call per site.** An ended roll call is frozen, except Mark
   Safe after the end (already decided).

| Earlier findings | Closed by |
| --- | --- |
| R2-1 (bulk action), R2-2 (groups do not cover everyone), R2-12 (stale group) | Rule 4: one sorted list, no groups, no bulk action |
| R1-2, R1-3, R1-5, R1-17, R2-3, R2-4, R2-7 | Rule 3: latest event wins |
| R1-14, R2-9 | Rule 2: everyone starts Unknown |
| R1-10, free passage, tailgating | Rule 1 |
| R1-8, R2-6 | Rule 5 |

Still open: R2-5 (list scope), R1-1 (stale running roll call), R1-4 (denied card at
an Exit Door during a lockdown), R2-8 (three end states in counts and export),
R2-13 (visitors), R2-16 / R2-17 (access and Pass user defined at the start),
R1-15, R1-16.

---

## Run 2 — 16 November 2026 — the combined list (two groups)

Checked: every user with access to the site, split into "Recorded inside" and
"No record today"; bulk "Mark all not on site".

| # | Situation | Gap |
| --- | --- | --- |
| R2-1 | Free passage at Main Lobby Entrance; admin clicks Mark all not on site | Removes people who are inside |
| R2-2 | Ali went out before the start, or used only a non-Entrance door | Fits neither group |
| R2-3 | A card on the site during the roll call | Moving between groups undefined |
| R2-4 | Ali taps I'm not on site while inside | Removes a person who is inside |
| R2-5 | All Employees has access to KL HQ | Whole company on the list |
| R2-6 | Two roll calls on one site; one card means Safe on one, Unknown on the other | Conflicting results, two prompts |
| R2-7 | Safe, Not on site and Unknown set by different sources | No precedence |
| R2-8 | Roll call ends with Not on site | Counts, "Everyone is safe" and export undefined |
| R2-9 | Exit Door used before the start | Safe or gone out? |
| R2-10 | Check-in unticked but Not on site still offered | Prompt undefined |
| R2-11 | Ali phones to say he is at home | No single-person Not on site |
| R2-12 | Bulk action on a stale screen or filtered list | Scope undefined |
| R2-13 | Temp key holder with no record | Not on the list |
| R2-14 | Typed name duplicates a person on the list | Duplicate rows |
| R2-15 | New actions after the end | Undefined |
| R2-16 | Membership ended, Door Access disabled, schedule closed | "Access to the site" not pinned |
| R2-17 | Pass installed but never signed in | "Pass user" undefined |
| R2-18 | Person joins the list mid roll call | Prompt undefined |

---

## Run 1 — 16 November 2026 — door-only list

Checked: the list built from Entrance Door credentials, plus Add person and the
Sentritec Pass check-in. The five gaps in the method's worked example came first.

| # | Situation | Gap |
| --- | --- | --- |
| R1-1 | Last week's drill never ended; Run in a real fire reopens it | Stale list |
| R1-2 | Ali comes in after the start | Never listed |
| R1-3 | Ali is Safe, then goes back in | Remains Safe |
| R1-4 | Lockdown denies Ali's card at the Exit Door | Remains Unknown at the assembly point |
| R1-5 | Ali taps I'm not on site while inside | Wardens stop looking |
| R1-6 | Wrong Mark Safe; Undo lasts 6 seconds | No way back |
| R1-7 | Ali found after the end | Mark Safe after the end undefined |
| R1-8 | Two roll calls on one site | Two prompts |
| R1-9 | Typed name and real record | Two rows |
| R1-10 | Tailgater uses the Exit Door | Ignored |
| R1-11 | Visitor let in without a credential | Not counted |
| R1-12 | Admin without the permission | Still sees the top-bar icon |
| R1-13 | Time of Day 07:00, night shift came in at 22:00 | Not counted, no warning |
| R1-14 | Exit Door used before the start, came back in | Safe while inside |
| R1-15 | Exit Door deleted after the template is saved | Template runs with a missing door |
| R1-16 | Notified user inactive or without the app | Undefined |
| R1-17 | Admin marks Safe, then Exit Door | Admin's mark disappears |
