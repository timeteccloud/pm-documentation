---
name: write-mailer
description: Write or edit an HTML email template (mailer) for a product (Sentritec, iNeighbour, …) in products/<product>/mailers/ — the template, its filled-in example and its plain-text version, rendering correctly in Outlook, Gmail and Apple Mail. Use when the user asks to create, design or change an email template, mailer or transactional email, even a one-word change.
---

# Writing a mailer

## Which product

Every mailer is for one product under `products/`. If the task does not name it,
ask. Before anything else, read `products/<product>/product.yml` (`name:`,
`owner:` and `theme: brand:`) and `products/<product>/mailers/README.md`, which
lists the product's emails and its own conventions. Where that README differs
from this skill, the README wins.

## Why this skill exists

Writing HTML email is not like writing HTML for the web. Email clients use old, inconsistent rendering engines (Outlook renders HTML with Microsoft Word; Gmail strips `<style>` blocks in some conditions; iOS Mail has its own quirks). If you write a modern flexbox/grid layout, half your recipients will see a broken mess.

This skill codifies the small number of patterns that actually work everywhere: table-based layouts, inline CSS, bulletproof buttons, conditional comments for Outlook, and a responsive single-column structure that collapses gracefully on mobile. Follow the patterns here and the email will render.

---

## Workflow

When asked to create a mailer, work through these steps:

1. **Understand the purpose.** Ask (or infer) what the email is for — marketing announcement, welcome, receipt, password reset, newsletter. The purpose drives the structure (big hero + CTA for marketing, itemized table for receipts, minimal single-CTA for auth).

2. **Collect the content.** Subject line, preheader, headline, body copy, primary CTA label + URL, any secondary content (feature list, product image, order details), footer info (company name, physical address for CAN-SPAM, unsubscribe link).

3. **Start from the product's nearest existing mailer.** If `products/<product>/mailers/` already has emails, copy the one closest in purpose, so the new email keeps the product's look (logo, colours, button shape, footer). Only for a product with no mailers yet, start from `assets/base_template.html` — don't build from scratch. It has all the email-client compatibility plumbing already wired up.

4. **Fill in content** using the block patterns in `assets/blocks.html` (hero, button, divider, feature-list, order-items, footer). These are copy-paste-ready table snippets that render correctly in Outlook.

5. **Inline the styles.** All visual styling must be inline on the element (`style="..."`) because Gmail strips `<head><style>` in many contexts. The only exception is the `<style>` block in the base template, which holds media queries for mobile (these are progressively enhanced — if they're stripped, the layout still works).

6. **Produce a plain-text alternative.** Every HTML email should ship with a plain-text version for deliverability and accessibility. Generate both unless the user explicitly says otherwise.

7. **Save the files in `products/<product>/mailers/`** (see "Output format"). Do not link to external CSS. Image paths follow the product's mailers README (Sentritec's are relative, so the previews work in the docs hub), with alt text and explicit width/height.

A product with mailers keeps the colours of its existing ones. A product with none uses `theme: brand:` from its `product.yml` as the primary colour, with the neutral defaults in `assets/tokens.md`.

---

## Core rules for email HTML

These aren't arbitrary — each one exists because an email client breaks without it.

1. **Use tables for layout, not divs with flexbox.** Outlook on Windows renders via Word and doesn't understand modern CSS layout. Every section must be a `<table role="presentation" cellpadding="0" cellspacing="0" border="0">`.

2. **Inline every style.** Use `style="..."` on each element. Don't rely on a stylesheet in `<head>` for primary styling.

3. **Set explicit widths.** Use `width="600"` attribute and `style="width:600px"` together on the main container. 600px is the safe maximum that fits Outlook's preview pane.

4. **Include a preheader.** The preheader is the preview text shown next to the subject line in the inbox. It belongs immediately after `<body>`, hidden visually but present in the markup — see the base template for the pattern.

5. **Bulletproof buttons.** Don't use `<button>`. Use a table-wrapped `<a>` with padding on the anchor and VML fallback for Outlook. See `assets/blocks.html` → "Button".

6. **Explicit image dimensions and alt text.** No missing width/height (Outlook will balloon them to full size otherwise). The email as sent needs absolute image URLs; the templates in this repo keep relative paths so the hub previews work, and the back end makes them absolute.

7. **Keep total weight under ~100 KB.** Gmail clips messages above 102 KB, hiding everything past the clip point behind a "View entire message" link. Be concise.

8. **Font stack, not web fonts.** Outlook ignores `@font-face`. Use a safe stack: `-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif`.

9. **Dark mode awareness.** Don't hard-code colors that fail in dark mode (pure black text on pure white background inverts poorly on iOS). Use slightly off-white backgrounds and dark-but-not-black text. See `references/dark_mode.md` if the user asks for explicit dark mode support.

---

## Responsive strategy

Target a 600px single-column layout on desktop that collapses to full-width on mobile (<480px). The base template's `<style>` block includes the media queries. Rules of thumb:

- One primary column, maximum 600px wide. Multi-column layouts should collapse to stacked on mobile.
- Tap targets (buttons, links) at least 44px tall on mobile.
- Body copy at least 14px, ideally 16px.
- Line length comfortable — 50-75 characters on desktop.

---

## UX Copy Voice & Tone

All email copy must use a **premium tone with UX-friendly language**:

- Warm, not corporate — "Let's get you back in" not "Reset your password"
- Reassuring — "No action needed — your account is secure" not "If you didn't request this, ignore this email"
- Action-oriented CTA labels — "Choose New Password" not "Reset Password"
- Human — "Can't find the email? Send it again" not "Didn't receive the email? Resend"
- Concise — Short headings, 2 sentences max per paragraph
- Celebratory for positive events — "You're in!" not "Application approved"

---

## Output format

Deliver three files in `products/<product>/mailers/`, named in kebab case after the event (`password-reset`):

1. `<name>.html` — the template the back end sends. Placeholders are `{{VARIABLE}}`, and the comment at the top says when the email is sent and lists each variable.
2. `<name>.example.html` — the same email with sample values filled in, for review. Use the product's demo names.
3. `<name>.txt` — the plain-text alternative. Structure it so every URL in the HTML is also present as a bare URL in the plain text.

When you change a template, change its `.example.html` and `.txt` too. Then:

- Add or update the email's row in `products/<product>/mailers/README.md`.
- Add or update its entry in the `TEMPLATES` block of `products/<product>/index.html` (`file`, `example`, `label`, `category`, `description`).
- If the product keeps a notifications list (`products/<product>/notifications/notifications.json`), set the email's status there first.
- Before renaming or removing a mailer, search the repo for its file name and update every match.

End the response with links to both files and a brief note on what you produced (which blocks from the base template you used, any placeholders the user needs to fill in before sending, any brand assumptions you made).

---

## Testing advice (include in your reply when relevant)

Suggest the user preview the email in a rendering testing tool like Litmus, Email on Acid, or Mailtrap before sending. Local inspection in a browser looks nothing like how Gmail/Outlook will render it.

---

## When the user wants something unusual

- **AMP for Email / interactive email.** Possible but niche. Ask if they have an AMP-capable ESP set up first; most don't.
- **Dark-mode-specific template.** Use `references/dark_mode.md` for the `[data-ocean-dark-mode]` / `prefers-color-scheme` patterns.
- **React Email / MJML source output.** This skill outputs HTML. If someone explicitly asks for MJML or React Email components, note that and offer to output the plain HTML they can paste into their framework of choice.

---

## Common failure modes to avoid

- Writing a pretty CSS-grid layout that only renders in the browser preview (Gmail/Outlook will destroy it).
- Forgetting the preheader — the inbox preview will pull random text from the top of the body.
- Omitting the physical postal address and unsubscribe link on marketing emails (CAN-SPAM / CASL violation).
- Using emoji in subject lines without checking rendering across clients.
- Skipping the plain-text version (hurts deliverability and accessibility).
- Embedding base64 images (many clients don't render them, and it bloats file size).

---

## Reference files

- `assets/base_template.html` — The boilerplate you start from. Always read this before writing a template.
- `assets/blocks.html` — Copy-paste blocks: hero, button, feature list, order table, divider, footer.
- `assets/tokens.md` — Default color palette, spacing, font stack.
- `references/clients.md` — Per-client rendering quirks (Outlook, Gmail, Apple Mail, Yahoo) and workarounds.
- `references/dark_mode.md` — Patterns for dark mode support.
