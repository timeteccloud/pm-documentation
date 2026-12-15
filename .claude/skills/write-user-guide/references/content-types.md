# Content types

**Job:** say what to write when the product changes, and which other places the
same change reaches. **Read:** before drafting (workflow step 4), and whenever
the product changes. The layout of each part is in `format-rules.md`; the
Markdown is in `markdown.md`.

Find the change in the table, write the content type it names, then work
through **Then check**: those are the other places the same change reaches.
An existing guide with the same content type is a better model than the
layouts in `format-rules.md`; each layout names one.

## What to write for each change

### Something new

| The change | Content type | Where | Then check |
| --- | --- | --- | --- |
| A new side menu page is built | [Guide](format-rules.md#guide) | `src/<slug>.md` | Its section in `product.yml`, the hub entry, Getting started links |
| A new task on a page that has a guide | [Task](format-rules.md#task) | Under the right `##` group in that page's guide | The `summary:` line, the overview sentence, the shot list |
| A topic a new admin needs before any one page | [Getting started guide](format-rules.md#getting-started-guide) | The Getting started section | The first-setup guide's order |
| A task now starts from a file (a CSV template) | [Download card](format-rules.md#download-card) | Right after that task's `Prerequisites:` box | `csv_templates:` in `product.yml`, then run the export |

### Something changed

| The change | Content type | Where | Then check |
| --- | --- | --- | --- |
| A task's steps changed: a new field, a new step, a new order | Edit the [task](format-rules.md#task)'s steps | That task | "see step N" text |
| A label renamed: a button, menu item, field or tab | Edit every mention | Every guide that names it | Alt text, the shot list's `mark` and `CLICK_TEXT`, screenshots to retake, the SRS (report it; do not edit it). Open question 1 |
| A guide's task groups have become separate jobs a reader comes for one at a time | Split it into sub-pages | `format-rules.md`, A guide split into sub-pages | Every link to its tasks (the split tool rewrites them), the hub |
| A page moved in the side menu | Edit the path | The first step of every task on it | `section:`, the hub's `category` |
| A new prerequisite: a permission, a limit, data that must exist first | [What the reader needs](format-rules.md#what-the-reader-needs) | The guide's, or the task's Important callout | Every task it applies to |
| An action now cannot be undone, or removes someone's access | [Warning](format-rules.md#callouts) | Before the step | |
| The steps now differ by a choice, a role or a portal | [Branching steps](format-rules.md#branching-steps) | Inside the task | |
| The same task now exists in the mobile app too | [Branching steps](format-rules.md#branching-steps), one path per app | Inside the task | Mobile screenshots |
| A new error message, or a problem readers keep hitting | [Troubleshooting](format-rules.md#troubleshooting) | That task | |
| What the reader must do after the task | A [Next](format-rules.md#next) line | That task | One line |
| A surprise or a limit the screen does not show | [A fact the screen does not show](format-rules.md#a-fact-the-screen-does-not-show) | That task | |
| An explanation of how things relate (who can open what, which setting wins) runs past about three sentences | [Concept page](format-rules.md#concept-page) | First in the section | Replace the explanation in each guide with a one-line link |

### Something removed

| The change | Content type | Where | Then check |
| --- | --- | --- | --- |
| A task or a control removed | Delete the [task](format-rules.md#task) or its steps | The guide | Links to its anchor from other guides, its shots and their files |
| A whole page removed | Delete the [guide](format-rules.md#guide) | `src/` and the hub | Getting started links |

### Nothing to write

| The change | Why |
| --- | --- |
| Not built yet, or behind a flag | A guide describes only what is built. Never "coming soon" |
| Nothing the reader sees changes (a refactor, a speed-up) | The guide is still true |

### Open questions for the owner

1. **A renamed control:** also keep the old name findable, in the step
   that uses it ("**Add User** was called **New User** before <month year>")? Until the
   owner decides, change the name and add nothing.
2. **What's new:** a list of guide changes for readers? Until the owner
   decides, there is none.
