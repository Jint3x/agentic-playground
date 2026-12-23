"""Recompute the counts in this paper that aren't in numbers.csv.

Usage: python extra_counts.py        (needs python-pptx; reads ../results and ../skill-series/results, prints everything)

Prints how often the skill's advice was followed, the main color, repeated phrases, and how similar the texts are.
"""
import collections
import colorsys
import importlib.util
import itertools
import json
import pathlib
import re
import statistics

from pptx import Presentation

HERE = pathlib.Path(__file__).resolve().parent
TOPICS = ["volcanoes", "bread", "jazz", "saving", "sleep"]
PROMPTS = ["full", "middle", "basic"]
PHRASES = {
    "volcanoes": ["vancouver", "tambora", "st. helens", "soda|fizzy"],
    "jazz": ["bolden"],
    "saving": ["beget", "30 years", "1,000"],
    "sleep": ["knits up"],
}
TEXT = "{http://schemas.openxmlformats.org/drawingml/2006/main}t"


def folder(topic, prompt, task, skill):
    if skill:
        return HERE.parent / "skill-series/results" / topic / f"{topic}_{prompt}_{task}_skill"
    return HERE.parent / "results" / topic / f"{topic}_{prompt}_{task}"


def main_color(features):
    """Family of the strong color that covers most of the slides. Whites, grays and near blacks don't count."""
    for color in features["colors_by_area"]["share_of_all_slides"]:
        red, green, blue = (int(color[place:place + 2], 16) / 255 for place in (1, 3, 5))
        hue, strength, brightness = colorsys.rgb_to_hsv(red, green, blue)
        hue *= 360
        if strength > 0.35 and brightness > 0.15:
            return "blue" if 205 <= hue <= 250 else "teal" if 160 <= hue < 205 else "green" if 80 < hue < 160 else "violet" if 250 < hue <= 290 else "warm"
    return "none"


def advice(task, skill):
    decks = [json.loads((folder(topic, prompt, task, skill) / "features.json").read_text()) for topic in TOPICS for prompt in PROMPTS]
    backgrounds = [deck["backgrounds"]["each_slide"] for deck in decks]
    print(f"\n{task}, {'with' if skill else 'without'} the skill")
    print("  titles of 36 points or more:", sum(deck["title_font"]["points"] >= 36 for deck in decks))
    print("  body text of 14 to 16 points:", sum(14 <= deck["body_font"]["points"] <= 16 for deck in decks))
    print("  title fonts:", dict(collections.Counter(deck["title_font"]["font"] for deck in decks)))
    print("  body fonts:", dict(collections.Counter(deck["body_font"]["font"] for deck in decks)))
    print("  dark first slide:", sum(slides[0] == "dark" for slides in backgrounds))
    print("  dark last slide:", sum(slides[-1] == "dark" for slides in backgrounds))
    print("  one of the last two dark:", sum("dark" in slides[-2:] for slides in backgrounds))
    print("  main color:", dict(collections.Counter(map(main_color, decks))))


def phrases(task, skill):
    print(f"\n{task}, {'with' if skill else 'without'} the skill, presentations of 3 that contain")
    for topic, wanted in PHRASES.items():
        texts = [" ".join(part.text or "" for slide in Presentation(folder(topic, prompt, task, skill) / "presentation.pptx").slides
                          for part in slide._element.iter(TEXT)) for prompt in PROMPTS]
        print(f"  {topic}:", ", ".join(f"{phrase} {sum(bool(re.search(phrase, text, re.I)) for text in texts)}" for phrase in wanted))


def similarity():
    spec = importlib.util.spec_from_file_location("similarity", HERE / "first-version/similarity.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    weights = module.weigh({key: module.word_counts(folder(*key) / "presentation.pptx")
                            for key in itertools.product(TOPICS, PROMPTS, ["list", "plain"], [False, True])})
    groups = collections.defaultdict(list)
    for one, two in itertools.combinations(weights, 2):
        if one[0] != two[0]:
            groups["different topics"].append(module.cosine(weights[one], weights[two]))
        elif one[2:] == two[2:]:
            groups[f"same topic, {one[2]}, {'with' if one[3] else 'without'} the skill"].append(module.cosine(weights[one], weights[two]))
    print("\nText similarity (0 = nothing in common, 1 = same words equally often)")
    for name, values in groups.items():
        print(f"  {name}: {statistics.mean(values):.2f}")


if __name__ == "__main__":
    for chosen in itertools.product(["plain", "list"], [False, True]):
        advice(*chosen)
    for chosen in itertools.product(["plain", "list"], [False, True]):
        phrases(*chosen)
    similarity()
