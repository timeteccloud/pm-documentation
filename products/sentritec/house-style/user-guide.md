# House style — Sentritec

Sentritec's own values for its user guides. The shared rules are in the
`write-user-guide` skill (`.claude/skills/write-user-guide/`); this file adds
what only Sentritec uses. Its sources, owner, guide sections, theme colour and
CSV templates are in `product.yml`.

(Sentritec's SRSs have their own house style, `srs.md` in this folder.)

## Owner

**Aisyah Razali** owns these rules, settles every open question and confirms
each guide (removes `draft: true` in `index.html`).

## Sources for user guides

Guides describe the real product, not the prototype (the SRSs keep the
prototype). Read the code on the branches named in `product.yml`, pulled first.

| App | Repo (folder) | Where to look |
| --- | --- | --- |
| Sentritec One, User Admin Portal | `sentritec-web` (branch master) | `web-portal/admin/pages/` for the pages, `web-portal/admin/components/` for dialogs and wizards, `web-portal/admin/components/layout/` and `web-portal/shared/components/layout/` for the side menu and top bar, `web-portal/admin/App.tsx` for routes, `web-portal/shared/` for pages and parts shared with the other portals (profile, reports, permissions), `web-portal/src/pages/auth/` for sign-in and password pages. |
| Sentritec Pass (mobile) | `sentritec-mobile` (branch main) | `lib/v2/` (current app; `lib/v1/` is old). Screen text, letter for letter: `lib/v2/l10n/app_en.arb`. |

Where the real product and the prototype differ, the guide follows the real
product. Tell the owner about the difference.

## Product names

- **Sentritec One** — the web portal. **Sentritec Pass** — the mobile app.
- Lowercase t, in titles too: never "SentriTec".
- Portals named in a guide's `portal:` front matter: **User Admin Portal**,
  **Partner Portal**, **SentriTec Admin** (as the product labels it).

## Top admin role

**Full Access Admin.** It is `top_admin_role:` in `product.yml`; the build names it in each page's
permission line: "You need **Full Access Admin**, or a role that includes
permission on **<module>**." Use the module names as the role editor spells
them (Settings › Admins & Roles).

## Example person

**Ali Rahman** in the **Finance** group, the same person every Sentritec SRS
uses. Where a screen can only show demo data that does not include him, name
who the screenshot shows in its alt text.

## One word per thing

Added to the shared table in the style guide:

| Use | Not |
| --- | --- |
| the Sentritec Pass app | the app, the mobile app |
| guest | visitor |
| SSO | single sign-on |
| who can access a door, has access to | who can open a door, who opens (for permission; "open" stays for the act: "a keycard that opens the door") |

## After signing in

Never name the page that opens after signing in: it is not always the
**Dashboard**. A reader who came from a link, such as a report download in
an email, lands on that link's page. End a sign-in task at the step that signs in.

## Guide sections

Sentritec has two left lists, each with its own address on the help site
(`user_guide_lists:` in `product.yml`). A guide's `portal:` puts it in one:

- `portal: User Admin Portal`: the **Sentritec One** list (help.sentritec.io/one/),
  for admins. Every task done in the web portal goes here, including those that
  set up the app for others: giving app access, the geofence and Wi-Fi limits,
  temporary key rules.
- `portal: Sentritec Pass`: the **Sentritec Pass** list (help.sentritec.io/pass/),
  for the people who use the app. Only tasks done in the app go here.

A task that has steps in both goes in each list for its own part, and each
links to the other.

### Sentritec One

The sections, in reading order (`user_guide_sections:` in `product.yml` lists
the same names). Grouped by what the reader is trying to do, not by module name.

| Section | Guides about |
| --- | --- |
| Getting started | Signing in, finding your way round, the first setup tasks in order, your own profile |
| Configuration | Making Sentritec One match the building, set up once and changed only when the building or its hardware changes: sites, buildings and floors; devices and what is wired to them; doors; and how doors can be unlocked, including the limits on phone unlocking |
| Users and credentials | Who the people are and what they open doors with: users, user groups, credentials, and giving people the Sentritec Pass app |
| Access control | Which doors people can open, and when: access levels, door schedules and exceptions, holidays, temporary keys, unlocking a door from Sentritec One |
| Emergency response | What to do when something goes wrong: lockdowns, roll calls, door alarms |
| Monitoring and reports | What happened: event log, reports and audit trail |
| Integrations | Beta features that connect Sentritec One to other services: space management and alert integration |
| Account and settings | Who runs Sentritec One: organisation settings, admins and roles |
| Security | How people sign in: single sign-on and SCIM provisioning |

To place a page, first ask whether it is about Sentritec One as a whole (signing
in, the organisation, admins, single sign-on) or about doors and access. Then
pick the section by the job the reader is doing, not by where the screen sits in
the portal's menu. **Mobile Restriction** sits under **Settings**, but it decides
how doors unlock, so it belongs in Configuration.

A page that could sit in two sections goes where most readers would look first,
and the other section links to it.

### Sentritec Pass

The sections, in reading order (`sections:` under `pass:` in
`user_guide_lists:`).

| Section | Guides about |
| --- | --- |
| Getting started | Installing the app, signing in, keeping the app up to date and signing out |
| Access control | Opening doors with the phone and giving guests temporary keys: Remote Unlock, Bluetooth Unlock, favourite doors, temporary keys |
| Account and settings | The reader's own profile, password, passkey and the app's settings |

## Banned words

Added to the shared style gate. Same format as the block in the style guide.

```style-gate
product name :: (?-i:SentriTec (One|Pass)|Sentritec one|Sentritec pass) :: Sentritec One / Sentritec Pass
```
