# Sentritec

Sentritec One's documents, and the docs hub that shows them (`index.html`).
Owner: Aisyah Razali, who settles open questions and confirms documents.

## Document types

| Folder | What it holds | Written from | How to update |
| --- | --- | --- | --- |
| `srs/` | One SRS per module | The prototype (`../SentriTec`) | Edit `srs/gen_<module>_srs.py` and run it. See `toolkit/srs/README.md`. |
| `user-guide/` | One user guide per module, one section per task | The web portal (`../sentritec-web`) and the Sentritec Pass app (`../sentritec-mobile`) | Edit `user-guide/src/<guide>.md`, then run `python user-guide/build_guides.py <guide>`. |
| `mailers/` | The emails Sentritec sends | The email templates | See [mailers/README.md](mailers/README.md). |
| `notifications/` | One page per module listing its notifications | `notifications/notifications.json` | Edit the JSON, then run `python toolkit/notifications/build_list.py products/sentritec` from the repo root. |
| `others/` | Links, Device Login Fallback, Empty States | — | Edit the HTML directly. |

`_assets/` holds the Sentritec logo and other images more than one document uses.

The SRS describes the product before it is built, so it reads the prototype. A
user guide describes what customers actually get, so it reads the live code.
`product.yml` names each repo and its branch.

## Rules that matter

- **Never edit a built page by hand.** SRS, user guide and notification pages are
  built from their source. The next build overwrites a hand edit.
- **Confirmed SRSs are frozen.** An SRS without `draft: true` in `index.html` is
  confirmed. Change it only when Aisyah asks for that document by name.
- **Read the rules before writing.** The SRS writing rules are in the
  `write-srs` skill and the user guide rules in the `write-user-guide` skill
  (`../../.claude/skills/`). Sentritec's own names and values for each are in
  `house-style/`.
- **Notification IDs are fixed** (`NT-US-01`). Never renumber or reuse one. Mark a
  dropped notification Deprecated instead of deleting it.

`CLAUDE.md` in this folder has the full rules for each type.

## Files in this folder

| File | What it is |
| --- | --- |
| `index.html` | The docs hub, built from the shared hub (`python toolkit/hub/build_hub.py products/sentritec`). Edit only its `TEMPLATES` list (every document the hub shows) and `DOC_TYPES`; anything else is changed in `toolkit/hub/hub.html`. |
| `product.yml` | Sentritec's settings: source repos, branches, guide sections, theme colour, CSV templates. |
| `house-style/` | Sentritec's own names and values: `user-guide.md` for the user guides, `srs.md` for the SRSs (with `srs-style-guide.md`, the same rules written for people to read). |
| `_product.py` | Lets Sentritec's scripts read `product.yml`. |
