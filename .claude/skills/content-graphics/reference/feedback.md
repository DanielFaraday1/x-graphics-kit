> **Read this first (white kit).** Daniel's feedback in his own words, kept so you know *why* the rules exist.
> It mentions paths, posts, carousels (`K.match_photos`, igkit) and files from his main workspace that aren't in
> this kit: ignore those. Where this file and SKILL.md disagree, SKILL.md wins.

# Daniel's feedback on graphics

## 2026-12-03: Obsidian knowledge graph
- 2026-12-03 (CBum banner): "use a graphic creation feature to add a flow of images... behind the mountain and the main subject... just on that left side" / "try a few different ways of displaying these, like one kind of in the neat order... one maybe where they're in concentric bands... one where they take up the full sky and where they're all dark mode" / Picked full sky, dark: "you can't really see some of these videos because they're all pretty small... make them a lot more dense and a lot bigger? Especially some of the metrics and graphics, they should be super big, and the video cards should kind of fill in the space around them, but with even spacing between, kind of like a cobbled pavement" / "Some of those big metric ones have a lot of empty space around them, so feel free to trim them". -> posts/2026-12-03-cbum-banner/variants.py: bento wall (one cell, one gap), metrics screenshots span several cells, trimmed of empty space, never cut by the frame or the subject; cards fill the rest, strongest scores in the most visible cells, no repeat next to itself; layer keyed behind the photo's subject (fg_mask2.png). Outlier pills only where the real score is 5x+.
- 2026-12-03: if a graphic needs reading to get, cut it or turn it into one shape (a score, a bar, a chapter strip); don't restate text the article already quotes. Example videos should be big, flashy, recognisable (CBum 7.1M, Hormozi, Jeremy Haynes), not niche ones. Prompts always shown as a ChatGPT message (logo + name, grey bubble in a white window) so they read as prompts at a glance. A script shown as one doc, not separate pages.
- 2026-12-03: for an article, place each graphic where it adds something and caption it; leave out any graphic with no obvious place. Examples in graphics should be the article's own (its script, its intro draft, its questions).
- > "make a graphic, sort of like an obsidian knowledge graph, really complicated-looking, full of atomic notes ... It should look like an Obsidian UI in a little Mac window"
-> x-playbook/posts/2026-12-03-wiki-knowledge-graph: real notes/framework links from the wiki, spring layout scaled to the linked web (orphans in a ring), one framework lit in Obsidian purple, labels placed without overlap. Lint now also skips SVG <text data-q> labels that are the subject.

## 2026-12-03 (script reveal): show the post's own structure, no empty headings
- > "the script reveal one doesn't really look like how our scripts look, and it's also unclear because you left some of the titles untouched, so it looks like they're just empty. The main thing is that it's hard to visualise the information from my article in here. Can you maybe highlight the different beats or put the headers to be the four different beats I have in each section?"
-> A document graphic uses the post's own example and its terms as the headers (here Context / Evidence / Logic / Action, same colours as the beat graphic), never headings left empty as filler. Busy prompt outputs get short names, not full text.

## 2026-12-03 (latest): "That initial viewer question prompt is super tricky." / "It's super overwhelming."
-> Prompt cut to 40 plain words; the output shows three questions (one per viewer type), not ten. On a prompt card, show a few of the best outputs, not all of them.

## 2026-12-03 (later): every graphic 16:9; prompts shortened, not walls of text
- > "Wait, for all of the graphics, I want to keep them the same dimensions as this one here. I'm not sure how you're going to manage to fit in the prompts, but try to do so without it just looking like an ultra-long, huge wall of text. You might be able to just actually shorten the prompts, to be honest, while still making them achieve the same thing. I still want the graphics to look visually interesting. Not just a shit tonne of text."
- > "Now, for the bit where we need to show an actual script, use one from here [Google Doc: Example script outputs]. Make sure the formatting looks similar to the Google Doc - but try to fit in all parts of the script that I reference in the article."
-> Every graphic stays 1600x900, prompt graphics included (this replaces "show the full prompt" and "keep full prompts").
A prompt goes on the card as a short version that does the same job (about 50-60 words), and its output is shown as a
picture, not pasted text: lanes, lit tiles, colour-coded reorders, highlighted parts, tick/partly grids. A real document
(a script) is shown as zoomed-out pages in its own formatting, with glass labels on the parts the post talks about.

## 2026-12-03: keynote (white) is the look; show the full prompt
- > "I thought the new content graphics framework was like white. We had a very different style. What happened? Was that version not pushed to github?"
- > "Also, for the prompts, we should show the full prompt."
-> The keynote theme was pushed on 22 Nov but only switched on with theme="keynote"; the docs still described graphite, so the
scripting-article set came out dark. vizkit.build now defaults to keynote (theme="dark" for older posts; examples/ and the
22 Nov article pinned to dark). SKILL.md section 4, design-system.md and graphics.md say so. build(height=) allows a taller
card for a full prompt.

## 2026-11-22: no big view numbers; formats as pills; no dead space
- > "why is there so much negative space on the bottom?"
- > "I also don't like the way we're visualising views with just this number. I don't think that's a standardised or universal element we should use in our branding because that's not how people know views to be visualised."
- > "On this final Dan Martel card, I'd like to replace the ingredient with a pill there, as a template. Just make that far cleaner."
-> SKILL.md section 2: views only in card meta, results as outlier pills, formats as glass pills, stages sized to content. Rebuilt 17 (two median-era video cards) and 18 (format pill, six thumbnails with outlier pills, dots under a matching pill).

## 2026-11-22: never change the video card; pills, not "typical"
- > "I think you can more evenly balance some of these elements out because some of them have really awkward white spaces or gaps. Some of them do just look really neutral, plain, and boring as well."
- > "I think we should use video cards more often, a liquid glass video card element. Also, don't change the video card. Don't pack anything in... You say, \"Typical video: 18k views.\" Remove that."
- > "Always, when we're trying to show the results, we just have the outlier score pill on top of it... Then we don't ever need to say the typical video views. That's just not what people really say."
-> vizkit.vcard(pill=) puts the outlier pill on the thumbnail; lint now rejects a note inside a card and the word "typical". SKILL.md section 2 updated. Keynote examples reworked (01, 03, 04, 10, 11, 16, 19).

## 2026-11-22: no headers, clean facepiles (keynote yearly bars)
- > "I dont want the black border around the profile pics. We also don't need to say \"16 business channels\" - so let's not say it. Just centre the profile pics. The header is also very unclear. It doesnt add anything or say anything... We don't really have headers for any of the other ones... extrapolate this feedback onwards for future graphics as well."
-> SKILL.md section 2: no header or explainer lines; facepiles with no dark rings and no count caption, centred. Applied to 02 and to the new 12 and 14 (their top captions removed).

## 2026-11-22: keynote theme (light, Apple style)
- > "Could you take what we currently have in our graphic template on x content github, but try a version where it's far more Apple style. Like, apple keynote, 2027, light and breezy, smooth and liquid glass, etc?"
- > "This is FAR better, but I dont like this blue hue thing." and on the Dan Martell beeswarm: > "the dotted lines suck, it's not clean and centred, feels weirdly weighted. Looks very unclean and unprofessional/amateur."
-> template.html `.card.keynote` (CG_THEME=keynote): neutral silver-white page (#F5F5F7 to #EDEDF0, no lavender), SF type, the original lensing .lg glass re-dressed for light, neutral greys and shadows, red pills unchanged. Examples in examples-keynote/ (before/after in _compare/). Martell rebuilt: no dotted connectors, the 12M video's glass thumbnail sits at its own place on the line, centred composition.

## 2026-11-22: fewest marks (on the breeze-themed originals)
- > "This new blue look is better, but there's still far too much text and convolution in these. There are so many different elements in here. It's absolutely not the most efficient way of visualising this. It looks not at all aesthetic." (on the Dan Martell beeswarm)
-> SKILL.md section 2 "Fewest marks": no axes, legends, captions or channel names; one shape plus the two or three numbers compared; the key video as a real thumbnail at its true place; two to six words. Rebuilt 01, 02, 03, 04 and the Codie pair in examples-breeze/.

## 2026-11-22: a new look, "Breeze" (clean, minimal, restrained, breezy)
- > "I don't like the recent graphics that have been generated. The point of the graphics isn't to discover some brand-new information, but it's to visualise using some cool information and data (just to make a certain point that we're already trying to make feel really real)."
- > "I want them to feel super clean, minimal, restrained. Also quite breezy, if that makes sense, less sweaty. Also, far more show, not tell... instantly get the feel of the point being made, with very few words. I love this colour scheme."
- His five references: a dot cloud rising into a luminous sheet, the £21,420 portfolio card, a glowing grainy book, colour-gamut glass fins, dark UI cards with a gauge and textured bars.
- On the first attempt (graphics/breeze/templates): > "I hate all of these. They're chunky and not clean and smooth... Make sure they're super smooth, static, and clean."
- On the seven direct remakes (graphics/breeze/v2): > "I really didn't want you to just one-for-one recreate them. I wanted you to take what is kind of cool about them and apply them to our existing X content graphic template... far more breezy, far more aesthetic and clean, with far less text, more showing, not telling: more like video cards, channel logos, and things like that, and more interesting creative visualisations rather than more telling."
- On v3: > "I want it to be far more like my original... see what we can take from this, though, to apply to my original. I love my old video cards with the pillows and all of that, but I do want it to be far more light and breezy."
-> Now: a "breeze" theme on the original template (template.html `.card.breeze`, `V.build(..., theme="breeze")` or CG_THEME=breeze). Same layouts, cards, glass and pills; cool near-black with one soft pool of violet light, fainter finer dot grid, finer grain, lighter type, softer coral/periwinkle accents, glassy dim bars, more air. Examples rebuilt in content-graphics-skill/examples-breeze/ with before/after in _compare/.
-> Earlier: graphics/breeze/v3 keeps the real imagery (cards, thumbnails, avatars, data shapes) in the new look; kit.py has the card pieces.
-> Work in progress: graphics/breeze/ (light.py renders soft light in numpy with fine grain, page.py puts crisp hairlines and type on top). Seven finished directions in graphics/breeze/v2/, waiting for his pick before the rules in SKILL.md / design-system.md change.

## 2026-10-31: Instagram carousels (3:4, photo background)
- The ask: a 3:4 carousel template with one photo as the background, "cool text, and any data/visualisations over the
  image in a way that is composed nicely", in the house style, with photos pulled from his Google Drive.
- > "Why didn't you pull data? Like in the brand new content graphics/x content skill"
  The first version drew diagrams of the post's claims (bars, steps, dots) instead of finding real YouTube data.
- > "Every time we do a carousel, suggest the photos you plan to use that you think are cohesive, both in terms of colour
  theory and vibe (location, whatever). Suggest more than we need, and let me select the ones I want to use before you continue."
- > "try to do some very minor adjustments to the image (the exposure, white balance, hue, saturation, and vibrancy), just to
  make them in line while still obviously keeping them as good photos."
- > "Put a carousels folder on desktop" and "For each carousel do in a new folder"
- > "Pull my top performing x articles and posts ... turn them into carousels. Do 15. I wont be here, so choose the images yourself."
  (The one exception to the shortlist rule: when he's away, choose from the shortlist and say what was picked.)
- > "Why would you push the outputed carousels? Are these process changes instead?" (1 Nov 2026)
  Only process changes go to GitHub; finished carousels stay on the Desktop.
→ SKILL.md "Instagram carousels": the same data process as the cards, a photo shortlist he picks from, `K.match_photos`
for small matching edits, and every carousel exported to `~/Desktop/Carousels/<date-topic>/`.

## 2026-10-30: ultra readable at a glance, no "most replayed" data
- > "Update the github graphics tool to make sure they're all readable. The old proof, result, how point isnt readable. It's very unclear what that graph is trying to say."
- > "Even now for these graphics you just did, it's very unclear that these are the most replayed moments and what that even means. Can we use different data/not use that data?"
- > "We want ALL graphics to be ULTRA readable/interpretable from a glance"
→ SKILL.md "Ultra readable at a glance": only measures everyone understands (the most-replayed heatmap is banned from cards), labels on the data, the key fact biggest, text 24px or more (lint), `V.timeline` for when things happen in a video, `story=` required by `V.build`, and the phone-size glance test with a fresh reviewer in step 7.

## 2026-10-30: the six reference graphics (show, don't tell)
- > "The problem was that it wasnt using youtube video cards, finding data, etc. THIS is what I want the graphics to look like/be like... we're constantly getting outputs that SHOW NOT TELL like this: The story should be instantly clear. We have that red gradiented styling for accents, etc."
- > "Make it foolproof as a process, like it is in the content-graphics skill"
- His six references, each rebuilt on the shared kit:
  - `examples/01-hit-rate-grid`: Matt Gray, "15 of 87"
  - `examples/02-yearly-glass-range`: 16x then 9x
  - `examples/03-beeswarm-outliers`: Dan Martell
  - `examples/04-before-after-histograms`: Ali Abdaal
  - `examples/05-hook-transcript`: Hormozi hook tags
  - `examples/06-open-loops`: Hormozi open loops
→ SKILL.md section 0 (the process), `graphics/vizkit.py` (one shared kit with an automatic lint) and `examples/`. In the transcript layouts, his green and purple tags became the house glass colours: red is the pain, ink is the proof, blue is the promise.

## 2026-10-16: whiteboard boards must be drawable, not written
- > "Far fewer words (throughout ALL graphics in here). Use icons/depictions where possible. Not words. Don't have sub-words either. We cant write things small with a thick whiteboard marker. Simplify each one. They should be drawable within 3 mins by an amateur, and SHOW the point, not tell it."
→ Supersedes the "state the lesson in words" approach for whiteboard boards: show the lesson with stick figures, icons, bars, arrows, ticks and crosses; at most ~6 big words (marker-sized), no small text or sub-captions; six or fewer elements; drawable by an amateur in 3 minutes.

## 2026-10-16: whiteboard diagrams must state the lesson (Ali Mirza set)
- > "The actual lesson/full point from many of these isnt clear. I want you to look into how Hormozi does graphics/drawings, and create 50 more."
→ For teaching diagrams (whiteboard style), follow Hormozi: the lesson is written on the board as a headline rule; the body is one structure (equation with × ÷ =, labelled 2x2, numbered process, translation table, before → after); every element is a labelled term with a tiny doodle; the answer is written out ("= VALUE", "SO: ..."). Minimal words is for data graphics, not teaching boards.

## 2026-10-15: make it FELT (retirement graphics for Alpesh Patel)
- > "Reduce the wordiness and labels on these. They should VISUALISE the data, not tell the data. I want very few words on these."
- > "Use icons, and far more clever visualisations. These arent felt... the lessons in them and the contrasts, points, etc, arent emotional because they take concious thought to interpret. We dont want that. Include more icons, logos, etc. Also, make it FELT... use any additional research, make them specific."
→ Translate abstract numbers into life moments people picture instantly (the age the money runs out, a 100th-birthday cake, holidays, grandchildren, a padlock on a pension, real crashes like 2008). Use icons and physical metaphors (jars, taps, trees, cakes, coins). Charts of lines and bars with labels are the fallback, not the default. Very few words.
- Client work can carry the client's brand (e.g. BRAND-ALPESH.md): only for that set.

## 2026-10-13: 100 business posts review (more imagery, glass highlights, pill tiers)
- > "The graphics need to sometimes include a bit more context, and for all of them, I want to include a bit more imagery. Next to channel names, let's have profile pictures, and let's show video thumbnails and cards to visualise things."
- > "It's very grey and has no visuals... you can't really tell what the graphics are representing without reading the text. This doesn't need to be a strict rule, but you should at least be able to tell most of the story without reading the text."
- > "We show, not tell. Use profile pictures and similar visual elements instead of writing the names out. Whenever we can, use the thumbnails instead of the titles."
- > "Whenever we do a video card, we're currently making the profile picture, channel name, and view count too small."
- > "I also don't really like how these blocky red highlights are used... I want to extend the liquid glass feeling to, of course, any highlighted sections, including the red highlights... use that same red, gradient, and effect for any highlights, just as we do for the light blue outlier scores."
- > "we have the same exact outlier score colour around that pill when one is a 9x and one is a 90x... We want them to look clearly different if we're comparing such a big difference."
- > "The host-size scatter graph looks like there's too much going on: too much text and too much being shown at the same time."
- > "I don't know why it's displaying at such low quality" (render sharp).
- Liked: c-agency-sales 19 Iman teenagers (thumbnail wall, lit vs dim), d-founders 03 Hormozi guest multiplier, d-founders 07 Cardone subs vs views, d-founders 09 hit dependence (small multiples with avatars), e-macro 08 biggest video ever.
→ SKILL.md section 4: imagery rule, glass highlights (.gl-red/.gl-blue/.gl-ink), pill tiers (.cool/.warm/.hot, cardkit.outlier(scale=True)), bigger card meta, 2x renders.

## 2026-10-12: vary the graphics
> "vary the graphics more. These all kind of use the same graphic template. I'd love to use more
> data visualisations to tell more subtle or interesting macro stories whenever we have the
> opportunity to do that."
→ SKILL.md section 1: a chart type that fits the data's shape, not the video-card layout by default.

## 2026-10-12: house background
He reviewed backgrounds over several rounds: ember, cobalt, red and blue lights, graphite
dots, ambient, blueprint and others, then 12 cobalt textures, then lighter blues and his
banner photo. His verdict: "these all suck. Let's go back to this design concept." He
picked the graphite dot grid and asked for "the grey [to] extend out to the edge", with
no rounded frame.
→ `.card` background in the template and the Background section of design-system.md.
This replaces "pure black at every edge".

## 2026-10-12: outlier pill
He sent two reference images: "42.1x" in a red gradient pill and "2.4x" in a blue
gradient pill, each with "outlier" after it. He asked: "when we show outlier scores, we
do so with these gradiented pills exactly like the images below. Make this a part of
the actual template."
→ `.op` in template.html (sample card 18), the design-system section "Outlier scores",
and `cardkit.outlier`. The red/blue split at 5x is my choice, since his images didn't say.

## 2026-10-12: bet and anchor card, round 2
> "This 3-video bet and anchor comparison is hard to understand because the info from each
> one is formatted differently... Show the titles for each of them in the same position and
> at the same size... do a red highlight on that Clay logo over the thumbnail, or a red box
> around it. Then do a white box around all of the whiteboardy squiggles... delete a lot of
> this unnecessary information... the goal for these graphics [is] to interpret the story
> instantly just with a quick glance."
→ Parallel items get identical formatting in the same position. Labels and keys go when
colour already carries the meaning. A box drawn on a thumbnail is fine when Daniel asks
for it, to point at something inside the thumbnail.

## 2026-10-12: make the simplification rules permanent
He asked for all of the feedback below to become the skill on every device. He confirmed the
fallback: when there's no strong data-shape graphic, do the simple visualisation or a
single video card, and otherwise no graphic.
→ SKILL.md section 1, the decision list.

## 2026-10-07: strategy-theory graphics, round 2
> "Keep the stories and everything the graphics tell the same, but:
> 1) Use the NEW liquid glass effect that we used for my banner across all of these
> 2) Massively reduce the elements and noise. Make them simpler and easy. Some are perfect
> for this. There's a clear, singular progression. But this third graphic has too much going
> on and the story isnt immediately obviously clear, so we can visualise it better."

The third graphic was "test vs predict". It showed a new video with titles, channels and a
subscriber line on all 20 of its suggestions. The fix made it two steps: the new video in one
glass card, an arrow, then 6 suggestion thumbnails and one line, "20 of 20 suggestions: running".
→ SKILL.md sections 2 and 3.

## 2026-10-07: X banner (this is where the glass came from)
- > "I don't like the liquid glass behind the text tho. Maybe just behind 'thought-leaders'"
  (later renamed "Personal Brands")
- > "update the liquid-glass algorithm so it has that REALLY cool rainbow-esque edge
  colouring and light refraction"
- > "Maybe remove the liquid glass effect from behind the client roster"
- > "Can you re-pull the images used as the channel profile pics because these are SUPER low
  quality." Also: "Can we zoom out all those images as much as we can to fit it in the circle"
- Layout notes: rows of text closer together, a much smaller client roster, a smaller gap, and
  "4.5B+ views" with the number big and "views" bigger and close beneath it.

→ The glass goes on the one key object only. The template uses the banner glass. Images are
sharp and zoomed out to fit.

## 2026-10-06: examples
> "for examples 2 and 3, dont use my own videos. Find great small channels, etc"
→ SKILL.md section 5.

## 2026-10-04: don't force a graphic
> "As for the image and data graphics, let's not always force a graphic. For many posts, maybe
> there just isn't a good, intuitive graphic. If there's not a really easy story or great
> graphic we can create, there's no point trying to force one"
→ SKILL.md section 1.

## September 2026: house style (carried over from the earlier design system)
- He removed the kicker or header on 2026-09-16 and doesn't want it back.
- He rejected the earlier template as AI-looking: pills, tracked-caps kickers, icon tiles,
  purple or green accents, serif italics, glass on everything and fake colour glow.
- His reference graphics, where the shape of real data is the lesson:
  - 17 beginner thumbnails, then an empty "for experts" column
  - a full grid of 1M+ "lose belly fat" thumbnails beside an empty "truck driver" grid
  - budgeting's steady row of bars beside the 2017 fidget-spinner tower

## 2026-10-12: recognisable examples
> "I think we could tell far more interesting stories. I don't really know what Patrick is. Also, corporations are good. Maybe also mention athletes like Ronaldo's channels and politicians, celebrity politicians. I want them to all be recognisable, and I want the stories to be super clear at a quick glance"
→ Use household names the reader knows instantly, never niche creators. A strong pattern is the same famous subject on its own channel vs on a big creator's channel.

## 2026-11-23: same-size video cards
> "I want all of the video cards to be the same kind of size or height, regardless of whether a title is two lines versus one line (just how YouTube displays it on the recommended page)."
→ template.html: `.vcard .vt` is clamped to two lines with a two-line minimum height, and `.vcard .vm span` stays on one line. Widen a card if its views get cut off. Example 19 is rebuilt to wider side cards.

## 2026-11-23: meta line straight under the title
> "YouTube sticks the channel name, views, and things immediately under the title. It doesn't stick it to the bottom, so if the title is one line, technically the channel name, profile picture, and view count are slightly higher."
→ template.html: no min-height on the title; a small script at the top of the template's script adds a one-line title's missing line as padding below the meta, before the glass lensing measures the card.

## 2026-11-23: accent colour, pills, lines behind cards
> "Can you colour pick this and use it as the accent colour to bring some life in?" ... "I also don't like this colour as a drop shadow or glow. We should always have it solid when we have it." ... "I'm actually leaning towards the solid-coloured backgrounds ... maybe if there's some texturing" ... "that final one, the grid plus grain, is my favourite." "Apply that to all of the cards."
-> PARKED, not live: Daniel liked a solid #514FE7 page with grid + grain, but text straight on it looked terrible, so he said to go back to the light keynote page for now and sort the styling later (options: split page, framed white sheet, white box hugging the content). Work saved outside the repo.
> "We should keep the same colour outline pills as we originally had ... We shouldn't change that element at all."
-> every multiple on a card is the original tiered .op pill (V.pill_html), never recoloured.
> "It's unclear that the wonky height is due to the different outlier scores ... run a line through them ... include more data ... cut off to the sides"
> "never overlap anything onto a video card other than what we currently have ... Put the lines connecting the middle of the video cards, but they're on the layer behind"
-> example 10 is now the line of cards; connectors go card centre to card centre, behind the cards. Lint no longer counts video titles as words.
