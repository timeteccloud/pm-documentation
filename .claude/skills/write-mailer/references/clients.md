# Email Client Rendering Reference

Quick reference for rendering quirks across major email clients and how to work around them.

---

## Outlook (Windows) — Word Rendering Engine

**Engine:** Microsoft Word (not a browser engine)

### What works
- Tables, inline styles, basic CSS (font, color, padding, margin on `<td>`)
- `bgcolor` attribute on `<td>` and `<table>`
- VML for rounded buttons and background images
- Conditional comments: `<!--[if mso]>` and `<!--[if !mso]><!-->`
- `width` attributes on `<table>`, `<td>`, `<img>`

### What breaks
- `border-radius` — completely ignored
- `background-image` on `<td>` (use VML instead)
- `max-width` — ignored; must use `width` attribute
- `<div>` based layouts — floats, flexbox, grid all fail
- `padding` on `<p>`, `<a>`, `<span>` — only works on `<td>`
- `line-height` in `<p>` tags — inconsistent
- `<style>` block — partially supported in newer versions (2016+), unreliable in 2013
- CSS `display: none` sometimes ignored
- Animated GIF — shows only the first frame
- SVG — not supported

### Workarounds
- Use VML for rounded buttons (see `blocks.html` bulletproof button)
- Use `<!--[if mso]>` conditional comments to serve Outlook-specific markup
- Set `width` as an HTML attribute, not just CSS
- Add `mso-table-lspace: 0pt; mso-table-rspace: 0pt` on all tables
- Use `<v:roundrect>` for rounded corners
- For background images use `<v:fill>` inside `<v:rect>`

---

## Outlook (Mac) — WebKit Engine

**Engine:** WebKit

### What works
- Most modern CSS including `border-radius`, `background-image`
- Media queries
- `<style>` block
- Animated GIFs
- SVG (recent versions)

### What breaks
- Does not support `<!--[if mso]>` conditional comments (they are ignored, which is correct behavior)
- Some inconsistencies with `line-height` in nested tables

### Workarounds
- Generally no workarounds needed; treat like a modern email client
- Test separately from Outlook Windows — they are completely different rendering engines

---

## Gmail

**Engine:** Custom renderer (strips and re-processes HTML)

### What works
- Inline styles (always use inline styles for Gmail)
- Basic CSS properties: color, font, padding, margin, background-color, border
- `<style>` block — supported in Gmail web and Android app (since 2016), but NOT in IMAP/POP clients or some older mobile versions
- `<table>` based layouts
- `background-color` inline

### What breaks
- `<style>` block stripped in some scenarios: non-Gmail accounts accessed via Gmail app, IMAP/POP
- `<link>` stylesheet tags — always stripped
- `background-image` — stripped
- `position` (absolute, relative, fixed) — stripped
- `float` — stripped
- Media queries — only work when `<style>` is supported (Gmail web, Gmail Android)
- `display: none` in `<style>` — unreliable
- Class names may be renamed/prefixed
- Embedded `<form>` elements stripped
- `margin` on `<body>` — stripped

### Workarounds
- Always inline your styles; treat `<style>` block as progressive enhancement
- Use `align="center"` attribute instead of `margin: 0 auto`
- For spacing use `padding` on `<td>`, not `margin` on block elements
- Use table-based layouts exclusively
- Prefix `<style>` class names with `u-` or similar to avoid conflicts with Gmail's own classes

---

## Apple Mail (macOS & iOS)

**Engine:** WebKit

### What works
- Nearly everything: CSS3, media queries, `<style>` block, animations
- `border-radius`, `box-shadow`, gradients
- `background-image`, `background-size`
- SVG
- `prefers-color-scheme` media query (iOS 13+, macOS Mojave+)
- Animated GIFs
- `<video>` tag (iOS)
- Web fonts via `@font-face` (with fallback)

### What breaks
- Very few things; Apple Mail is the most capable email client
- `@import` for web fonts can be slow

### Workarounds
- Use Apple Mail as your "ideal" rendering target
- Leverage `prefers-color-scheme` for dark mode (Apple Mail is the best client for this)
- Always provide fallbacks for features you use here, since other clients won't support them

---

## Yahoo Mail

**Engine:** Custom renderer

### What works
- Inline styles
- `<style>` block (since ~2015)
- Basic CSS: color, font, padding, background-color
- `<table>` layouts
- Media queries (in `<style>`)

### What breaks
- `background-image` in inline styles — stripped
- Some shorthand CSS properties may be stripped (use longhand: `padding-top`, `padding-right`, etc.)
- `max-width` — unreliable; always set explicit `width`
- `float` — stripped
- Class/ID attribute values may be prefixed or renamed
- Animated GIFs — works but may be slow to load

### Workarounds
- Use `bgcolor` attribute as fallback for `background-color`
- Set explicit widths on tables with both HTML `width` attribute and inline CSS
- Avoid CSS shorthand; use longhand properties
- Test with Yahoo Mail specifically since its rendering has changed multiple times over the years

---

## Samsung Mail

**Engine:** Android System WebView (varies by device/version)

### What works
- Inline styles
- `<style>` block (newer versions)
- Basic table layouts
- `background-color`
- Standard CSS properties

### What breaks
- Older versions strip `<style>` entirely
- Media queries — inconsistent support depending on Android version
- `max-width` — may be ignored on older devices
- Dark mode handling is unpredictable (Samsung applies its own color inversion)
- Web fonts — not supported

### Workarounds
- Always inline critical styles; do not rely on `<style>` block alone
- Set both `width` attribute and inline `width` + `max-width` on container tables
- Test on actual Samsung devices — emulators may not reflect Samsung Mail behavior
- For dark mode, use high-contrast colors that remain legible when inverted
- Keep image alt text short and styled (Samsung may show alt text more prominently on slow connections)

---

## General Best Practices

| Technique | Outlook Win | Gmail | Apple Mail | Yahoo | Samsung |
|---|---|---|---|---|---|
| Inline styles | Yes | Yes | Yes | Yes | Yes |
| `<style>` block | Partial | Partial | Yes | Yes | Partial |
| Media queries | No | Partial | Yes | Yes | Partial |
| `border-radius` | No (use VML) | Yes | Yes | Yes | Yes |
| `background-image` | No (use VML) | No | Yes | No | Yes |
| SVG | No | No | Yes | No | Partial |
| Animated GIF | Frame 1 only | Yes | Yes | Yes | Yes |
| Dark mode control | `[data-ogsc]` | None | `prefers-color-scheme` | None | None |

### Universal rules
1. Build with tables, inline styles, and `width` attributes
2. Treat `<style>` block as progressive enhancement
3. Test in Litmus, Email on Acid, or real devices
4. Always set `role="presentation"` on layout tables
5. Always include `alt` text on images
6. Keep total email width at 600px or narrower
