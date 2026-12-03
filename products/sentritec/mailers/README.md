# Sentritec mailers

The email templates Sentritec sends, with a filled-in preview of each.

## Files per email

| File | What it is |
| --- | --- |
| `<name>.html` | The template the back end sends. Placeholders are `{{VARIABLE}}`; the comment at the top lists each one. |
| `<name>.example.html` | The same email with sample values filled in, for review. Opened from the docs hub. |
| `<name>.txt` | The plain-text version, sent alongside the HTML. It carries every link the HTML has, as a bare URL. |

When you change a template, change its `.example.html` and `.txt` too.

## The emails

| Email | Sent when | Status |
| --- | --- | --- |
| `admin-access-granted` | A user is made an admin. | Built |
| `admin-role-changed` | An admin's role is changed. | Built |
| `admin-access-removed` | A user's admin role is removed. | Built |
| `user-invitation` | An admin sends a user the Sentritec Pass invitation. | Built |
| `temporary-key` | An admin creates a temporary key for a guest with an email address. | Built |
| `magic-link` | A person asks for a sign-in link. | Built |
| `password-reset` | A person asks for a password reset. | Built |
| `reseller-preview` | A reseller is invited to preview Sentritec One and Sentritec Pass. | Specified |
| `admin-invitation` | A user is invited as an admin. | Deprecated |
| `verify-password` | A Pass user sets a new password in Sentritec Pass. | Deprecated |

Statuses come from `../notifications/notifications.json`; update them there first.
Deprecated emails are no longer sent and are kept for reference only, so they have
no `.txt`.

## Folders

- `images/icons/`, `images/badges/` — icons, app-store badges and sample QR codes used only by these emails.
- `landing/` — pages an email's button opens (`password-verified.html`, from `verify-password`).
- The Sentritec logo is shared with the hub, so it lives in `../_assets/brand/`.

Image paths in the templates are relative, so the previews work in the docs hub.

## Before renaming or removing a file

Other documents link to these files by name: the docs hub (`../index.html`),
`../notifications/notifications.json` and the module pages built from it, and the
SRS generators and their changelogs in `../srs/`. Search the repo for the file name
and update every match.
