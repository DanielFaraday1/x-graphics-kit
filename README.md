# Content graphics kit (white style)

Make AttentionLabs content graphics for X posts and articles with Claude Code: paste a post, get finished
1600x900 PNGs on your Desktop, built from real YouTube data in the white keynote style.

![example](examples/01-hit-rate-grid/graphic-phone.png)

## Install (once, about 5 minutes)

You need a Mac with [Google Chrome](https://www.google.com/chrome/) and
[Claude Code](https://claude.com/claude-code), and access to this GitHub repo (ask Daniel to add you).

1. Open the Terminal app and paste this, then press Enter:

   ```bash
   git clone https://github.com/DanielFaraday1/x-graphics-kit.git ~/x-graphics-kit
   ```

   If it asks you to sign in to GitHub, sign in with the account Daniel added. If your Mac asks to install
   "command line developer tools", click Install, wait for it, then paste the line again.

2. Open the folder in Claude Code:
   - **Claude desktop app:** go to the Code tab, choose the folder `x-graphics-kit` in your home folder.
   - **Terminal:** `cd ~/x-graphics-kit && claude`

3. Type: `set me up`. Claude runs the setup and tells you when it's ready. Allow it when it asks to run commands.

No API keys or accounts are needed beyond Claude Code itself.

## Use

Always open Claude Code in the `x-graphics-kit` folder. Then either:

- type `/graphic` and paste your post or article, or
- just ask: "Make a graphic for this post: ..." or "Make graphics for this article: ..."

Claude decides which points have a clear picture (and tells you which don't), finds the real YouTube
data, builds each graphic, checks it reads at a glance on a phone, and puts the finished PNG in
**Desktop › Content Graphics**.

Want a change? Just say it: "make the Hormozi card bigger", "use Ali Abdaal instead", "try it as a
scatter". Your graphics stay on your machine; nothing is uploaded.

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
