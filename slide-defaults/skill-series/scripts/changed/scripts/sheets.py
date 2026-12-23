#!/usr/bin/env python3
"""Put slides 1, 2, 5 and the last of every presentation next to those of its twin without the skill. One picture per task and system prompt."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
S = pathlib.Path("/path/to/project/slide-defaults")
W, H, GAP, TOP, SIDE = 480, 270, 10, 70, 150
font = lambda size: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size) if pathlib.Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf").exists() else ImageFont.load_default(size)
topics = ["volcanoes", "bread", "jazz", "saving", "sleep"]
for task, prompt in ((task, prompt) for task in ("list", "plain") for prompt in ("full", "middle", "basic")):
    half = 4 * (W + GAP)
    page = Image.new("RGB", (SIDE + 2 * half + 40, TOP + len(topics) * (H + 24)), "white")
    pen = ImageDraw.Draw(page)
    pen.text((SIDE, 18), "Without the skill", "black", font(30))
    pen.text((SIDE + half + 40, 18), "With the PowerPoint skill", "black", font(30))
    for row, topic in enumerate(topics):
        y = TOP + row * (H + 24)
        pen.text((8, y + H // 2 - 12), topic.capitalize(), "black", font(22))
        for side, folder in enumerate((S / f"results/{topic}/{topic}_{prompt}_{task}", S / f"skill-series/results/{topic}/{topic}_{prompt}_{task}_skill")):
            files = sorted((folder / "slides").glob("slide-*.png"))
            for column, file in enumerate((files[0], files[1], files[4], files[-1])):
                x = SIDE + side * (half + 40) + column * (W + GAP)
                page.paste(Image.open(file).convert("RGB").resize((W, H), Image.LANCZOS), (x, y))
                pen.rectangle((x, y, x + W, y + H), outline="#999999")
    page.save(S / f"skill-series/before-after-{task}{'' if prompt == 'full' else '-' + prompt}.png")  # The first two were made before the other prompts, so their names lack "full".
