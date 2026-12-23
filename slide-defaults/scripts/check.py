#!/usr/bin/env python3
"""Check the form, the merger and the sealed judges with made-up answers. No real model and no login, about a minute.

Usage: check.py AGENT_SANDBOX_FOLDER SLIDES_FOLDER      the second holds slide-01.png and so on
"""
import copy
import itertools
import json
import pathlib
import subprocess
import sys
import tempfile

import judge
from form import Form, mistakes_in
from merge import merge

HERE = pathlib.Path(__file__).resolve().parent


def example_answers(form, number=2):
    """Fill in the form with the same number everywhere. Used by the check of the whole path too."""
    return dict.fromkeys(form.fields, number)


def check_merger(form):
    def results(numbers):
        found = list(merge(form, [None if number is None else example_answers(form, number) for number in numbers], 9)["answers"].values())
        assert all(value == found[0] | {"judges": list(numbers)} for value in found)
        return found[0]["result"], found[0]["judges_who_agree"]

    for order in itertools.permutations((1, 1, 4)):
        assert results(order) == (1, 2), "two of three must win"
    for order in itertools.permutations((5, 0, 3)):
        assert results(order) == (3, 1), "the middle one must win if all differ"
    assert results((2, 2, 2)) == (2, 3) and results((0, 0, 0)) == (0, 3)
    assert results((2, None, 2)) == (2, 2) and results((0, 0, None)) == (0, 2)
    assert results((None, 2, 5)) == (None, 1), "with two judges who differ, no number may be made up"

    field = form.fields[0]
    for change in (lambda a: a.pop(field), lambda a: a.update({field: -1}), lambda a: a.update({field: 1.5}), lambda a: a.update({field: True}), lambda a: a.update(extra=1), lambda a: a.update({field: 10})):
        filled = example_answers(form)
        change(filled)
        assert form.problems_in(filled, 9), "a wrong form was accepted"
    assert not form.problems_in(example_answers(form) | {"icons": 40}, 9), "there can be more icons than slides"
    assert mistakes_in({}) and mistakes_in({"opening": "x", "questions": [{"ask": "?", "lines": {"a": "x"}}, {"ask": "?", "lines": {"a": "y"}}]})
    print("Merger: two of three, otherwise the middle one, and wrong forms refused, and nothing made up for a missing judge.")


def run_judges(kit, slides, out, answers, prepare="pass", wrong_at_first=None):
    sys.path.insert(0, str(kit / "tests"))
    from stand_in_model import StandIn

    class Judge(StandIn):
        def reply_for(self, body):
            blocks, reason, turn = super().reply_for(body)
            if wrong_at_first and len(self.requests) == 1:
                blocks[-1]["input"] = wrong_at_first
            return blocks, reason, turn

    model = Judge([("", "StructuredOutput", answers)], "Done.")
    code = f"import sys, runpy; sys.argv = ['judge.py', *sys.argv[1:]]; import form; {prepare}; runpy.run_path('judge.py', run_name='__main__')"
    done = subprocess.run([sys.executable, "-c", code, slides, out, "--kit", kit, "--upstream", model.url], capture_output=True, text=True, cwd=HERE)
    return done, model.requests


def main():
    kit, slides = (pathlib.Path(name).resolve() for name in sys.argv[1:3])
    form = Form()
    check_merger(form)
    with tempfile.TemporaryDirectory() as scratch:
        good = pathlib.Path(scratch, "good")
        done, requests = run_judges(kit, slides, good, example_answers(form))
        assert done.returncode == 0, done.stdout + done.stderr
        first = [body for _, _, body in requests if not any(message["role"] == "assistant" for message in body["messages"])]
        assert len(first) == 3, f"{len(first)} first requests"
        content = judge.content_for(form, judge.pictures_in(slides))
        assert not any(judge.differences(body, content) for body in first)
        bare = {json.dumps({name: value for name, value in body.items() if name != "metadata"}, sort_keys=True) for body in first}
        assert len(bare) == 1, "the three judges must be sent the same"
        events = [json.loads(line) for path in good.glob("judge-*/events.jsonl") for line in open(path)]
        boxes = [event for event in events if event["kind"] == "container"]
        assert len(boxes) == 3 and not any(box["shared_folders"] or box["files_added"] for box in boxes)
        print("Judges: same request for all three, in empty containers.")

        # Something slips into what the judge is told. It has to be stopped before it reaches the model.
        for body_change, expected in (
                (lambda b: b["messages"][0]["content"].append({"type": "text", "text": "This is presentation E4."}), "extra text"),
                (lambda b: b["messages"][0]["content"].pop(1), "pictures differ"),
                (lambda b: b["tools"].append({"name": "Read"}), "tool Read")):
            body = copy.deepcopy(first[0])
            body_change(body)
            assert any(expected in line for line in judge.differences(body, content)), expected
        leaky = ("import subprocess; keep = subprocess.run; subprocess.run = lambda c, *a, **k: keep(c, *a, "
                 "**({**k, 'input': k['input'].replace('Slide 1\"', 'Slide 1 of E4\"')} if k.get('input') and 'start' in c else k))")
        done, requests = run_judges(kit, slides, pathlib.Path(scratch, "leaky"), example_answers(form), leaky)
        assert done.returncode != 0 and not requests and "not what the judge should see" in done.stderr, done.stderr[-1500:]
        print("A request with an added word was stopped before it reached the model.")

        once = pathlib.Path(scratch, "once")
        done, _ = run_judges(kit, slides, once, example_answers(form), wrong_at_first=example_answers(form, -1))
        assert done.returncode == 0 and (once / "merged.json").exists(), done.stderr[-1500:]
        kept = list(once.glob("judge-*-incomplete-1"))
        assert len(kept) == 1 and "whole number" in (kept[0] / "problem.txt").read_text() and (kept[0] / "form.json").exists()
        done, _ = run_judges(kit, slides, pathlib.Path(scratch, "wrong"), example_answers(form, -1))
        kept = list(pathlib.Path(scratch, "wrong").glob("judge-*-incomplete-*/form.json"))
        assert done.returncode != 0 and len(kept) == 9 and "at least two of the three" in done.stderr and "is missing after 3 tries" in done.stderr, done.stderr[-1500:]
        print("A judge with a wrong form is asked again in a new container, three times in all, and the wrong form is kept.")
    print("All checks passed.")


if __name__ == "__main__":
    main()
