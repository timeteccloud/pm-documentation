# Dark Mode Patterns for Email

How to handle dark mode across different email clients.

---

## Client Support Overview

| Client | Detection Method | Level of Control |
|---|---|---|
| Apple Mail (iOS/macOS) | `prefers-color-scheme` | Full control |
| Outlook (Windows) | `[data-ogsc]` attribute | Partial control |
| Outlook (Mac) | `prefers-color-scheme` | Full control |
| Gmail (Android/Web) | None — auto-inverts | No control |
| Yahoo Mail | None | No control |
| Samsung Mail | None — auto-inverts | No control |

---

## 1. Meta Tag Setup

Add these to the `<head>` of your email to declare dark mode support:

```html
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
```

And in your `<style>` block:

```css
:root {
  color-scheme: light dark;
  supported-color-schemes: light dark;
}
```

This tells clients like Apple Mail that your email is dark-mode-aware.

---

## 2. Apple Mail / iOS Mail — prefers-color-scheme

Apple Mail provides full dark mode support via the standard CSS media query. This is the best-supported and most predictable dark mode implementation.

```html
<style>
  @media (prefers-color-scheme: dark) {
    /* Background */
    .email-bg {
      background-color: #1a1a2e !important;
    }
    .email-container {
      background-color: #16213e !important;
    }

    /* Text */
    .text-dark {
      color: #e0e0e0 !important;
    }
    .text-muted-dark {
      color: #a0a0a0 !important;
    }

    /* Links */
    .link-dark {
      color: #A78BFA !important; /* Lighter purple for dark backgrounds */
    }

    /* Images: swap logo for dark version */
    .logo-light {
      display: none !important;
    }
    .logo-dark {
      display: block !important;
    }
  }
</style>
```

### Logo swap pattern

```html
<!-- Light mode logo (default) -->
<img src="logo-dark-on-light.png" alt="Product Name" class="logo-light"
     style="display: block; width: 160px; height: auto;">

<!-- Dark mode logo (hidden by default, shown in dark mode) -->
<!--[if !mso]><!-->
<div class="logo-dark" style="display: none; mso-hide: all;">
  <img src="logo-light-on-dark.png" alt="Product Name"
       style="display: block; width: 160px; height: auto;">
</div>
<!--<![endif]-->
```

---

## 3. Outlook (Windows) — [data-ogsc]

Outlook desktop dark mode wraps your email in a container with `[data-ogsc]` (for partial dark mode) and `[data-ogsb]` (for full dark mode). These are attribute selectors you can target in your `<style>` block.

```html
<style>
  /* Outlook dark mode - partial (changes text but not backgrounds) */
  [data-ogsc] .email-container {
    background-color: #1e1e1e !important;
  }
  [data-ogsc] .text-primary {
    color: #ffffff !important;
  }
  [data-ogsc] .text-secondary {
    color: #cccccc !important;
  }

  /* Outlook dark mode - full (changes both text and backgrounds) */
  [data-ogsb] .email-container {
    background-color: #1e1e1e !important;
  }
  [data-ogsb] .text-primary {
    color: #ffffff !important;
  }
</style>
```

**Important:** Outlook dark mode support is inconsistent across versions. Outlook 365 behaves differently from Outlook 2019. Always test with real Outlook installations.

---

## 4. Gmail — No Control

Gmail applies its own dark mode color inversion automatically. You cannot override it with CSS. Gmail will:

- Invert light backgrounds to dark
- Invert dark text to light
- Attempt to maintain contrast ratios
- Sometimes invert image colors (especially transparent PNGs)

### Mitigation strategies

Since you cannot prevent Gmail's inversion, design defensively:

- **Avoid pure white (#FFFFFF) backgrounds** — use off-white (#F9F9F9). Gmail is less aggressive inverting near-white.
- **Avoid pure black (#000000) text** — use near-black (#111827). Same reason.
- **Use opaque image backgrounds** — transparent PNGs may get inverted. Add a solid background color to images or use JPG/opaque PNG.
- **Test with a dark-mode Android device** — Gmail dark mode on Android is the most aggressive inverter.

---

## 5. Safe Color Choices

Colors that look acceptable in both light and dark modes without requiring any media query overrides:

### Backgrounds
| Usage | Light Mode | Dark Mode (auto-inverted) | Notes |
|---|---|---|---|
| Email body | `#F9F9F9` | Inverts to near-black | Off-white avoids harsh inversion |
| Content area | `#FFFFFF` | Inverts to dark gray | Acceptable |
| Accent section | `#7C3AED` | Usually preserved | Saturated colors survive inversion |

### Text
| Usage | Light Mode | Dark Mode (auto-inverted) | Notes |
|---|---|---|---|
| Primary text | `#111827` | Inverts to near-white | Good contrast both ways |
| Secondary text | `#6B7280` | Inverts to medium gray | Acceptable |
| On-purple text | `#FFFFFF` | Usually preserved | White on brand color works |

### Brand colors
| Color | Hex | Dark-safe? | Notes |
|---|---|---|---|
| Primary purple | `#7C3AED` | Yes | Saturated enough to survive inversion |
| Light purple (dark mode links) | `#A78BFA` | Yes | Good on dark backgrounds |
| Success green | `#059669` | Yes | |
| Error red | `#DC2626` | Yes | |
| Warning amber | `#D97706` | Caution | May become hard to read on inverted backgrounds |

---

## 6. Complete Dark Mode Style Block

Copy this into your email's `<style>` block for comprehensive dark mode support:

```html
<style>
  /* Declare dark mode support */
  :root {
    color-scheme: light dark;
    supported-color-schemes: light dark;
  }

  /* === Apple Mail / iOS === */
  @media (prefers-color-scheme: dark) {
    .email-bg          { background-color: #1a1a2e !important; }
    .email-container   { background-color: #16213e !important; }
    .footer-bg         { background-color: #111827 !important; }

    .h1-dark           { color: #f3f4f6 !important; }
    .text-dark         { color: #e0e0e0 !important; }
    .text-muted-dark   { color: #9ca3af !important; }
    .link-dark         { color: #a78bfa !important; }

    .border-dark       { border-color: #374151 !important; }
    .divider-dark      { border-top-color: #374151 !important; }

    .btn-dark          { background-color: #8B5CF6 !important; }

    .logo-light        { display: none !important; }
    .logo-dark         { display: block !important; }

    .img-dark-bg       { background-color: #16213e !important; }
  }

  /* === Outlook (Windows) dark mode === */
  [data-ogsc] .email-container  { background-color: #1e1e1e !important; }
  [data-ogsc] .h1-dark          { color: #ffffff !important; }
  [data-ogsc] .text-dark        { color: #e0e0e0 !important; }
  [data-ogsc] .text-muted-dark  { color: #a0a0a0 !important; }
  [data-ogsc] .link-dark        { color: #a78bfa !important; }
  [data-ogsc] .border-dark      { border-color: #444444 !important; }

  [data-ogsb] .email-container  { background-color: #121212 !important; }
  [data-ogsb] .h1-dark          { color: #ffffff !important; }
  [data-ogsb] .text-dark        { color: #e0e0e0 !important; }
</style>
```

---

## 7. Testing Checklist

- [ ] Apple Mail (macOS) — light and dark
- [ ] iOS Mail — light and dark
- [ ] Outlook 365 (Windows) — light and dark
- [ ] Outlook 2019 (Windows) — light and dark
- [ ] Outlook (Mac) — light and dark
- [ ] Gmail (Android) — dark mode enabled
- [ ] Gmail (Web) — dark mode via browser/OS
- [ ] Samsung Mail — dark mode enabled

Use Litmus or Email on Acid to preview across clients. For Gmail dark mode, you must test on a real Android device with system dark mode enabled.
