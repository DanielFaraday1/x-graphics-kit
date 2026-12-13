# Content graphics kit (white style)

Make AttentionLabs content graphics for X posts and articles with Claude Code: paste a post, get finished
1600x900 PNGs on your Desktop, built from real YouTube data in the white keynote style.

![example](examples/01-hit-rate-grid/graphic-phone.png)

## Install (once, about 5 minutes)

You need a Mac with [Google Chrome](https://www.google.com/chrome/) and
[Claude Code](https://claude.com/claude-code). If GitHub asks you to sign in, use the account with access to this repository.

1. Open the Terminal app and paste this, then press Enter:

   ```bash
   git clone https://github.com/DanielFaraday1/x-graphics-kit.git ~/x-graphics-kit
   ```

   If your Mac asks to install "command line developer tools", click Install, wait for it, then paste the line again.

2. Open the folder in Claude Code:
   - **Claude desktop app:** go to the Code tab, choose the folder `x-graphics-kit` in your home folder.
   - **Terminal:** `cd ~/x-graphics-kit && claude`

3. Type: `set me up`. Claude runs the setup and tells you when it's ready. Allow it when it asks to run commands.

No API keys or accounts are needed beyond Claude Code itself.

## Make graphics for an article

1. Open Claude Code in the `x-graphics-kit` folder.
2. Type `/graphic` and paste the article with the prompt below.
3. If Claude finds a claim the data doesn't support, choose its suggested rewording or another real example before it builds that graphic.
4. Review the finished PNGs in **Desktop › Content Graphics**. At phone size, each should make one point instantly, without needing a caption.
5. Ask for specific changes in plain English (e.g. "make the key video bigger", "remove the extra labels", "try a simpler comparison"). Claude rebuilds and checks the graphic.
6. Add only the graphics that help the reader understand the article, next to the point they illustrate.

### Copy-and-paste prompt

```text
Make graphics for the article below using the content-graphics skill and
the existing white-style examples.

Go through the article and identify only the points that would become
easier to understand with a visual. Do not force a graphic for every
section. Each graphic should communicate one clear point within two
seconds on a phone.

Use real YouTube examples, thumbnails and verified data where relevant.
If a claim is unsupported, tell me what the evidence actually shows
and suggest a better example or wording. Wait for my choice before
building that graphic. Never invent numbers or examples.

Keep the graphics extremely simple. Remove anything the reader does not
need to understand the point. Use the kit's existing layouts, styling
and required glance test. Save the finished PNGs to Desktop > Content
Graphics and tell me which paragraph each graphic belongs beside.
List the points you skipped and why.

ARTICLE:
[paste the article here]
```

For a single graphic, use the same process with the relevant passage rather than the whole article.
You can also ask in plain English: "Make a graphic for this post: ...".

Your graphics stay on your machine; nothing is uploaded.

## Updates

The kit updates itself each time you open Claude Code in the folder. If Claude ever says the update
failed, ask it to "update the kit".

## What's inside

| Folder | What it is |
|---|---|
| `.claude/skills/content-graphics/` | the process and the house rules Claude follows |
| `kit/` | the code that fetches YouTube data and renders the cards |
| `examples/` | the reference graphics every new one starts from |
| `graphics/` | your graphics, one folder each |
