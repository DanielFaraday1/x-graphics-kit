# Content graphics kit (white style)

This folder makes AttentionLabs content graphics for X posts and articles. The person using it is a writer,
not a developer: do every technical step yourself and talk to them in plain words.

- Any request for a graphic, visual, chart or image uses the `content-graphics` skill in
  `.claude/skills/content-graphics/`. Follow its process in order, every time.
- First time here (no `.setup-ok` file in this folder): run `bash setup.sh` before anything else and fix
  whatever it reports. If Python or Chrome is missing, tell the writer exactly what to install, in one line.
- New graphics go in `graphics/<YYYY-MM-DD>-<short-name>/`. Don't change `kit/`, `examples/` or the skill.
- No API keys are needed. YouTube data comes from its public pages and is cached in `kit/cache/`.
- Finished graphics are delivered with `V.deliver(folder)` to `~/Desktop/Content Graphics/`.
- Never commit or push from this folder. Updates arrive automatically: each session starts by matching GitHub (`git fetch` then `git reset --hard origin/main`; the writer's `graphics/` folders are git-ignored, so they are never touched). If the writer asks to "update the kit", run those two commands.
