---
name: content-graphics
description: Make AttentionLabs content graphics for X posts and articles, in the white (keynote) style: 1600x900 cards with real YouTube video cards, thumbnails, avatars, outlier pills and liquid glass on a light page with the AttentionLabs mark. Use whenever the writer asks for a graphic, visual, chart, image or video card for a post, article or point, or says "make a graphic", "graphic for this post" or "visualise this". Covers deciding whether a graphic is worth making at all, finding real YouTube data, building with the kit in kit/, the automatic checks, the glance test and delivering the PNG.
---

# Content graphics (white style)

The writer drops these cards into X posts and articles. Each card makes one point from a post, and a reader
should get it in about 2 seconds without reading a caption.

The person you're working with is a writer, not a developer. Do all the technical work yourself. Never ask
them to run a command, edit a file or debug anything. Talk to them in plain words about the post and the
graphic, not about code.

Before building anything, read `reference/design-system.md` (the locked look) and `reference/feedback.md`
(Daniel's feedback in his own words; every rule below comes from it). Where they mention the dark graphite
theme or YouTube Sans, that's the old look: this kit only makes the white one, and `V.build` applies it for you.

## 0. The process: every graphic, every time, in this order

The standard is the graphics in `examples/` (folders 01 to 07 have their own `build.py`; 10 to 19 are built by
sections of `examples/more.py`): real YouTube data, real thumbnails, avatars and video cards,
glass accents, and a story that's clear at a glance. Graphics made without this process came out as text
and grey bars. **Don't skip a step.**

1. **Set up (first time only).** If `.setup-ok` doesn't exist in the repo root, run `bash setup.sh` and fix
   anything it reports before going on. It checks Python and Chrome and installs Pillow and yt-dlp.
2. **Get the post.** If the writer hasn't pasted the post or article, ask for it. Ask nothing else up front.
3. **Decide** whether there's a graphic at all (section 1). Write the story: one plain sentence a stranger
   should get in 2 seconds, with no jargon ("Same title, but Hormozi's got five times the views"). If you
   can't, there's no graphic. It goes into `V.build(story=…)`, which refuses to run without it.
4. **Find the real data** (the list below), then **check the post's claim against it.** If the data says
   something different from the post (for example "a few videos bring almost all the views" when they bring
   27%), stop and tell the writer in two lines: what the data actually shows, and either a rewording of the
   post or a different example that does show the claim. Build only once they've picked.
5. **Pick the layout** from `examples/README.md`, now that you know the data's shape. Make a folder `graphics/<YYYY-MM-DD>-<short-name>/`, copy the
   closest example's `build.py` into it and adapt it. Don't start from a blank file. (`graphics/_kit.py` lets
   a `build.py` there find the kit, exactly as in `examples/`. For examples 10 to 19, copy the matching
   section of `examples/more.py`.)
   **Finding the data.** No number, title, quote or thumbnail comes from memory:
   - `V.channel("name" | "@handle" | "UC…")` gives the id, subscribers and a sharp avatar. Check the name,
     subscriber count and video count it returns look right for that creator before using it.
   - `V.uploads(id)` lists the long-form Videos tab with durations. It stops at 300 uploads and its views are
     rounded ("11M"): pass `maxn=` higher for a claim about a whole channel, and use `V.video(id)` for exact
     views before working out any share or total.
   - `V.video(id)` gives exact views and the publish date.
   - `V.add_outliers(rows)` scores each video against its 30 neighbours (views over their median). Leave out
     uploads less than a month old: they haven't had time to get their views.
   - `V.transcript(id, folder)` gives the captions. If YouTube blocks them, ask the writer: "Open the video
     on YouTube, click '...more' under it, then 'Show transcript', select all the transcript text, copy it and
     paste it here." Save what they paste as `transcript.txt` in the graphic's folder, one "m:ss text" line per caption.

   No API key is needed: the kit reads YouTube's public pages and caches every answer in `kit/cache/`.
   Save the data to `data.json` and the facts with sources to `notes.md`.
6. **Build with the kit only.** Use these pieces:
   - `V.vcard`: the key video (with `pill="25x"` for its result)
   - `V.tile` and `V.grid`: thumbnails
   - `V.chan` and `V.facepile`: avatars
   - `V.gpill`: the glass count pill
   - `V.hpill`: a red, ink or blue glass chip
   - `V.outlier` / `V.pill_html`: outlier pills
   - `V.gdot` and `V.grect`: glass markers and bars in SVG
   - `V.beeswarm`, `V.log_hist`, `V.logs`: charts
   - `V.transcript_rows`, `V.loop_marker`, `V.check_quotes`: hooks
   - `V.timeline`: when things happen in a video, as a labelled progress bar

   Then call `V.build(folder, body, data=…, shows=…, story=…)` and run the file with `python3`.
7. **Lint (automatic).** `V.build` refuses to render a card that breaks the hard rules:
   - no real imagery (thumbnails, a video card or avatars)
   - a flat red fill instead of glass
   - an em dash or a "×"
   - more than 60 words of text outside quotes
   - a header or title
   - text smaller than 24px, which is unreadable once X shrinks the card on a phone
   - jargon (outlier, loop, median, percentile, typical...)
   - a note inside a video card

   Fix the card. Pass `allow=` only when the writer explicitly asked for that exception, and say so.
8. **Glance test (required).** `V.build` also writes `graphic-phone.png`: the card at 600px wide, as X shows it
   on a phone. Start a fresh subagent that hasn't seen the story, give it only that file's path, and ask "what
   does this tell you, in one sentence, after 2 seconds? What confused you?" If its sentence isn't the story,
   or it misread the main point, redesign and test again (with a new subagent each time). It passes when its
   sentence matches the story; small notes about secondary details don't need another round. Then open the
   full-size `graphic.png` yourself next to the closest example's `graphic.png`:
   - Is the one red thing the thing to worry about?
   - Is nothing grey, missing, overlapping or clipped, and nothing inside the outer 80px or touching the
     AttentionLabs mark? `V.stage` doesn't centre or shrink content for you: keep its width under about 1440px.

   Iterate until it passes both.
9. **Check the words.** Read every word on the card once more: plain, specific, no AI phrasing ("unlock",
   "game-changer", "the secret", "here's the thing"), no em dashes, sentence case.
10. **Deliver.** Call `V.deliver(folder)`. It copies the PNG to `~/Desktop/Content Graphics/` and shows it in
    Finder. Tell the writer the file name and, in one line, what the graphic shows. List any points you
    skipped because there was no clear picture.

When the writer asks for changes, edit that graphic's `build.py`, rebuild, glance test again and deliver again.

## Ultra readable at a glance

"We want ALL graphics to be ULTRA readable/interpretable from a glance." Every card passes the glance test.
The rules that make that happen:

- **Only measures everyone already understands:** views, subscribers, counts ("15 of 87"), time in a video
  ("0:57"), and the outlier pill. Never a measure the reader has to learn. YouTube's "most replayed" heatmap is
  banned from cards (`V.watch_markers` is for research only). No percentiles, indexes or made-up scores.
- **Label the data where it sits, in plain words.** Write "How", "Proof" and "0:57" on the thing itself, not in
  a legend or key.
- **The story's key fact is the biggest thing on the card,** a red glass chip, an outlier pill or the hero
  video card, so it's what the eye lands on first.
- **Text is 24px or bigger** (lint-checked). Anything you can't make that big, cut.
- **When something happens in a video, show a progress bar** (`V.timeline`), with the moment that matters in red.
- **If a stranger needs a sentence of explanation, it isn't a graphic yet.** Simplify, or don't make one.
- **No colour needs a key.** In transcript cards, every tagged row says its role in the left column, in the
  tag's colour ("Proof", "Result", "How"). An open question is written as the question ("Which 4 paths?").
- **No jargon:** say "6.5x his normal views", never "outlier", "median" or "typical views".

## 1. Decide first: is there a graphic at all?

Daniel's rule: "let's not always force a graphic. For many posts, maybe there just isn't a good, intuitive
graphic. If there's not a really easy story or great graphic we can create, there's no point trying to force one."

Work down this list for each point and stop at the first one that fits:

1. **A data-shape graphic.** The shape of real YouTube data tells the lesson before anyone reads a number: a
   wall of thumbnails with a few lit, a flat line of cards and then one tower, a scatter of avatars. Only when
   the story is obvious.
2. **The simple version: one video card, or a very simple visual.** If the point is about one video, show it
   as a single glass video card with its outlier pill. A simple two-card before and after also counts.
3. **No graphic.** Say so in one line and move on. Don't build a weak one to fill space.

**Vary the form.** Across a batch, don't default to video cards. Where the data allows, use a chart that fits
its shape: a line over time for trends, a slope chart for before and after, small multiples to compare
creators, a scatter for two variables, a beeswarm for spread, cumulative steps for "a few videos make the year".

When asked for many graphics, use the same filter for each one, drop any point with no clear picture and
tell the writer which ones you dropped.

## 2. Simple beats complete

**Fewest marks.** Daniel: "far too much text and convolution... so many different elements... not the most
efficient way of visualising this." Before rendering, list every mark on the card and delete each one the
story survives without.

- No axes, tick labels, legends, captions, column headings or channel names unless the story needs them. An avatar says whose it is.
- One shape (the dots, the bars, the grid) plus the two or three numbers the story compares.
- One highlight colour. The thing that matters is a real thumbnail or card at its true place in the shape.
- Two to six words is the target, a short phrase only when the shape needs it.
- **No headers or explainer lines.** None of the graphics has one; the post says the point.
- **Video cards never change.** Thumbnail, title, avatar, channel and views, nothing else. The result goes on
  the thumbnail as the outlier pill, top left: `V.vcard(v, width, pill="25x")`.
- **No big standalone view numbers.** Views appear the YouTube way, in a card's meta line ("Ali Abdaal · 27K
  views"); results appear as outlier pills; a format ("Give me N seconds") is a glass pill over its videos.
- **Outlier pills never change:** blue under 5x, coral 5x to 20x, red 20x and up, number only. They stay full
  strength on dimmed cards. The post explains what the multiple means; don't add a second labelled pill
  ("6.4x his normal views") next to a card that already shows its pill.
- **Nothing on a video card but its pill.** Lines and connectors join card centres on the layer behind the cards.
- **Every video card is the same height,** like YouTube's feed (the template does this). If the meta line
  truncates ("260K vie..."), widen the card.
- **Use video cards often, and balance the frame.** Contrast a hero card with smaller, dimmed ordinary ones
  instead of leaving one card alone. Size the layout to its content so there's no dead space.
- **One idea per card, 2 to 6 visible objects, one clear progression,** left to right or before to after.
  Only one thing is red, and it's the thing to worry about.
- **Grid thumbnails are thumbnails only.** Lit vs dim carries the count.
- **Format parallel items identically,** and give graphics in the same series the same layout.
- **Keep the story when you simplify.** Only the noise goes.

## 3. Glass, used sparingly

- **Glass goes on the one or two objects that carry the idea:** the key video card, or the key number in a
  glass pill (`V.gpill`).
- **Plain text and groups stay out of glass.** Glass on everything looks AI-made. Never glass on glass.

## 4. Look (locked)

`V.build` applies the white look for you: the silver-white page with a faint dot grid, Apple system type, light
glass and the AttentionLabs mark at the bottom centre. Write colours the way the examples do (`V.INK` / `#F2F1EC`, `V.DIM`,
`rgba(242,241,236,...)` greys, `V.RED`): the white theme maps them to dark ink in text colours, SVG text, lines,
paths, dots and bars. Solid backgrounds and borders you write by hand aren't mapped: give those light-page
values (as the backing behind the cards in `examples/more.py` section 10 does).

- Every graphic is 1600x900. Nothing goes in the outer 80px.
- Sentence case. Ink, dim grey and one red.
- Every video is the same YouTube video card. Nothing is ever drawn on a thumbnail except the outlier pill.
  The word "views" is always written out.
- **Show, don't tell.** Every card carries imagery: avatars next to (or instead of) channel names, thumbnails
  or video cards instead of titles. A reader should get most of the story from the pictures alone.
- **Highlights are glass, never flat blocks** (`.gl-red`, `.gl-blue`, `.gl-ink`, `V.grect`, `V.gdot`, `V.hpill`).
- No header, kicker or title. No decorative pills or badges, icon tiles, tracked caps, purple, green or cyan,
  serif italics or em dashes.
- Images must be sharp: the kit picks the biggest thumbnail and a large avatar. If an image is low quality or
  the wrong person, find a better one.

## 5. Truth

- Real thumbnails and real counts only. Nothing invented.
- For every graphic, `notes.md` has the story, "What it shows", and each fact with its source and date.
- If the data contradicts the post, tell the writer and suggest a fix to the post or a different example.
  Never fake the graphic.
- Pick examples readers recognise instantly (well-known creators, brands, athletes). Use other people's
  channels, not Daniel's own, unless the writer asks.
- Layouts must be real data. Don't place real thumbnails in made-up positions (concept Venns, "crowds",
  hypothetical chains).

## 6. Don't change the kit

Only ever edit files inside `graphics/`. Don't change `kit/`, `examples/` or this skill. If a rule here seems
wrong for what the writer wants, do what they ask for that graphic, say which rule you bent, and suggest they
tell Daniel so the kit can be updated for everyone.
