# pm-documentation test cases

These test cases show that the repo's structure works: the shared toolkit
builds every kind of document for any product, each product keeps its own
name, colour and rules, and Sentritec still builds exactly as before.

Every case is automated. Its ID is in the test's name, so a failing test points
straight to its case here. How to run them is in [README.md](README.md).

- **Unit tests (UT)** check one shared tool on its own.
- **Integration tests (IT)** run the real commands a team runs, on whole
  products, and check the pages they produce.

The tests never change the real repo. Anything they build goes into a
temporary copy of the repo layout (a *sandbox*), deleted afterwards.

**Test product.** Several cases set up a product called **Testo** (full name
"Testo Hub"): green theme `#0E7C66`, its own icon, and its own banned words,
*widget* in SRSs and *gizmo* in user guides. Sentritec's colour is purple
`#616794`, and Sentritec bans words such as *simply* and *stays*. Because the
two products differ in every setting, anything still borrowed from Sentritec
shows up.

---

## Unit tests

### Product settings — `toolkit/product.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-01 | Read a block of settings | a `product.yml` with a `theme:` block | the `theme` block is read | it returns that block's line, `#0E7C66` included |
| UT-02 | Read a block that is not there | a `product.yml` with no `hub:` block | the `hub` block is read | it returns nothing, without an error |
| UT-03 | A source repo that is missing | `sources: prototype` points at a folder that does not exist | the prototype path is asked for | it stops, saying the folder does not exist |

### Notification lists — `toolkit/notifications/build_list.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-04 | New notifications number themselves | Users has NT-US-01; a new Users entry and a new Alarms entry have no ID | the IDs are assigned | they get NT-US-02 and NT-AL-01, saved back to the JSON |
| UT-05 | Existing IDs never change | an entry has NT-US-07 | a new Users entry is added | NT-US-07 stays; the new one gets NT-US-08 |
| UT-06 | No two entries share an ID | two entries both have NT-US-01 | the IDs are checked | the build stops |
| UT-07 | An ID matches its module | a Users entry has NT-AL-01 | the IDs are checked | the build stops |
| UT-08 | Every module has a code | an entry's module has no code under `modules` | the IDs are checked | the build stops |
| UT-09 | No two modules share a code | Users and Alarms are both `US` | the IDs are checked | the build stops |
| UT-10 | Page names and safe text | module names such as "Admins & Roles"; an event containing `<b>` | page names are made and a row is written | the pages are `admins-roles.html` and `doors-access-levels.html`; `<b>` shows as text, never as HTML |

### Docs hub — `toolkit/hub/build_hub.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-11 | A new product's hub | Testo, shared hub style, no `index.html` yet | the hub is built | it says "Welcome to the Testo Knowledge Hub" and "All Testo Hub documents in one place", uses Testo's icon and green, has no Sentritec purple and no unfilled placeholder |
| UT-12 | The product's own blocks are kept | a document added to `TEMPLATES` and a description changed in `DOC_TYPES` | the hub is rebuilt | both changes are still there |
| UT-13 | Rebuilding twice changes nothing | a built hub | the hub is built again | the file is byte for byte the same |
| UT-14 | Own hub style is never overwritten | `hub: style: own` and an own `index.html` | the hub is built | the own `index.html` is unchanged |
| UT-15 | A mistyped style is refused | `hub: style: owm` | the hub is built | the build stops |
| UT-16 | A theme colour is required | no `theme: brand` | the hub is built | the build stops |
| UT-17 | Windows line endings are kept | a hub saved with Windows line endings | the hub is rebuilt | it keeps Windows line endings |
| UT-18 | A new hub is ready for notifications | a new product's hub | its document list is read | it has the `// --- Notifications` and `// --- Others` markers |

### User guides — `toolkit/user-guide/build_guides.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-19 | Tints come from the brand colour | brand `#0E7C66` | the theme is applied | the brand colour is set and the light tints are worked out from it |
| UT-20 | Sections come from the product | Testo's sections: Getting started, Managing people | the builder is set up | it uses exactly those sections |
| UT-21 | Markdown formatting | `**Save**`, `*Cancel*`, `` `code` ``, a link | the text is converted | they become bold, italic, code and a link |
| UT-22 | The product's banned word | a line "Open the gizmo." | the style gate checks it | "gizmo" is caught |
| UT-23 | The shared banned words | a line "Simply click Save." | the style gate checks it | it is caught: shared rules apply to every product |
| UT-24 | A guide in an unknown section | a guide whose section is "Nowhere" | the guide is read | the build stops |
| UT-25 | A theme colour is required | a product with no `theme: brand` | the builder is set up | it stops |

### SRS diagram engine — `toolkit/srs/srs_engine.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-26 | Text is made safe | `<a & "b">` | it is escaped | it shows as text |
| UT-27 | Long labels wrap | a 48-character label, 20 characters a line | it is wrapped | it splits at words, no line over 20 |
| UT-28 | A flow and a decision table | a two-lane flow; a two-row decision table | they are drawn | the flow is an SVG with its labels; the table has a header and two rows |

### SRS style gate — `toolkit/srs/srs_style.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-29 | A banned word stops the page | content with "widget" | the gate checks it | the page is not written |
| UT-30 | Clean content passes | content with no banned word | the gate checks it | it passes |
| UT-31 | Notes to the editor are not checked | "widget" in a `#` comment | the gate checks it | it passes |
| UT-32 | A deliberate exception | "widget" on a line ending `# srs-style: ok` | the gate checks it | it passes |
| UT-33 | The house style is found from each folder | a product's `srs/` folder and its `_template/` folder | the gate looks for `house-style.md` | it finds it from both |

### SRS Last Updated — `toolkit/srs/last_updated.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-34 | A new page is dated | a page not written before | it is stamped | it gets today's date and time |
| UT-35 | An unchanged page keeps its date | the same content, with only a style change | it is stamped | it keeps its old date |
| UT-36 | A changed page is dated again | different content | it is stamped | it gets a new date |

### SRS revision history — `toolkit/srs/changelog.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-37 | A draft logs nothing | an SRS marked `draft: true` in the hub | the page is built | it is unchanged and no log is made |
| UT-38 | Draft, confirmed and version come from the hub | a draft, a confirmed SRS at v0.3, an SRS not listed | each is looked up | draft (v0.1); confirmed (v0.3); not listed is a draft |
| UT-39 | A confirmed SRS needs its log | a confirmed SRS with no log | the page is built | it is not written |

### Screenshots — `toolkit/screenshots/capture.py`

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| UT-40 | Click steps | a button label and a selector | click steps are made | each step names its target |
| UT-41 | An unknown shot is refused | a shot list without the key asked for | a capture is started | it stops before opening a browser (skipped where the prototype build is not on the machine) |

---

## Integration tests

### Migrating a new product

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| IT-01a | Every build works for a new product | Testo set up as the README says: `product.yml`, house styles, a guide, an SRS from the template, a notification | the hub, guide, SRS and notification builds run | each one succeeds |
| IT-01b | The hub is the new product's | the built hub | it is read | it shows Testo's name in the welcome and section descriptions, no Sentritec purple and no Sentritec text |
| IT-01c | The user guide is in the product's colour | the built guide | it is read | it uses Testo's green, not Sentritec's purple |
| IT-01d | The SRS uses the product's glossary | the built SRS | its glossary is read | it lists Testo's terms, not Sentritec's 69 |
| IT-01e | Notifications reach the page, the JSON and the hub | the built notification page | it is read | it shows NT-AL-01 and "The notifications Testo Hub sends from Alarms."; the ID is saved; the hub lists the page |
| IT-01f | Rebuilding the hub keeps notification entries | the hub after the notification build | the hub is rebuilt | it is byte for byte the same |
| IT-02 | A product keeps its own hub | `hub: style: own`, an own `index.html` with the two markers | the hub build and the notification build run | the own hub is kept, and its list now includes the notification page |
| IT-03a | The product's banned word blocks an SRS | an SRS with "widget" | it is built | it is refused and no page is written |
| IT-03b | Another product's banned word does not | an SRS with "stays" (banned by Sentritec only) | it is built | it is written |
| IT-03c | The product's banned word blocks a guide | a guide with "gizmo" | it is built | it is refused and no page is written |
| IT-04 | The revision history of a confirmed SRS | Testo's SRS listed in its hub without `draft: true` | it is built with no log; then with `--baseline`; changed with no note; with a note containing "widget"; with a proper note | it stops and asks for `--baseline`; the log starts; it stops and names 1.1 Purpose; the note is refused; the note is saved and the page gets its Revision history panel |

### Sentritec on the shared toolkit

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| IT-05 | Every SRS rebuilds unchanged | a copy of Sentritec | all 8 SRS generators run (4 drafts, 3 confirmed, the Access Control Structure primer) | each page is identical to the committed page |
| IT-06 | Every user guide rebuilds unchanged | a copy of Sentritec | the guides are built | each page matches the committed page, apart from its Last updated line |
| IT-07 | Notification pages and the hub rebuild unchanged | a copy of Sentritec | the notification build and the hub build run | the hub is identical; each notification page matches, apart from its Last updated line |
| IT-08 | A confirmed SRS is still guarded | the Users SRS (confirmed) with one word changed | it is built without a note; then with a note containing "simply" | it stops and names 1.1 Purpose; the note is refused |

### The repo

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| IT-09 | Every Python file compiles | the repo | every `.py` file is compiled | none fails |
| IT-10 | Every document the hub lists exists | Sentritec's hub | each live entry's file is looked for | none is missing |
| IT-11 | No broken links or images | the built user guides, notification pages and Links | each relative link and image is followed | none is broken |
| IT-12 | The instructions point at real files | the CLAUDE.md files, READMEs, agents and skills | each repo path they name is looked for | none is missing |
| IT-13 | The SRS skill zip works on its own | the zip, built and unpacked outside the repo | its SKILL.md setup steps are followed and its generator runs | the SRS page is written |

### In the browser (skipped where Chrome is not installed)

| ID | Scenario | Given | When | Then |
| --- | --- | --- | --- | --- |
| IT-14 | The hub opens every kind of document | Sentritec's hub, normal and "Open in new tab" views | one document of each kind is opened | each opens and is highlighted in the left list; no script error |
| IT-15 | The glossary opens and searches | the Sites SRS (draft) and the Users SRS (confirmed) | Glossary is clicked and "roll call" searched | 5 terms show; no script error |
| IT-16 | Revision history on confirmed SRSs only | the Users SRS (confirmed) and the Sites SRS (draft) | each page loads | Users has its Revision history button and highlighted changes; Sites has neither; no script error |

---

## Do the tests catch a fault?

A test suite that always passes proves nothing, so two faults were put into
the toolkit on purpose, and the matching tests were run:

| Fault put in | Tests that failed |
| --- | --- |
| The SRS style gate never stops a page | UT-29, IT-03a |
| The hub build ignores `hub: style: own` | UT-14, IT-02 |

Both faults were then removed, and every test passed again.
