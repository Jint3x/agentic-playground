#!/usr/bin/env python3
"""Compare the presentations made with the PowerPoint skill with those of the first series, and write TABLES.md and comparison.csv.

Each one made with the skill has a twin without it: same topic, task and system prompt. Presentations that are not judged yet are left out.

Usage: compare.py KIT_FOLDER            needs no model. Can be run again at any time.
"""
import concurrent.futures
import csv
import gzip
import json
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile

HERE, KIT = pathlib.Path(__file__).resolve().parent, sys.argv[1]
SERIES = pathlib.Path("/path/to/project/slide-defaults")
WITH, WITHOUT = SERIES / "skill-series/results", SERIES / "results"
TOPICS, TASKS, PROMPTS = ["volcanoes", "bread", "jazz", "saving", "sleep"], ["list", "plain"], ["full", "middle", "basic"]


def newest(folder, name):
    found = [path for path in folder.glob(f"{name}*") if re.fullmatch(re.escape(name) + r"(_\d+)?", path.name) and (path / "result.json").exists() and json.loads((path / "result.json").read_text())["answers"]]
    return max(found, key=lambda path: int((re.search(r"_(\d+)$", path.name) or [0, 1])[1]), default=None)


def values_of(folder):
    """All numbers of one presentation."""
    with tempfile.TemporaryDirectory() as scratch:
        target = pathlib.Path(scratch, "rules.json")
        subprocess.run([sys.executable, "-I", HERE / "rules.py", KIT, folder / "presentation.pptx", folder / "features.json", target], check=True, cwd="/", timeout=300)
        rules = json.loads(target.read_text())
    result, builder = (json.loads((folder / name).read_text()) for name in ("result.json", "builder.json"))
    features, answers = result["features"], {name: answer["result"] for name, answer in result["answers"].items()}
    code = json.dumps([event["args"] for event in map(json.loads, gzip.open(folder / "builder/events.jsonl.gz", "rt")) if event["kind"] == "tool_call"])
    titles = sum(answers[name] for name in answers if name.startswith("titles_"))
    grounds = features["backgrounds"]["slides"]
    where = {name: len(slides) for name, slides in rules["slides_where"].items()}
    return {
        "Slides": features["slides"]["count"], "Words per slide": features["words"]["average"], "Words per title": features["title_words"]["average"],
        "Words of speaker notes per slide": features["note_words"]["average"], "Bullet points per slide": features["bullets"]["average"],
        "Title size, points": features["title_font"]["points"], "Body size, points": features["body_font"]["points"],
        "Share of text below 14 points, %": round(100 * rules["share_of_body_text_below_14"], 1), "Different text sizes": features["size_count"]["count"],
        "Titles that make a statement, %": round(100 * answers["titles_statement"] / titles) if titles else None,
        "Icons": answers["icons"], "Diagrams": answers["diagrams"], "Slides that start a new part": answers["new_parts_different"] + answers["new_parts_same"],
        "Slides with text in boxes": answers["boxes_with"], "Photos": rules["photos"], "Charts": features["charts"]["count"], "Tables": features["tables"]["count"],
        "Slides with a dark background": grounds.get("dark", 0), "Slides with only text": where["only_text"],
        "Slides with a line under the title": where["line_under_title"], "Slides with a color stripe": len(set(rules["slides_where"]["stripe_at_slide_edge"]) | set(rules["slides_where"]["stripe_on_box"])),
        "Slides with a beige background": where["beige_background"],
        "Slides with a large figure, such as 670×": where["large_figure"],
        "PowerPoint sections": rules["sections"], "Times the builder looked at its slides": builder["times_it_looked_at_its_slides"],
        "Building time, minutes": builder["minutes"], "Building cost, dollars": round(builder["meter"]["cost"], 2),
    }, {
        "title_font": features["title_font"]["font"], "body_font": features["body_font"]["font"], "title_points": features["title_font"]["points"], "theme": rules["theme"]["name"],
        "colors": [accent["family"] for accent in features["accent_colors"]["colors"]], "main": list(features["colors_by_area"]["share_of_all_slides"].items())[:4],
        "tool": "PptxGenJS" if re.search(r"new (pptxgen|PptxGenJS|P)\w*\(", code, re.I) else "python-pptx" if "Presentation(" in code else "other",
        "apply_theme": bool(re.search(r"applyTheme\(|node [^\"]*apply_theme", code)), "skill": builder.get("skill"), "rules": rules, "notes": result["notes"], "problem": result["problem"],
        "judge_cost": result["cost"]["judges"], "agreed": [answer["judges_who_agree"] for answer in result["answers"].values()]}


def average(values):
    return round(statistics.mean(values), 1) if values and None not in values else None


def table(head, rows):
    return ["| " + " | ".join(map(str, row)) + " |" for row in (head, ["---"] * len(head), *rows)]


def main():
    jobs = {(topic, task, prompt, skill): newest(folder / topic, f"{topic}_{prompt}_{task}{'_skill' if skill else ''}")
            for topic in TOPICS for task in TASKS for prompt in PROMPTS for skill, folder in ((False, WITHOUT), (True, WITH))}
    jobs = {key: folder for key, folder in jobs.items() if folder}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        found = dict(zip(jobs, pool.map(values_of, jobs.values())))
    pairs = [key[:3] for key in found if key[3]]
    names = list(next(iter(found.values()))[0])

    def numbers(name, skill, task=None, prompt=None):
        return [found[*pair, skill][0][name] for pair in pairs if task in (None, pair[1]) and prompt in (None, pair[2])]

    main_rows, prompt_rows = [], []
    for name in names:
        changes = [new - old for new, old in zip(numbers(name, True), numbers(name, False))]
        apart = groups = 0
        for topic in TOPICS:
            for task in TASKS:
                sides = [[found[topic, task, prompt, skill][0][name] for prompt in PROMPTS if (topic, task, prompt, skill) in found] for skill in (False, True)]
                if len(sides[1]) == len(PROMPTS):
                    groups += 1
                    apart += max(sides[0]) < min(sides[1]) or max(sides[1]) < min(sides[0])
        main_rows.append([name, *(average(numbers(name, skill, task)) for task in TASKS for skill in (False, True)),
                          f"{sum(change > 0 for change in changes)} / {sum(change < 0 for change in changes)} / {changes.count(0)}", f"{apart} of {groups}"])
        prompt_rows.append([name, *(average(numbers(name, skill, prompt=prompt)) for prompt in PROMPTS for skill in (False, True))])

    target = SERIES / "skill-series"
    with open(target / "comparison.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["topic", "task", "system_prompt", "skill", "name", "value"])
        for (topic, task, prompt, skill), (values, _) in found.items():
            writer.writerows([topic, task, prompt, "yes" if skill else "no", name, value] for name, value in values.items())
    looks = [[f"{topic}, {task}, {prompt}", *(f"{found[topic, task, prompt, skill][1]['title_font']} {found[topic, task, prompt, skill][1]['title_points']:g}" for skill in (False, True)),
              found[topic, task, prompt, True][1]["tool"] + (" and the theme script" if found[topic, task, prompt, True][1]["apply_theme"] else ""),
              "yes" if (found[topic, task, prompt, True][1]["skill"] or {}).get("opened") else "no"] for topic, task, prompt in pairs]
    text = "\n".join(["## All numbers", "", *table(["Average per presentation", "List, without", "List, with skill", "Plain, without", "Plain, with skill", "Pairs: more / fewer / same", "Clearly apart"], main_rows), "",
                      "## By system prompt", "", *table(["Average per presentation", *(f"{prompt}, {word}" for prompt in PROMPTS for word in ("without", "with"))], prompt_rows), "",
                      "## Title font and tool", "", *table(["Presentation", "Title without", "Title with", "Built with the skill, using", "Opened the skill"], looks), ""])
    (target / "TABLES.md").write_text(text)
    print(text)
    for skill in (False, True):
        chosen = [found[*pair, skill][1] for pair in pairs]
        for task in TASKS:
            some = [found[*pair, skill][1] for pair in pairs if pair[1] == task]
            print("with" if skill else "without", task, "title fonts", {font: sum(one["title_font"] == font for one in some) for font in {one["title_font"] for one in some}}, "titles of 36 or more", sum(one["title_points"] >= 36 for one in some),
                  "tools", {tool: sum(one["tool"] == tool for one in some) for tool in {one["tool"] for one in some}}, "body", {font: sum(one["body_font"] == font for one in some) for font in {one["body_font"] for one in some}})
        print("judges agreed on", sum(one["agreed"].count(3) for one in chosen), "of", sum(len(one["agreed"]) for one in chosen))
    for pair in pairs:
        one = found[*pair, True][1]
        if one["notes"] or one["problem"]:
            print(*pair, one["notes"], one["problem"])


if __name__ == "__main__":
    main()
