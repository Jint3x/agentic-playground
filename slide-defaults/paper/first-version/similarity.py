"""Recompute similarity.csv from the PowerPoint files.

Usage: python similarity.py RESULTS_FOLDER        (needs python-pptx; RESULTS_FOLDER is ../../results in this repository)

Compares the 30 presentations with each other, and the three replaced volcano presentations
(names ending in _old_text) with the three that took their place.
"""
import collections
import csv
import itertools
import math
import pathlib
import re
import sys

from pptx import Presentation

HERE = pathlib.Path(__file__).resolve().parent
TEXT = "{http://schemas.openxmlformats.org/drawingml/2006/main}t"
OLD_TEXT = "_old_text"
IGNORED = set("the a an and or of to in is it its for with on that as by from are be at this your you can not how what when "
              "why into than more most one two three four five about slide".split())


def word_counts(path):
    pieces = [piece.text or "" for slide in Presentation(path).slides for piece in slide._element.iter(TEXT)]
    words = re.findall(r"[a-z][a-z'’]+", " ".join(pieces).lower())
    return collections.Counter(word for word in words if len(word) > 2 and word not in IGNORED)


def weigh(counts):
    """TF-IDF: a word weighs more when it is frequent here and appears in few presentations."""
    found_in = collections.Counter(word for words in counts.values() for word in words)
    return {name: {word: (1 + math.log(count)) * math.log(len(counts) / found_in[word]) for word, count in words.items()}
            for name, words in counts.items()}


def cosine(first, second):
    shared = sum(weight * second.get(word, 0) for word, weight in first.items())
    return shared / math.sqrt(sum(w * w for w in first.values()) * sum(w * w for w in second.values()))


def main():
    files = sorted(pathlib.Path(sys.argv[1]).glob("**/presentation.pptx"))
    weights = weigh({path.parent.name: word_counts(path) for path in files})
    new, old = [name for name in weights if not name.endswith(OLD_TEXT)], [name for name in weights if name.endswith(OLD_TEXT)]
    if len(new) != 30 or len(old) != 3:
        sys.exit(f"Expected 30 presentations and 3 replaced ones, found {len(new)} and {len(old)}.")
    pairs = list(itertools.combinations(new, 2))
    pairs += [(name.removesuffix(OLD_TEXT), other) for name in old for other in old]
    with open(HERE / "similarity.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["presentation_a", "presentation_b", "similarity"])
        writer.writerows((first, second, round(cosine(weights[first], weights[second]), 4)) for first, second in pairs)


if __name__ == "__main__":
    main()
