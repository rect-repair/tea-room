"""Regenerate the static page with Python 3. No build runs on GitHub Pages."""
from html import escape
from pathlib import Path
import re
from datetime import date

programs = {}
source = Path("tea-room-archive.md").read_text(encoding="utf-8")
for section in source.split("## Room ")[1:]:
    heading, *lines = section.splitlines()
    number, day, venue = heading.split(" | ")
    number = int(number)
    if number in programs:
        raise ValueError(f"Duplicate room {number}")
    poster = Path(f"assets/posters/{number}.webp")
    if not poster.is_file():
        raise FileNotFoundError(poster)
    talks = []
    for line in lines:
        if not line.strip() or line.startswith(("| Speaker |", "| ---")):
            continue
        name, zh, en = (cell.strip() for cell in line.strip().strip("|").split("|"))
        talks.append((name, zh, en))
    if not talks:
        raise ValueError(f"No speakers for room {number}")
    programs[number] = date.fromisoformat(day).isoformat(), escape(venue), talks

if not programs:
    raise ValueError("No rooms found")


def inline(value):
    value = escape(value)
    value = re.sub(r"\[([^]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', value)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", value)


def room(number):
    date, venue, talks = programs[number]
    rows = []
    for name, zh, en in talks:
        translation = f'<p lang="en">{inline(en)}</p>' if en else ""
        rows.append(f'<tr><th scope="row">{inline(name)}</th><td><p>{inline(zh)}</p>{translation}</td></tr>')
    return f"""
<article id="room-{number}">
  <h2 id="title-{number}"><span>Room {number:02}</span><time datetime="{date}">{date.replace('-', '.')}</time></h2>
  <img class="poster" src="assets/posters/{number}.webp" alt="茶水间 {number} 活动海报">
  <p class="venue">{venue}</p>
  <table aria-labelledby="title-{number}"><tbody>{''.join(rows)}</tbody></table>
</article>"""


order = sorted(programs, key=lambda n: programs[n][0], reverse=True)
Path("index.html").write_text(f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tea Room 茶水间 — Meetup Archive</title>
<link rel="icon" href="assets/cup.svg">
<link rel="stylesheet" href="assets/archive.css">
</head>
<body>
<header>
  <h1>Tea Room <span>茶水间</span></h1>
  <p>茶水间是<a href="https://rect-repair.github.io/">修四边形</a>举办的创作者聚会。带上做完或没做完的作品，一起分享、试玩，探索好玩的媒介。</p>
  <p lang="en">A meetup by <a href="https://rect-repair.github.io/">[rect*]repair</a> for creators to share and playtest work, finished or in progress, and explore playful media together.</p>
</header>
<main>{''.join(map(room, order))}
</main>
<footer><a href="https://rect.repair/">© [[rect*]]repair 2026</a></footer>
</body>
</html>
""", encoding="utf-8")
