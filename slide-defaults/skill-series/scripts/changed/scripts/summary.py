#!/usr/bin/env python3
"""Sum up a topic from the result.json of each presentation: README.md to read, data.csv for any later analysis.

It never needs a model or a container, so it can be run again at any time, for example after changing feature_list.json.

Usage: summary.py TOPIC_FOLDER [TOPIC_FOLDER ...]
"""
import csv
import json
import pathlib
import re
import sys

from form import Form

HERE = pathlib.Path(__file__).resolve().parent
PROMPTS, TASKS = ["full", "middle", "basic"], ["list", "plain"]


def spread(value):
    if value["average"] is None:
        return "none"
    return f"{value['average']:g} (middle {value['middle']:g}, {value['lowest']:g} to {value['highest']:g})"


def percent(shares, most=3):
    return ", ".join(f"{name} {share:.0%}" if share >= 0.01 else f"{name} <1%" for name, share in list(shares.items())[:most]) or "none"


def counted(values):
    return ", ".join(f"{name} {number}" for name, number in values.items()) or "none"


# How each feature is shown in one cell. A feature that is not named here is shown by its average.
CELLS = {
    "slides": lambda value: str(value["count"]),
    "title_font": lambda value: f"{value['font']}, {value['points']:g}" if value["points"] else "none",
    "font_count": lambda value: str(value["count"]),
    "alignment": lambda value: f"titles {percent(value['titles'], 1)}; other text {percent(value['other_text'], 2)}",
    "colors_by_area": lambda value: percent(value["share_of_all_slides"], 5),
    "accent_colors": lambda value: f"{value['count']}: " + ", ".join(f"{one['family']} {one['color']} on {one['slides']} slides" for one in value["colors"]) if value["count"] else "0",
    "backgrounds": lambda value: counted(value["slides"]),
    "photos": lambda value: f"{value['total']} on {sum(number > 0 for number in value['each_slide'])} slides",
    "charts": lambda value: f"{value['count']}" + (f": {counted(value['kinds'])}" if value["count"] else ""),
    "chart_colors": lambda value: f"{counted(value['charts_with_color'])}; on {counted(value['behind'])}" if value["charts_with_color"] else "no charts",
    "tables": lambda value: str(value["count"]),
    "table_colors": lambda value: f"first row {percent(value['first_row'])}; other rows {percent(value['other_rows'])}; on {counted(value['behind'])}" if value["behind"] else "no tables",
}
CELLS |= {"body_font": CELLS["title_font"], "size_count": CELLS["font_count"]}


def table(head, rows):
    return ["| " + " | ".join(row) + " |" for row in (head, ["---"] * len(head), *rows)]


def answer_cell(answer):
    """The merged number. The three answers are added where they were not all the same."""
    if answer["judges_who_agree"] == 3:
        return str(answer["result"])
    said = ", ".join("missing" if value is None else str(value) for value in answer["judges"])
    return f"{'no result' if answer['result'] is None else answer['result']} ({said})"


# The one number that stands for a feature when presentations are averaged. Others have no such number.
NUMBERS = {name: (lambda value: value["count"]) for name in ("slides", "font_count", "size_count", "accent_colors", "charts", "tables")}
NUMBERS |= {name: (lambda value: value["points"]) for name in ("title_font", "body_font")}
NUMBERS |= {name: (lambda value: value["average"]) for name in ("words", "title_words", "bullets", "note_words", "contrast", "shapes", "lines")}
NUMBERS |= {"photos": lambda value: value["total"], "backgrounds": lambda value: value["slides"].get("dark", 0)}
NAMES = {"title_font": "Title size", "body_font": "Body size", "backgrounds": "Slides with a dark background"}
GROUPS = [("system_prompt", "full"), ("system_prompt", "middle"), ("system_prompt", "basic"), ("task", "list"), ("task", "plain")]


def judged_lines(form):
    return [(field, f"{question['ask'].split('.')[0]}: {words}") for question in form.questions for field, words in question["lines"].items()]


def averages(form, shown, results):
    """One row per number, one column per system prompt and per task."""
    def row(label, read):
        cells = []
        for kind, name in GROUPS:
            values = [value for one in results if one[kind] == name and (value := read(one)) is not None]
            cells.append(f"{sum(values) / len(values):.3g}" if values else "")
        return [label, *cells]

    rows = [row(label, lambda one, field=field: one["answers"][field]["result"] if one["answers"] else None) for field, label in judged_lines(form)]
    return rows + [row(NAMES.get(name, label), lambda one, name=name: NUMBERS[name](one["features"][name]) if one["features"] else None) for name, label in shown.items() if name in NUMBERS]


def tables(form, shown, results):
    """What the judges and the script found, and how the runs went, with one column per presentation."""
    head = ["", *(f"{one['system_prompt']}, {one['task']}" for one in results)]
    judged = [[label, *(answer_cell(one["answers"][field]) if one["answers"] else "" for one in results)] for field, label in judged_lines(form)]
    found = [[label, *(CELLS.get(name, spread)(one["features"][name]) if one["features"] else "" for one in results)] for name, label in shown.items()]
    builder, judges = ([f"{one['cost'][name]:.2f}" if one["cost"][name] is not None else "" for one in results] for name in ("builder", "judges"))
    running = [["Builder, minutes", *(str(one["minutes"] or "") for one in results)], ["Builder, dollars at API prices", *builder], ["Judges, dollars at API prices", *judges],
               ["Opened the skill", *({True: "yes", False: "no"}.get((one.get("skill") or {}).get("opened"), "") for one in results)],
               ["Opened the photo folder", *({True: "yes", False: "no"}.get(one["opened_the_media_folder"], "") for one in results)]]
    remarks = [f"- **{one['name']}:** {text}" for one in results for text in [*([f"Problem: {one['problem']}"] if one["problem"] else []), *one["notes"]]]
    return [
        "## What the judges counted", "", "The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.", "", *table(head, judged), "",
        "## What the script measured", "", "Per slide: the average, then the middle, lowest and highest value.", "", *table(head, found), "",
        "## How it went", "", *table(head, running), "", *(remarks or ["No problems."]), ""]


def topic_text(topic, results, earlier):
    form, shown = Form(), json.loads((HERE / "feature_list.json").read_text())["show"]
    limit = max((one["usage_limit"] for one in results if one["usage_limit"]), key=lambda point: point["time"], default=None)
    used = ""
    total = sum(value or 0 for one in results for value in one["cost"].values())
    return "\n".join([
        f"# {topic.capitalize()}: {len(results)} of 6 presentations with the PowerPoint skill", "",
        "Each has its own folder here, named TOPIC_PROMPT_TASK_skill, with a README. The same without the skill is in `../../../results/TOPIC/`, and the comparison in `../../README.md`. `list` is the task that names what to include, `plain` the one that doesn't.",
        "`data.csv` holds every number below and more, one per line.", "", f"Cost so far: ${total:.2f} at API prices.{used}",
        *(["", "Earlier builds that don't count here: " + ", ".join(f"`{name}`" for name in earlier)] if earlier else []), "",
        *tables(form, shown, results),
        "## Averages by system prompt and by task", "", "Each system prompt has two presentations here, and each task three. That is too few to call a small difference real.", "",
        *table(["", *(f"{name} ({'prompt' if kind == 'system_prompt' else 'task'})" for kind, name in GROUPS)], averages(form, shown, results)), ""])


FILES = """| File | What |
| --- | --- |
| `presentation.pptx` | The presentation |
| `slides/`, `sheet.png` | A picture of every slide, and all of them on one page |
| `settings.json` | Topic, task, system prompt, model, effort and photos |
| `builder/steps.txt` | Every step of the builder, one per line |
| `builder/events.jsonl.gz` | The same in full |
| `builder/first_request.json` | The first request to the model, with the whole system prompt |
| `builder/model_traffic.tar.xz` | Every request and reply |
| `builder/workspace_before.tar.gz`, `workspace_after.tar.gz` | The builder's folder at the start and at the end |
| `builder.json` | Tokens, cost, total time, time between calls |
| `features.json` | Everything the script measured, slide by slide |
| `facts.json`, `from_pictures.json` | The raw values behind it |
| `judges/judge-1` to `judge-3` | Each judge's answers (`form.json`), full output, requests and log |
| `judges/judge-N-incomplete-1` | An answer in the wrong format, if there was one, with the reason |
| `judges/shown.json` | What all three judges were asked |
| `judges/merged.json` | The merged numbers, all three answers, and how many judges agreed |
| `result.json` | The main results in one file |"""


def write_readme(folder):
    """Describe one presentation's folder and show its results."""
    one, form, shown = json.loads((folder / "result.json").read_text()), Form(), json.loads((HERE / "feature_list.json").read_text())["show"]
    (folder / "README.md").write_text("\n".join([f"# {one['name']}", "", f"Topic {one['topic']}, system prompt `{one['system_prompt']}`, task `{one['task']}`.", "",
                                                 *tables(form, shown, [one]), "## Files", "", FILES, ""]))


def flat(value, name=""):
    """Turn nested results into single named values."""
    if isinstance(value, dict):
        for key, inner in value.items():
            yield from flat(inner, f"{name}.{key}" if name else key)
    elif not isinstance(value, list):
        yield name, value


def order_of(one):
    """Sort by system prompt, then task, then build. "volcanoes_full_list_2" is the second build."""
    found = re.fullmatch(r".*?_(\d+)", one["name"])
    return PROMPTS.index(one["system_prompt"]), TASKS.index(one["task"]), int(found[1]) if found else 1


def write_topic(folder):
    everything = sorted((json.loads(path.read_text()) for path in folder.glob("*/result.json")), key=order_of)
    newest = {(one["system_prompt"], one["task"]): one for one in everything}
    results = list(newest.values())
    (folder / "README.md").write_text(topic_text(folder.name, results, [one["name"] for one in everything if one not in results]))
    with open(folder / "data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["topic", "presentation", "system_prompt", "task", "source", "name", "value"])
        for one in results:
            for source, values in (("judges", {field: answer["result"] for field, answer in (one["answers"] or {}).items()}), ("script", one["features"] or {}), ("run", one["cost"] | {"minutes": one["minutes"]})):
                writer.writerows([one["topic"], one["name"], one["system_prompt"], one["task"], source, name, value] for name, value in flat(values))


if __name__ == "__main__":
    for name in sys.argv[1:]:
        write_topic(pathlib.Path(name))
