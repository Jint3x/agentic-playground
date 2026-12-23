#!/usr/bin/env python3
"""Merge three judges' numbers without any model, so the same forms always give the same result.

Each number is merged on its own: the value that at least two judges gave, or the middle one if all three differ.
Sorted by size, that is always the middle of the three. What each judge said is kept.
If one judge is missing, a number stands only if the other two gave the same one. Otherwise it stays empty.

Usage: merge.py SLIDE_COUNT JUDGE1.json JUDGE2.json JUDGE3.json > merged.json      ("missing" in place of a missing judge)
"""
import json
import pathlib
import statistics
import sys

from form import Form


def decide(given):
    there = [value for value in given if value is not None]
    agree = max(map(there.count, there))
    return {"result": statistics.median(there) if len(there) == 3 or agree == 2 else None, "judges_who_agree": agree, "judges": given}


def merge(form, forms, slides):
    """Merge three forms. None stands for a judge who gave no usable form."""
    if len(forms) != 3 or sum(filled is not None for filled in forms) < 2:
        raise ValueError("at least two of the three judges are needed")
    for number, filled in enumerate(forms, 1):
        if filled is not None and (found := form.problems_in(filled, slides)):
            raise ValueError(f"judge {number}: " + "; ".join(found))
    return {"form": form.fingerprint, "missing_judges": [number for number, filled in enumerate(forms, 1) if filled is None],
            "answers": {field: decide([filled and filled[field] for filled in forms]) for field in form.fields}}


if __name__ == "__main__":
    try:
        print(json.dumps(merge(Form(), [None if name == "missing" else json.loads(pathlib.Path(name).read_text()) for name in sys.argv[2:]], int(sys.argv[1])), indent=1, ensure_ascii=False))
    except ValueError as error:
        sys.exit(f"Not merged: {error}")
