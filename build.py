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
  <button class="zoom" aria-haspopup="dialog" aria-label="放大茶水间 {number} 海报 / Enlarge Room {number:02} poster">
    <img class="poster" src="assets/posters/{number}.webp" alt="茶水间 {number} 活动海报">
  </button>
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
  <p>一个长期举办的关于“playful media（好玩的媒介）”的创作者分享和试玩聚会。这里希望成为一个开放、自由、轻松的场域，让大家可以分享、试玩做完或者没做完的项目和创作，一起探索游戏、艺术、技术作为好玩的媒介的无限可能性 <span style="white-space: nowrap">(・_・).｡oO</span></p>
  <p lang="en">A recurring meetup for creators to share and playtest playful media. We hope to create an open, relaxed space where everyone can share and try out each other’s work, finished or in progress, and explore the endless possibilities of games, art, and technology as playful media together <span style="white-space: nowrap">(・_・).｡oO</span></p>
</header>
<main>{''.join(map(room, order))}
</main>
<footer><a href="https://rect.repair/">© [[rect*]]repair 2026</a></footer>
<dialog id="viewer" aria-label="活动海报 / Event poster">
  <button autofocus aria-label="关闭 / Close">×</button>
  <img alt="">
</dialog>
<script src="assets/poster.js"></script>
</body>
</html>
""", encoding="utf-8")
