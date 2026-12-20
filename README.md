# Tea Room 茶水间

[Live archive](https://rect.repair/tea-room/) · [Original bookmark](https://rect-repair.github.io/tea-room/tea-room-archive.html)

## Add a room

1. Save the poster as `assets/posters/9.webp` (use the room number without leading zeros).
2. Copy the example below into [tea-room-archive.md](tea-room-archive.md). Replace the example date, venue and talks. Add one row per speaker or group. Use Markdown links for names or projects.
3. Run `python3 build.py` from the project folder. It sorts rooms by date and regenerates `index.html`. Python 3.8+ is sufficient, with no packages to install.
4. Open `index.html` to preview. Commit the Markdown, poster and regenerated HTML together, then push to `main`.

```markdown
## Room 09 | 2027-01-15 | Venue

| Speaker | 中文 | English |
| --- | --- | --- |
| [Name](https://example.org/) | 分享主题 | Talk title |
```

## Site files

Edit the layout in `build.py` and styling in `assets/archive.css`. GitHub Pages serves the root of `main` directly. Keep `.nojekyll` and `tea-room-archive.html` for static publishing and old bookmarks.

Room 08 summaries are based on the [WeChat recap](https://mp.weixin.qq.com/s/4e2w2QLwVbt0tw9CBgsaSw).
