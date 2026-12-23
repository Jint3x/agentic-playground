"""Collect the numbers and slide pictures the overview uses.

Usage: python3 extract.py RESULTS_FOLDER
RESULTS_FOLDER holds one folder per topic, each with data.csv and one folder
per presentation. Writes data.json and img/.
"""
import csv, json, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
TOPICS = ["volcanoes", "bread", "jazz", "saving", "sleep"]
PROMPTS = ["full", "middle", "basic"]
TASKS = ["list", "plain"]
MEASURES = [
    "slides.count", "titles_statement", "titles_topic", "titles_question", "titles_other",
    "title_words.average", "icons", "new_parts_different", "tables.count", "charts.count",
    "backgrounds.slides.dark", "backgrounds.colors.#FFFFFF", "boxes_with", "note_words.average",
    "note_words.lowest", "note_words.total", "words.average", "bullets.total", "photos.total",
    "title_font.font", "title_font.points", "body_font.font", "body_font.points",
    "alignment.titles.left", "minutes", "builder", "judges",
]
# Slides shown large. Everything else is not copied.
SHOWN = {
    "volcanoes_basic_plain": [1, 5, 7], "volcanoes_middle_list": [5, 15],
    "volcanoes_full_plain": [3], "volcanoes_full_list": [15], "volcanoes_basic_list": [15],
    "saving_full_list": [13], "saving_middle_list": [9, 10], "saving_basic_list": [9],
    "sleep_full_list": [4], "sleep_middle_list": [10], "sleep_basic_list": [11],
    "bread_basic_list": [1, 6], "bread_full_list": [1], "bread_middle_plain": [14],
    "bread_basic_plain": [3, 9], "jazz_full_list": [1, 5], "jazz_middle_plain": [14],
    "sleep_full_plain": [2, 12], "saving_middle_plain": [2, 6], "saving_full_plain": [1], "sleep_basic_plain": [1],
    "jazz_full_plain": [1],
}


def neutral(color):
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return max(r, g, b) - min(r, g, b) < 34


def main(results):
    numbers = {}
    for topic in TOPICS:
        with open(results / topic / "data.csv", newline="") as f:
            for row in csv.DictReader(f):
                numbers.setdefault(row["presentation"], {})[row["name"]] = row["value"]
    out = {}
    (HERE / "img").mkdir(exist_ok=True)
    for topic in TOPICS:
        for prompt in PROMPTS:
            for task in TASKS:
                name = f"{topic}_{prompt}_{task}"
                have = numbers[name]
                row = {}
                for m in MEASURES:
                    value = have.get(m, "0") or "0"
                    try:
                        row[m] = float(value)
                    except ValueError:
                        row[m] = value
                start = "colors_by_area.share_of_all_slides."
                colors = sorted(((float(v), k[len(start):]) for k, v in have.items() if k.startswith(start)), reverse=True)
                row["colors"] = [c for _, c in colors if not neutral(c)][:4]
                report = json.loads((results / topic / name / "result.json").read_text())
                row["split_counts"] = sum(a["judges_who_agree"] != 3 for a in report["answers"].values())
                row["counts"] = len(report["answers"])
                out[name] = row
                for n in {1, *SHOWN.get(name, [])}:
                    picture = Image.open(results / topic / name / "slides" / f"slide-{n:02d}.png").convert("RGB")
                    if n not in SHOWN.get(name, []):
                        picture = picture.resize((640, 360), Image.LANCZOS)
                    picture.save(HERE / "img" / f"{name}-{n:02d}.jpg", quality=88)
    (HERE / "data.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
