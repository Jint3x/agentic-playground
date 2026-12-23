#!/usr/bin/env python3
"""Run a whole topic with scripted stand-ins for the model: six builders and their judges. No login, a few minutes.

The stand-in builder does not make a presentation. It unpacks a finished one that lies in its folder for this check only.

Usage: check_batch.py PRESENTATION.pptx [FOLDER_TO_KEEP_THE_RESULTS_IN]
"""
import json
import os
import pathlib
import shutil
import sys
import tempfile

import batch
import publish
from check import example_answers
from form import Form

sys.path.insert(0, str(batch.SANDBOX / "tests"))
from stand_in_model import StandIn  # noqa: E402


class OneFails(StandIn):
    """Plays all six builders. The one with the basic prompt and the list makes nothing while `failing` is set."""

    failing = True

    def reply_for(self, body):
        if self.failing and "You are a helpful assistant." in json.dumps(body["system"]) and "Include every item below" in json.dumps(body["messages"]):
            return [{"type": "text", "text": "Done."}], "end_turn", 0
        return super().reply_for(body)


def main():
    os.environ.pop("INNER_CLAUDE_TOKEN", None)  # So that nothing here can reach a real model.
    form = batch.get_ready("volcanoes", batch.MATERIAL)
    with tempfile.TemporaryDirectory() as scratch:
        scratch = pathlib.Path(scratch)
        material, saved = scratch / "material", scratch / "saved"
        for name in (*filter(None, batch.PROMPTS.values()), *batch.TASKS.values()):
            (material / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(batch.MATERIAL / name, material / name)
        shutil.copytree(batch.MATERIAL / "topics/volcanoes", material / "topics/volcanoes", copy_function=shutil.copyfile)
        shutil.copyfile(sys.argv[1], material / "topics/volcanoes/media/finished.pptx")
        builder, judge = OneFails([("Step.", "Bash", {"command": "ls media; cp media/finished.pptx presentation.pptx", "description": "Step"})], "Done.", delay=2), StandIn(
            [("", "StructuredOutput", example_answers(form))], "Done.")
        publish.ROOT = scratch / "dashboard"
        where = {"material": material, "work": scratch / "work", "saved": saved, "upstream": {"builder": builder.url, "judge": judge.url}}
        everyone = [1, 2, 3, 4, 5, 6]

        problems = batch.run_topic("volcanoes", everyone, **where)
        assert len(problems) == 1 and problems[0].startswith("5 volcanoes_basic_list") and "no presentation.pptx" in problems[0], problems
        print("One builder left nothing behind. The other five were finished.")
        try:
            batch.run_topic("volcanoes", everyone, **where)
        except SystemExit as stopped:
            assert "already exist" in str(stopped)
        else:
            raise AssertionError("it started although the folders exist")
        builder.failing = False
        problems = batch.run_topic("volcanoes", everyone, **where, again=[5])
        assert not problems, problems

        first = {}
        for _, _, body in builder.requests:
            if body.get("tools") and not any(message["role"] == "assistant" for message in body["messages"]):
                text = json.dumps(body["messages"])
                kind = "list" if "Include every item below" in text else "plain"
                system = json.dumps([block["text"] for block in body["system"] if not block["text"].startswith("x-anthropic-")])
                first[kind, system] = text
        assert len(first) == 6, f"{len(first)} different pairs of system prompt and task"
        assert all("how volcanoes erupt" in text for text in first.values()) and not any("media" in text for (kind, _), text in first.items() if kind == "plain")

        runs = sorted(path for path in (saved / "volcanoes").iterdir() if path.is_dir() and path.name != "volcanoes_basic_list")
        assert [run.name.removeprefix("volcanoes_") for run in runs] == ["basic_list_2", "basic_plain", "full_list", "full_plain", "middle_list", "middle_plain"]
        assert "Earlier builds that don't count here: `volcanoes_basic_list`" in (saved / "volcanoes/README.md").read_text()
        shown = [json.loads(path.read_text()) for path in sorted(publish.ROOT.glob("slide-defaults/run-*/run.json"))]
        assert [run["status"] for run in shown].count("finished") == 6 and len(shown) == 7, [run["status"] for run in shown]
        assert all(len(run["forms"]) == 4 and run["pictures"] == len(list(runs[0].glob("slides/*.png"))) for run in shown if run["status"] == "finished")
        starts = [json.loads((run / "builder.json").read_text())["meter"]["calls"][0]["start"] for run in runs if run.name != "volcanoes_basic_list_2"]
        containers = {json.loads((run / "started.json").read_text())["container_run"] for run in runs}
        assert len(containers) == 6, "two presentations shared a container"
        assert max(starts) - min(starts) < 30, "the six did not start together"
        for run in runs:
            for name in ("settings.json", "presentation.pptx", "facts.json", "features.json", "sheet.png", "slides/slide-01.png", "judges/merged.json", "judges/shown.json",
                         "judges/judge-3/form.json", "judges/judge-3/output.jsonl", "builder/events.jsonl.gz", "builder/first_request.json", "builder/claude_output.jsonl.gz",
                         "builder/workspace_after.tar.gz", "builder/model_traffic.tar.xz", "builder/steps.txt", "README.md", "result.json"):
                assert (run / name).stat().st_size, f"{run.name}/{name}"
            notes = " ".join(json.loads((run / "result.json").read_text())["notes"])
            assert "Titles don't add up" in notes and "Boxes don't add up" in notes, "the stand-in's totals are wrong, which must be noted"
            assert json.loads((run / "judges/shown.json").read_text())["form"] == Form().fingerprint

        # Once more on a machine that has nothing: everything is brought back and nobody is asked again.
        before = len(builder.requests), len(judge.requests)
        shutil.rmtree(scratch / "work")
        assert not batch.run_topic("volcanoes", everyone, **where, resume=True)
        assert before == (len(builder.requests), len(judge.requests)), "something was done twice"
        if len(sys.argv) > 2:
            shutil.copytree(saved, sys.argv[2], dirs_exist_ok=True)
    print("All checks passed.")


if __name__ == "__main__":
    main()
