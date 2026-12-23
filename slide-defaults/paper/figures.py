"""Draw the figures of this paper.

Usage: python figures.py [path to Chrome or Chromium]        (needs pandas and Pillow; reads numbers.csv, comparisons.csv and the slide pictures)
"""
import pathlib
import subprocess
import sys

import pandas as pd
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
ROOT, OUT = HERE.parent, HERE / "figures"
CHROME = sys.argv[1] if len(sys.argv) > 1 else "google-chrome"
TOPICS, PROMPTS = ["volcanoes", "bread", "jazz", "saving", "sleep"], ["full", "middle", "basic"]
LIST, PLAIN, INK, SOFT, RULE = "#1F3FD0", "#D4145A", "#15153A", "#5A5A70", "#D9D9E3"
COLOR = {"list": LIST, "plain": PLAIN}


def slide(topic, prompt, task, skill, number, size):
    folder = ROOT / ("skill-series/results" if skill else "results") / topic / f"{topic}_{prompt}_{task}{'_skill' if skill else ''}" / "slides"
    return Image.open(folder / f"slide-{number:02d}.png").convert("RGB").resize(size, Image.LANCZOS)


def sheet(rows, name, size, gap=14, head=58):
    """Slides in rows. A row is a heading (text) or a list of slide keys."""
    wide = max(len(row) for row in rows if not isinstance(row, str))
    font = ImageFont.truetype(str(HERE / "fonts" / "Archivo-SemiBold.ttf"), 30)
    height = sum(head if isinstance(row, str) else size[1] + gap for row in rows)
    picture = Image.new("RGB", (wide * (size[0] + gap) + gap, height), "#ECECF1")
    draw, top = ImageDraw.Draw(picture), 0
    for row in rows:
        if isinstance(row, str):
            draw.text((gap, top + 14), row, font=font, fill=INK)
            top += head
            continue
        for place, key in enumerate(row):
            picture.paste(slide(*key, size), (gap + place * (size[0] + gap), top))
        top += size[1] + gap
    picture.save(OUT / name, quality=86)


def shoot(name, body, width, height):
    """Save a drawing as a picture."""
    font = (HERE / "fonts" / "archivo.woff2").as_uri()
    page = OUT / "drawing.html"
    page.write_text(f"<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Archivo;src:url({font});font-weight:100 900}}"
                    f"body{{margin:0;background:#fff}}svg{{display:block;font-family:Archivo}}</style>"
                    f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}">{body}</svg>')
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={width},{height}", f"--screenshot={OUT / name}", page.as_uri()], check=True, capture_output=True, timeout=120)
    page.unlink()


def text(x, y, words, size=15, anchor="start", weight=450, fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}">{words}</text>'


def line(x1, y1, x2, y2, color=RULE, width=1.0, more=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" {more}/>'


PANELS = [("Title size, points", "Title size, points", 26, 38), ("Words per title", "Words per title", 4, 10), ("Icons", "Icons", 0, 18),
          ("Slides with a large figure, such as 670×", "Slides with a large figure", 0, 6), ("Slides with text in boxes", "Slides with text in boxes", 0, 8),
          ("Tables", "Tables", 0, 5), ("Slides with only text", "Slides with only text", 0, 6), ("Body size, points", "Body text size, points", 14, 21)]


def changes(numbers):
    """One small chart per measure: the average without the skill on the left, with it on the right."""
    wide, high, body = 270, 226, []
    for place, (measure, title, low, high_value) in enumerate(PANELS):
        left, top = 20 + place % 4 * wide, 64 + place // 4 * high
        x0, x1 = left + 44, left + 190
        y = lambda value: top + 164 - (value - low) / (high_value - low) * 122
        body += [text(left, top + 14, title, 16, weight=650), line(x0, top + 164, x0, top + 36), line(x1, top + 164, x1, top + 36),
                 text(x0, top + 184, "without", 13, "middle", fill=SOFT), text(x1, top + 184, "with skill", 13, "middle", fill=SOFT)]
        ends = {task: [numbers.xs((task, skill), level=("task", "skill"))[measure].mean() for skill in ("no", "yes")] for task in COLOR}
        for side, (x, shift, anchor) in enumerate(((x0, -11, "end"), (x1, 11, "start"))):
            spots = {task: y(values[side]) for task, values in ends.items()}
            upper, lower = sorted(spots, key=spots.get)
            if spots[lower] - spots[upper] < 17:  # Keep the two labels apart.
                middle = (spots[lower] + spots[upper]) / 2
                spots = {upper: middle - 8.5, lower: middle + 8.5}
            body += [text(x + shift, spots[task] + 5, f"{ends[task][side]:.1f}", 14, anchor, 600) for task in ends]
        for task, (before, after) in ends.items():
            body.append(line(x0, y(before), x1, y(after), COLOR[task], 2.5))
            body += [f'<circle cx="{x}" cy="{y(value):.1f}" r="5" fill="{COLOR[task]}" stroke="#fff" stroke-width="2"/>' for x, value in ((x0, before), (x1, after))]
    key = [line(20, 24, 46, 24, PLAIN, 3), text(54, 29, "Plain task (only the topic)", 15, weight=600), line(270, 24, 296, 24, LIST, 3), text(304, 29, "Task with the list of 18 items", 15, weight=600)]
    shoot("changes.png", "".join(key + body), 4 * wide + 10, 64 + 2 * high)


def causes(result):
    """What the differences between the 60 presentations go together with."""
    share = result.filter(like="share_").mean() * 100
    rows = [("The task: list or plain", share["share_task"]), ("The PowerPoint skill", share["share_skill"]), ("The topic", share["share_topic"]), ("The system prompt", share["share_system_prompt"])]
    body = []
    for place, (name, value) in enumerate(rows):
        top = 14 + place * 44
        body += [text(210, top + 19, name, 16, "end", 600), f'<path d="M222 {top}h{value * 17 - 4:.1f}q4 0 4 4v18q0 4 -4 4h-{value * 17 - 4:.1f}z" fill="{INK}"/>',
                 text(222 + value * 17 + 10, top + 19, f"{value:.0f}%" + ("  (chance alone gives as much)" if "system" in name else ""), 16, weight=600)]
    shoot("causes.png", "".join(body), 800, 190)


def main():
    OUT.mkdir(exist_ok=True)
    numbers = pd.read_csv(HERE / "numbers.csv").set_index(["topic", "task", "system_prompt", "skill"])
    changes(numbers)
    causes(pd.read_csv(HERE / "comparisons.csv"))
    sheet(["Without the skill", *[[(topic, prompt, "plain", False, 2) for topic in TOPICS] for prompt in PROMPTS],
           "With the skill", *[[(topic, prompt, "plain", True, 2) for topic in TOPICS] for prompt in PROMPTS]], "second-slides.jpg", (480, 270))
    sheet(["Plain task: without the skill, then with it", [("bread", "middle", "plain", False, 5), ("bread", "middle", "plain", True, 5)],
           "Task with the list: without the skill, then with it", [("bread", "middle", "list", False, 7), ("bread", "middle", "list", True, 6)]], "four-ingredients.jpg", (960, 540), 18)


if __name__ == "__main__":
    main()
