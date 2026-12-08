# Email Design Tokens

Defaults for a product with no mailers yet. A product that has mailers keeps
the look of its existing ones; copy their colours instead of these.

`#7C3AED` (and `#5B21B6`) in `base_template.html` and `blocks.html` is a
placeholder for the product's brand colour: replace it with `theme: brand:`
from `products/<product>/product.yml`.

## Brand Colors
| Token | Value | Usage |
|-------|-------|-------|
| Primary | `theme: brand:` in product.yml (placeholder `#7C3AED`) | CTA buttons, links, accents |
| Primary Dark | a darker shade of Primary (placeholder `#5B21B6`) | Button hover state (for clients that support it) |
| Ink | `#111827` | Body text |
| Secondary Text | `#4B5563` | Subheadings, secondary copy |
| Muted | `#9CA3AF` | Captions, timestamps, footer text |
| Background | `#F9F9F9` | Email body background (not pure white — dark mode safe) |
| Surface | `#FFFFFF` | Content card/container background |
| Border | `#E5E0F0` | Dividers, table borders |
| Success | `#10B981` | Success states, confirmation |
| Warning | `#F59E0B` | Warnings, pending states |
| Error | `#EF4444` | Error messages |

## Spacing
| Token | Value |
|-------|-------|
| Container width | `600px` |
| Container padding | `24px` (sides), `32px` (top/bottom) |
| Section gap | `24px` |
| Paragraph gap | `16px` |
| Button padding | `14px 28px` |

## Typography
```
Font stack: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif
```

| Element | Size | Weight | Color |
|---------|------|--------|-------|
| Headline (h1) | `24px` | `700` | `#111827` |
| Subheadline (h2) | `18px` | `600` | `#111827` |
| Body | `16px` | `400` | `#4B5563` |
| Small / Caption | `13px` | `400` | `#9CA3AF` |
| Button label | `16px` | `600` | `#FFFFFF` |
| Preheader | `1px` | — | Hidden |

## Button Style
```
Background: Primary
Text: #FFFFFF
Border-radius: 6px
Padding: 14px 28px
```

## Logo
- URL: Use absolute URL to hosted logo
- Width: `140px`
- Alt text: the product's name (`name:` in product.yml)
