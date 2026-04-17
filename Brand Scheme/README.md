# NUPGE Design System

A colour, typography, and social-graphics system for the National Union of Public and General Employees. Built from the 2025 Convention style tile and expanded into full monochromatic ramps so designers and developers have flexibility across long-form layouts, data visualizations, and social content.

![Palette overview](preview/palette-overview.svg)

> The yellow-green outline marks the **anchor** — the original brand colour from the style tile. Every other step in each scale is a generated tint or shade of that anchor.

---

## What's in this repo

```
nupge-design-system/
├── README.md              ← you are here
├── tokens/
│   ├── tokens.json        ← structured palette (full metadata)
│   ├── colors.flat.json   ← flat key → hex map, friendly for D3/JS
│   ├── colors.css         ← CSS custom properties
│   ├── colors.scss        ← SCSS variables + Sass maps
│   └── tailwind.config.js ← drop-in Tailwind theme extension
├── preview/
│   └── *.svg              ← palette swatches used in this README
└── build_scales.py        ← regenerate tokens from anchor colours
```

---

## The core palette

These are the six brand colours plus the off-white from the 2025 Convention style tile. Every monochromatic scale below is built around one of them.

| Role           | Hex       | PMS       | Scale anchor |
|----------------|-----------|-----------|--------------|
| Navy (deep)    | `#003349` | PMS 2189  | `navy-deep-900` |
| Navy           | `#034A74` | PMS 654   | `navy-800` |
| Blue           | `#345D9D` | PMS 7684  | `blue-500` |
| Sky            | `#5F99AF` | PMS 7696  | `sky-400` |
| Green          | `#76BC21` | PMS 368   | `green-500` |
| Lime           | `#CDDB00` | PMS 381   | `lime-500` |
| Off-white      | `#EDF2F7` | —         | `neutral-100` |

**Tagline:** *Your Power · Your Fight · Your Union* — *Notre Pouvoir · Nos Combats · Notre Syndicat*

---

## Monochromatic scales

Each brand colour has a ten-step ramp from `50` (near-white tint) to `900` (near-black shade). The anchor from the style tile sits at whichever step its lightness naturally fits. Use lighter steps for backgrounds, fills, and illustration washes; use darker steps for type and high-contrast emphasis.

### Navy (deep) — PMS 2189

Headlines on light backgrounds, deep wash backgrounds, primary body text. The darkest of the brand navies.

![navy-deep scale](preview/scale-navy-deep.svg)

### Navy — PMS 654

Primary brand anchor. Works as a background, as heading text, and as the base for navigation surfaces.

![navy scale](preview/scale-navy.svg)

### Blue — PMS 7684

Secondary brand. Natural mid-range for buttons, links, and UI chrome. This one's comfortable at step `500`, so it ramps symmetrically.

![blue scale](preview/scale-blue.svg)

### Sky — PMS 7696

The soft accent. Good for data visualization, illustration, and breaking up heavier navy blocks. Also the bridge between the navy and green families.

![sky scale](preview/scale-sky.svg)

### Green — PMS 368

Emphasis, CTAs, approval/success states. Pairs well with navy for the classic NUPGE two-tone look.

![green scale](preview/scale-green.svg)

### Lime — PMS 381

Highlights, tagline treatments, attention grabs. Used sparingly — the tagline marks in the style tile are the canonical application. Light steps are useful as a wash; dark steps work as olive accents.

![lime scale](preview/scale-lime.svg)

### Neutrals

A generic grey ramp anchored on the brand off-white at `100`. Use for body text, borders, surfaces, and anywhere you want the brand hues to breathe.

![neutral scale](preview/scale-neutral.svg)

---

## Using the scales for social graphics

Monochromatic schemes are the workhorse of social content because they give you:

1. **Built-in hierarchy** — a headline on `navy-900`, a supporting subhead on `navy-600`, a body wash on `navy-100`. Everything reads as one family.
2. **Contrast without hunting** — any step paired with one 4+ steps away is very likely accessible (see Accessibility below).
3. **Mood range from a single hue** — the same template can feel urgent (dark + saturated) or inviting (light + soft) without leaving the brand.

Some practical combinations to start from:

- **Primary post, dark mode:** background `navy-deep-900`, headline `lime-500`, body `neutral-100`, accent divider `blue-500`.
- **Primary post, light mode:** background `neutral-100`, headline `navy-deep-900`, body `neutral-700`, accent bar `green-500`.
- **Data card:** surface `neutral-50`, chart axis `neutral-400`, primary series `blue-600`, secondary series `sky-400`, highlight `lime-500`.
- **Story / quote card:** background `blue-100`, quote text `navy-deep-900`, attribution `blue-700`, pull-quote mark `lime-500`.
- **Action / CTA card:** background `green-500`, text `navy-deep-900`, button `navy-deep-900` with `lime-500` hover.
- **Urgent / alert:** background `navy-deep-900`, accent rule `lime-500`, body `neutral-50`.

As a rule of thumb for a single post: **one navy + one accent + one neutral**. Bringing in all six families at once tends to read as stock template.

---

## Typography

| Role     | Family       | Fallback stack                                              | Notes |
|----------|--------------|-------------------------------------------------------------|-------|
| Display  | Owners       | `'Helvetica Neue', Arial, sans-serif`                       | Headlines, hero type, tagline treatments. |
| Serif    | Optima       | `'Palatino', Georgia, serif`                                | Pull quotes, editorial headers. Use sparingly. |
| Body     | Open Sans    | `-apple-system, BlinkMacSystemFont, 'Helvetica Neue', sans` | All running text, UI, captions. |

CSS variables are declared in `tokens/colors.css`:

```css
var(--nupge-font-display)
var(--nupge-font-serif)
var(--nupge-font-body)
```

---

## Installation & usage

### In Webflow

1. Open **Site Settings → Custom Code → Head Code**.
2. Paste the contents of `tokens/colors.css`.
3. Reference variables directly in style fields: `background-color: var(--nupge-navy-800)`.

### In a React/Next project

Copy `tokens/colors.css` into your global stylesheet, or import `tokens/tokens.json` and reference values programmatically:

```js
import tokens from './tokens.json';
const primary = tokens.brand.navy.scale['800']; // "#034A74"
```

### In a Tailwind project

Merge `tokens/tailwind.config.js` into your config:

```js
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        nupge: require('./tokens/tailwind.config.js').theme.extend.colors.nupge,
      },
    },
  },
};
```

Then: `class="bg-nupge-navy-800 text-nupge-lime-500"`.

### In a D3 visualization

```js
import colors from './tokens/colors.flat.json';

const scale = d3.scaleOrdinal()
  .domain(provinces)
  .range([
    colors['nupge-navy-800'],
    colors['nupge-blue-500'],
    colors['nupge-sky-400'],
    colors['nupge-green-500'],
  ]);
```

Or for a sequential scale (e.g. choropleth):

```js
const ramp = d3.scaleLinear()
  .domain([0, 1])
  .range([colors['nupge-blue-100'], colors['nupge-blue-800']])
  .interpolate(d3.interpolateHcl);
```

---

## Semantic aliases

Named roles that map onto the palette, so that if a colour decision changes later, code and CSS don't have to. Defined in `tokens/colors.css`:

| Alias | Maps to | Use for |
|-------|---------|---------|
| `--nupge-bg` | `neutral-100` | Page background |
| `--nupge-surface` | `#FFFFFF` | Cards, modals, raised surfaces |
| `--nupge-text` | `navy-deep-900` | Primary body and headline text |
| `--nupge-text-muted` | `neutral-600` | Secondary text, captions |
| `--nupge-primary` | `navy-800` | Primary brand colour for UI |
| `--nupge-primary-hover` | `navy-deep-900` | Hover / pressed state |
| `--nupge-accent` | `green-500` | Buttons, CTAs, approval |
| `--nupge-highlight` | `lime-500` | Attention, tagline flourishes |
| `--nupge-link` | `blue-500` | Inline links |
| `--nupge-border` | `neutral-200` | Dividers, input borders |

---

## Accessibility

Contrast ratios of each brand anchor against white and black (WCAG 2.1):

| Anchor | vs `#FFFFFF` | vs `#000000` | Notes |
|---|---|---|---|
| `navy-deep` `#003349` | **13.4 : 1** | 1.6 : 1 | Pairs with white at any text size (AAA). |
| `navy` `#034A74` | **9.4 : 1** | 2.2 : 1 | Pairs with white at any text size (AAA). |
| `blue` `#345D9D` | **6.6 : 1** | 3.2 : 1 | Pairs with white for normal text (AA). |
| `sky` `#5F99AF` | 3.2 : 1 | **6.7 : 1** | Pairs with black/dark text only. |
| `green` `#76BC21` | 2.3 : 1 | **9.0 : 1** | Pairs with black/dark text only. Fails as a text colour on white. |
| `lime` `#CDDB00` | 1.5 : 1 | **13.7 : 1** | Background only, paired with navy. Never use lime as text on white. |

**Rules of thumb:**

- For body copy: aim for step `700` or darker on a light background, or step `200` or lighter on a dark background.
- Lime and green should be treated as **background or large-element** colours. They don't have enough contrast with white to serve as text.
- For chart text and labels: use `neutral-700` minimum on a white/off-white background.

---

## Regenerating the tokens

If you add a new anchor colour or adjust the scale targets, run:

```bash
python3 build_scales.py      # regenerate tokens.json
python3 build_formats.py     # regenerate CSS / SCSS / Tailwind / flat JSON
python3 build_previews.py    # regenerate swatch SVGs
```

Scripts have no dependencies beyond Python 3.8+.

---

## Source

Anchors are taken verbatim from the NUPGE 2025 Convention style tile (see `2405-NUPGE-convention-style-tile-v1.pdf`). Scales are generated programmatically via HSL interpolation with gentle desaturation at the tint and shade extremes.

---

## License

Brand assets (anchor colours, tagline, wordmarks) remain the property of NUPGE. The scale-generation code and token build scripts are free to reuse within NUPGE and component organizations.
