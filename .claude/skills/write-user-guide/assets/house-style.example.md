# House style — <Product>

<!-- A new product copies this file to products/<product>/house-style/user-guide.md,
     keeps every heading and replaces each <placeholder>. Sentritec's
     (products/sentritec/house-style/user-guide.md) is a filled-in example. -->

<Product>'s own values for its user guides. The shared rules are in the
`write-user-guide` skill (`.claude/skills/write-user-guide/`); this file adds
what only <Product> uses. Its sources, owner, guide sections, theme colour and
CSV templates are in `product.yml`.

## Owner

**<name>** owns these rules, settles every open question and confirms each
guide (removes `draft: true` in `index.html`).

## Sources for user guides

Guides describe the real product, not the prototype. Read the code on the
branches named in `product.yml`, pulled first. Until the product has live code,
read its prototype.

| App | Repo (folder) | Where to look |
| --- | --- | --- |
| <the web portal> | `<folder>` (branch <branch>) | <the folders for pages, dialogs, the side menu and routes; any old code to ignore> |
| <the mobile app> | `<folder>` (branch <branch>) | <the folder for screens; the file holding the screen text> |

Where the real product and the prototype differ, the guide follows the real
product. Tell the owner about the difference.

## Product names

- **<Product name>** — <what it is>. <Each app's name, if it has more than one.>
- <How the names are spelled and capitalised, in titles too, and the spellings never to use.>
- Portals named in a guide's `portal:` front matter: **<portal>**, **<portal>**.

## Top admin role

**<The role with every permission>.** It is `top_admin_role:` in `product.yml`; the build names it in each
page's permission line: "**<role>**, or a role that includes permission on **<module>**",
and "If you are not sure, ask your <role>."

## Example person

**<Full name>** in the **<group>** group, the same person every <Product> SRS
uses. Where a screen can only show demo data that does not include them, name
who the screenshot shows in its alt text.

## One word per thing

Added to the shared table in the style guide:

| Use | Not |
| --- | --- |
| <the product's word> | <the words not to use for it> |

## Guide sections

The left list's sections, in reading order (`user_guide_sections:` in
`product.yml` lists the same names). Grouped by what the reader is trying to
do, not by module name.

| Section | Guides about |
| --- | --- |
| Getting started | Signing in, finding your way round, the first setup tasks in order, your own profile |
| <section> | <modules> |

## Banned words

Added to the shared style gate. Same format as the block in the style guide.

```style-gate
product name :: (?-i:<wrong spelling>|<wrong spelling>) :: <the right spelling>
```
