# Noeta Advisory — Design Guidelines (v2, "Clear Water")

This guide describes the v2 look of the Noeta Advisory website. It follows the
visual direction of the reference site Ronak chose: a calm deep-teal palette,
a modern sans paired with an italic serif accent, pill buttons and soft rounded
cards. Every new page, post graphic or document that should match the website
follows these rules.

> Content rules have not changed: brand-only voice ("we / us"), no personal names
> or photos of people, no statistics or testimonials we can't verify, no TRN or
> licence numbers, and legal work always "through licensed partners".

---

## 1. Personality

- **Clear:** generous white space, one idea per section, short sentences.
- **Calm and confident:** deep teal, quiet motion, no loud gradients or glow.
- **Human:** an italic serif word in a headline adds warmth ("one trusted *adviser.*").
- **Not generic:** no stock photos of people, no abstract 3D shapes, no navy and gold.

## 2. Colour tokens

| Token | Hex | Use |
|---|---|---|
| `--ink` | `#0E1B1D` | Headings, primary text on light |
| `--text` | `#37474A` | Body copy |
| `--muted` | `#6C7B7E` | Labels, captions, secondary text |
| `--teal-950` | `#082327` | Top of hero gradient, footer |
| `--teal-900` | `#0A2A2F` | Dark sections, dark cards |
| `--teal-800` | `#0E3C45` | Hero gradient middle |
| `--teal-700` | `#134B56` | **Accent**: italic serif words, links, active states |
| `--teal-600` | `#1D5E68` | Hover on dark, chart lines |
| `--teal-500` | `#2A6D76` | Gradient stop, icons |
| `--mint` | `#A9D8DA` | Accent on dark (italic words, ticks, dots) |
| `--mist` | `#E4EDEF` | Hairlines, chips, quiet fills |
| `--mist-2` | `#F1F6F7` | Tinted section cards |
| `--white` | `#FFFFFF` | Page background, cards |

**Hero gradient (top to bottom):** `#082327 0%` → `#0E3C45 34%` → `#2A6D76 62%` → `#A9CCCF 84%` → `#FFFFFF 100%`.

Rules: one accent colour (teal-700 on light, mint on dark). Red is used only for
"due in 14 days or less" on deadlines (`#B04A3A`).

## 3. Typography

| Role | Font | Weight | Size (desktop) | Tracking | Line height |
|---|---|---|---|---|---|
| Display (H1) | Instrument Sans | 500 | 64–78px | −0.045em | 0.98 |
| Section title (H2) | Instrument Sans | 500 | 44–54px | −0.04em | 1.04 |
| Card title (H3) | Instrument Sans | 500 | 22–26px | −0.03em | 1.18 |
| Accent word | Instrument Serif *italic* | 400 | same as heading | −0.02em | same |
| Body | Instrument Sans | 400 | 17px | −0.01em | 1.55 |
| Small / caption | Instrument Sans | 400 | 14.5px | 0 | 1.5 |
| Eyebrow label | Instrument Sans | 500 | 12px, UPPERCASE | +0.09em | 1.2 |

- Every H1/H2 may have **one** italic serif accent word, usually the last word, in teal-700 (mint on dark).
- Numbers in process steps use Instrument Serif italic ("01", "02").
- Fonts are embedded in `assets/css/fonts.css`, so the site works offline.

## 4. Layout and spacing

- Max content width **1200px**, side padding `clamp(20px, 4vw, 40px)`.
- Section padding `clamp(80px, 10vw, 140px)` top and bottom.
- Spacing scale (px): 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.
- Section header: eyebrow + H2 on the left, a short intro paragraph on the right, aligned to the bottom.
- Tinted sections sit inside a rounded "sheet" (`--mist-2`, radius 28px) instead of full-bleed colour.

## 5. Shape

| Element | Radius |
|---|---|
| Buttons, chips, pills, nav CTA | 100px (pill) |
| Cards | 24px |
| Large sheets, CTA block, hero arch base | 28–40px |
| Hero arch | top 260px (semi-circle), bottom 28px |
| Inputs | 14px |

Borders are 1px `--mist` on light and `rgba(255,255,255,.14)` on dark. Shadows are rare and soft:
`0 30px 60px -40px rgba(8,35,39,.45)`.

## 6. Components

- **Eyebrow:** 6px dot + uppercase label. On the hero it sits in a glass pill.
- **Primary button:** white (on dark) or teal-900 (on light) pill, label + a 28px round icon badge with an arrow on the right. On hover the badge rotates −45° and nudges right.
- **Secondary button:** glass pill (`rgba(255,255,255,.1)`, 1px white 18% border) on dark, outline pill on light.
- **Glass card (on dark):** `rgba(255,255,255,.08)` fill, 1px white 14% border, 20px blur, radius 24px.
- **Chip:** small pill, 1px border, 13px text.
- **Service list:** big numbered rows (01–16, 26–36px title) with a round icon button; the active row turns teal and a sticky detail panel on the right updates.
- **Comparison:** two cards side by side, "Many advisers" (light, × marks) versus "Noeta Advisory" (dark, ✓ marks in mint).
- **Process:** dark section, horizontal line with dots, glass cards with serif italic numerals.
- **CTA block:** rounded teal gradient card with a self-drawing line chart on the right.
- **Footer** (mirrors the reference): white background. (1) A mist "Deadline alerts" card with a pill label, a heading with an italic last word, and an email field plus a Subscribe pill (it opens the visitor's email app). (2) The brand column (wordmark, one-line description, phone, email, address), then three link columns, Explore, Resources and Connect, with small uppercase labels. (3) A giant "NOETA" wordmark in capitals, Instrument Sans 700, letter-spacing -0.045em, sized at `100cqw / 3.44` so it fills the full content width edge to edge. (4) A disclaimer line, then a hairline and the copyright with the legal links.
- **Floating WhatsApp:** teal-900 pill bottom-right on every page.

- **Cookie banner:** a dark glass card fixed at the bottom left (full width on phones), with a short note, a Cookie Policy link and two pill buttons, Decline (outline) and Accept (white). It appears once, 0.9s after load. The choice is stored in localStorage as `noeta-cookie-choice` and can be reset from the Cookie Policy page. Any future analytics must check `window.noetaConsent()` before loading.

## 7. Motion

The site should feel as responsive to scroll as the reference: most things move with the scroll position, not just once.

- Easing `cubic-bezier(.2,.7,.1,1)`; reveal durations 0.8 to 1s; word stagger 55ms; block stagger 80ms.
- **Headings** (every `h1`/`h2` in main, CTA and footer card): split into words; each word goes from blur 6px, 18px lower and transparent to sharp, one after another.
- **Blocks** (paragraphs, cards, list items, FAQ rows, footer columns): blur 8px plus a 28px rise, fading up as they enter.
- **Scroll-linked effects** (driven by `requestAnimationFrame` in `site.js`, using `data-sl`):
  - `zoom`: arch artwork starts at scale 1.22 and settles to 1 as you scroll past, drifting -4% to +4%. Insight covers do not zoom (it made cards uneven).
  - `grow`: big panels (services board, deadline sheet, process, CTA card) rise 30px, scale from 0.94 to 1 and fade from 0.6 to 1. Anything near the end of the page is shown fully once you reach the bottom.
  - `lag`: cards in a row rise at different speeds (30px plus 18px per card) so they land in a cascade. Desktop only (over 900px); on phones cards would overlap.
  - `corner`: 2x2 grids slide in from their corners. Desktop only.
  - Parallax in the hero: the text drifts down and fades, while the glass card and deadline card float up at different speeds. Inner page heroes blur and fade as you leave them.
  - Hero rings rotate with scroll, and the free-zone marquee also shifts with scroll.
  - The footer "NOETA" letters rise one by one as you reach the bottom of the page.
- **Navbar (copied from the reference):** full-width fixed bar, 76px, always dark teal glass `rgba(10,42,47,.82)` with an 18px backdrop blur. It never turns white. Links are white at 74% opacity; the current page and hover are 100% white; the "Free consultation" pill is white. On load it fades in from a blur. After 200px it slides up out of view when you scroll down, and slides back (0.45s) as soon as you scroll up. Direction is only read after a move of 6px or more, so small trackpad or wheel steps never make it jump back down by itself.
- **Pen-strike (replaces the old double underline):** the italic last word of every hero heading and of key section headings carries ONE thick, tapered, hand-drawn swash beneath it (thin start, full body, flicked tip, soft fade-in at the left, faint shadow), like a confident marker stroke. It wipes in from left to right over 0.85s once the heading is in view. Mint on dark backgrounds, deep teal #1D5E68 on light. Each SVG gets its own gradient id (penG1, penG2...). Under reduced motion it is simply shown. Built by `pen_strike()` in `build.py`; never use a double line or two strokes.
- **Safety net:** a fast fling, the End key or an anchor jump can skip reveal callbacks, so `site.js` reveals anything already scrolled past. Content must never stay invisible.
- Counters count up once. Cards lift 4px on hover. Chart lines draw themselves.
- All motion switches off under `prefers-reduced-motion`: content shows at once and nothing is scroll-linked.

## 8. Imagery

- No photographs of people anywhere, including the hero. The home hero arch is brand artwork: the teal gradient with fine grid lines, a large italic "16 / service areas, one roof", three glass status rows (VAT return: Filed, Corporate tax: On track, E-invoicing: Ready by Jul 2027, with a pulsing dot on the last) and a growth line that draws itself.
- Insight covers: teal gradient tiles with the category in serif italic.
- Logo on the website: the "Noeta / ADVISORY" wordmark set in Instrument Sans with a small round mark, in white on dark and ink on light. (The original green Caslon logo files stay available for documents until Ronak decides.)

## 9. Accessibility

- Text contrast at least 4.5:1 (body `#37474A` on white passes; mint only on teal-900 or darker).
- Visible focus ring: 2px teal-700 (mint on dark), 3px offset.
- One H1 per page, logical heading order, alt text on images, keyboard-operable menus and tabs.

## 10. Files

- `assets/css/site.css`: all styles, tokens at the top under `:root`.
- `assets/css/fonts.css`: embedded Instrument Sans and Instrument Serif.
- `assets/js/site.js`: menus, reveals, counters, service panel, deadlines, form.
- `assets/js/deadlines.js`: editable deadline list.
