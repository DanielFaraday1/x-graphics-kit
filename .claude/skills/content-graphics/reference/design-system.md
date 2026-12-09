> **Read this first (white kit).** This file is the house design system, written when graphics were dark.
> The rules on composition, the video card, pills, glass, copy and what reads as AI all still apply. The parts
> about the graphite background, the YouTube Sans font, `archive/` and the `avoid-ai-writing` skill don't:
> `V.build` applies the white keynote look, and SKILL.md step 9 is the writing check. Where this file and
> SKILL.md disagree, SKILL.md wins.

# Design system

These are locked. Every revision request on this template so far has been one of
these being broken. The template is `template.html`. Older versions live in
`archive/` for reference only and must not be used for new work.

## Background (house style from 12 Oct 2026)

The default theme is keynote (light, see SKILL.md section 4, Daniel 3 Dec 2026). In the dark variant, every card is warm graphite with a faint dot grid, running full bleed to all
four edges. There's no rounded frame, no black vignette and no thumbnail ambient
glow. It's set on `.card` in the template, so don't override it. Daniel picked
it over cobalt, ember, blueprint and photo backgrounds because the graphics
stand out on it. The dots also give the liquid glass something to refract.

## Type

One typeface: YouTube Sans Dark, loaded from the cdnfonts URLs in the template.
No second family, no serif, no mono. Vary size and weight instead.

Sentence case everywhere. No tracked all-caps labels, no letter-spacing on text.

## No header

Cards carry no title, kicker, eyebrow or label of any kind. Daniel removed the
kicker on 2026-09-16 and does not want it back. The content fills the frame and
the surrounding article does the explaining. If a card seems to need a heading,
the graphic is wrong.

## Colour

| Meaning | Value |
|---|---|
| right, kept, the winner | ink `#F2F1EC` at full opacity |
| wrong, dim, the loser | `.dim`, ink at 42% |
| the loss, the thing to look at | `.red`, `#F0463C` |

That is the whole palette, with one exception: the outlier pill below, which
has its own red and blue gradients. No green, no amber, no purple, no gradients on text,
no coloured borders or rings, no glows. Right is bright and wrong is dim; red is
reserved for the one thing the reader should worry about.

## Liquid glass

`.lg` is the only container. It is real lensed glass: the script at the bottom of
the template builds a displacement map per element and applies it through
`backdrop-filter`, so the ambient backdrop bends at the rim. Keep the script.

Rules, taken from Apple's own guidance:

- Glass is the floating layer, never the content. Nothing sits on top of glass
  except text and thumbnails that belong to that card.
- Never glass on glass. No nested `.lg`.
- Corner radii stay concentric: the glass is 22px, the thumbnail inside it 12px.
- One or two glass objects per card, on the things that carry the idea: the key
  video card, or the key number in a glass pill. Never behind plain text, never
  behind a group (Daniel removed it from the banner's text and client roster).
- The lens is the X banner version (Oct 2026): iridescent 1.6px rim, soft
  specular highlight top-left, cool bounce bottom-right, deeper refraction with a
  rainbow fringe at the edge. It is already in `.lg` in the template; do not swap
  back to the older thin-bezel glass. Keep the `.amb` glow behind the glass object
  so it has something real to refract.
- No drop shadow on glass. The material is the inset rim highlight, the inset
  bottom glow and the 1px inset edge, nothing outside the shape. Depth comes
  from the ambient backdrop and layering, not from a black shadow.
- Glass only refracts what is physically behind it. Never place a blurred copy
  of a thumbnail or a coloured glow behind a card to fake colour bleed.

## The video card

Every video on every card is the same component, a YouTube card inside one glass
border. Thumbnail first, then title, then avatar with channel and views:

```html
<div class="lg vcard">
  <div class="thumb" style="aspect-ratio:16/9;"><img src="…maxresdefault.jpg" onerror="…hqdefault.jpg"><div class="dur">12:23</div></div>
  <div class="meta">
    <div class="vt">Video title</div>
    <div class="vm"><img src="AVATAR"><span>Channel &middot; 124K views</span></div>
    <div class="note red">Optional one-line verdict</div>
  </div>
</div>
```

Thumbnails are always the biggest size YouTube has: `maxresdefault.jpg`, else `sddefault.jpg`, else `hqdefault.jpg` (`cardkit.thumb_url`), never `mqdefault` or `default` (1 Nov 2026), even in small grids.

`.vcard.sm` for grids and chains, `.vcard.off` to dim a wrong one. The only thing
ever overlaid on a thumbnail is the multiplier pill at its top left (below). The word **views** is always written out. Every video
gets its avatar and channel. No decorative pills, chips or badges (the exceptions are a glass pill around the key number and the outlier pill): a verdict is a plain
line of text, red if it is the problem.

## On a video card: the multiplier pill, top left of the thumbnail (1 Nov 2026)

When a video card has a multiplier, it sits as a small red pill at the thumbnail's top
left, holding only the number ("6x"). No "outlier", no "his normal views", nothing
beside it (Daniel, 1 Nov 2026, on the Dan Koe graphic). The card's meta line stays
exactly as YouTube shows it ("Dan Koe · 904K views · 1 month ago"); never add lines
YouTube doesn't have. The `.op` pill below is for a multiple shown on its own, away
from a thumbnail.

## Outlier scores: always the gradient pill

Every outlier score or multiple of a channel median uses the `.op` pill from the
template, exactly as built (Daniel's spec, 12 Oct 2026). It's a rounded gradient
pill holding the bold white number ("42.1x"), with "outlier" in ink just after it,
sitting on the baseline.

```html
<span class="op hot" style="font-size:64px;"><b>42.1x</b><span>outlier</span></span>
<span class="op cool" style="font-size:64px;"><b>2.4x</b><span>outlier</span></span>
```

- **`.hot` (red gradient):** 5x and up.
- **`.cool` (blue gradient):** under 5x.
- **Sizing:** set `font-size` on `.op` and everything scales with it.
- **Format:** write "x" in lower case, keep one decimal under 100 ("9.4x", "167x"),
  and never use "×".
- In Python, call `cardkit.outlier(mult, size)`.
- The pill doesn't count as glass and doesn't use up the card's one red thing.
- Plain view counts never go in a pill. This is the only pill allowed, so the
  ban on decorative pills still stands.

## Backgrounds

See "Background" above. It's always the graphite dot grid. `.amb` and `.vig`
are switched off by the template.

## Structure primitives

- `.row` hairline rows for lists and steps. Numbering only where order carries
  meaning (a real sequence). No numbers on a checklist.
- `.h` for a side heading above a column, `.h.red` when that side is the loser.
- `.vrule` for the divider between two columns.
- `.bar` hairline bars, `.bar.red` and `.bar.dim` for verdicts.
- Icons are not used, apart from the verified badge inside the channel-page
  recreation. No icon tiles, no icon rows.

## Copy

- No em dashes anywhere. Use a comma, a colon, a full stop, or split the sentence.
- No sub-captions, taglines or explanatory lines under elements. If a graphic
  needs a sentence to explain it, the graphic is wrong.
- No "It's not X, it's Y" pivots. State the thing.
- Run all visible text through the `avoid-ai-writing` skill before shipping.

## Composition

Centred, simple, one dominant idea per card, readable in 2 seconds. 2 to 6
visible objects. One clear progression, left to right or before to after. At most
one big number per side and one red thing. Small grid thumbnails carry no title,
channel or views. Aggressive hierarchy. Generous negative space. Content sits in the vertical centre of the frame, never in the top
two thirds. Take a screenshot to check, it only shows there.

## What reads as AI, and is therefore banned

Tinted pill badges. Icon tiles above headings. Tracked uppercase eyebrows. Italic
serif accents. Inter, Geist, Instrument Serif. Purple or cyan on dark. Radial
halos and spotlights. Coloured card borders. Cards nested in cards. Identical
icon-heading-text card grids. Numbered markers where nothing is a sequence.
Hero-number-plus-small-label as decoration. If a new component needs any of
these, it is the wrong component.
