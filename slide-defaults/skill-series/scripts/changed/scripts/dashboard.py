"""Show a presentation on the project's dashboard while it is made, and its results afterwards.

The dashboard reads experiments/slide-defaults/run-NN/ in the project's files. This is only a view: if it fails, the work goes on.
"""
import json
import pathlib
import threading
import time

import publish
import review

STUDY = "slide-skill"
PLANNED = 30
SECONDS_BETWEEN_LOOKS = 5
NOT_SHOWN = {"builder", "dashboard.json"}  # The builder's files are added in a readable form instead.


class Feed:
    def __init__(self, folder, container_run, title, settings):
        self.folder, self.note = folder, folder / "dashboard.json"
        self.agent = publish.Agent("builder", container_run, None, review)
        self.steps, self.judges = [], []
        self.run = self.take_number()
        self.run.save_state(title=title, status="running", started=publish.now(), blind=False, series="with the PowerPoint skill", planned=PLANNED, settings=settings)
        self.stopped = threading.Event()
        self.thread = threading.Thread(target=self.follow, daemon=True)
        self.thread.start()

    def take_number(self):
        """Take the next free number, or go on with the one this presentation had before a restart."""
        if self.note.exists():
            return publish.RunFolder(STUDY, json.loads(self.note.read_text())["run"])
        for number in range(1, 1000):
            run = publish.RunFolder(STUDY, number)
            try:
                run.create()
            except FileExistsError:
                continue
            self.note.write_text(json.dumps({"study": STUDY, "run": number}))
            return run
        raise RuntimeError("no free number")

    def look(self):
        fresh = self.agent.news()
        self.steps += fresh
        self.run.add_live(fresh)
        latest = next((step for step in reversed(self.steps) if step["kind"] in {"says", "does", "thinks"}), None)
        agents = [self.agent.summary(latest and {key: latest[key] for key in ("time", "kind", "summary")}), *(judge.summary(None) for judge in self.judges)]
        self.run.save_state(agents=agents, flags=self.agent.flags(), steps=len(self.steps), limit=publish.meter.limit_summary(publish.meter.limit_points(self.agent.raw())))

    def follow(self):
        while not self.stopped.is_set():
            try:
                self.look()
            except Exception as error:  # Only a view. It tries again at the next look.
                print(f"dashboard: {error!r}", flush=True)
            self.stopped.wait(SECONDS_BETWEEN_LOOKS)

    def finish(self, result, form):
        """Add the judges and everything that was saved, once all of it is there."""
        self.stopped.set()
        self.thread.join()
        for folder in sorted(self.folder.glob("judges/judge-*")):
            judge = publish.Agent(folder.name.replace("-", " "), str(folder), None, review)
            self.steps += judge.news()
            self.judges.append(judge)
        self.look()
        files = {f"result/{path.relative_to(self.folder)}": path.read_bytes() for path in sorted(self.folder.rglob("*"))
                 if path.is_file() and path.relative_to(self.folder).parts[0] not in NOT_SHOWN and "model_traffic" not in path.parts}
        for name, target in (("workspace_before", "given"), ("workspace_after", "left-behind")):
            files |= publish.files_in_tar(self.agent.folder / f"{name}.tar", f"builder/{target}")
        files["builder/full-log.jsonl"] = (self.agent.folder / "events.jsonl").read_bytes()
        if shown := publish.first_request(self.agent.folder):
            files["builder/what-it-was-shown.json"] = json.dumps(shown, ensure_ascii=False, indent=1).encode()
        self.run.finish(self.steps, files)
        self.run.save_state(status="failed" if result["problem"] else "finished", ended=publish.now(), forms=forms_of(result, form), pictures=len(list(self.folder.glob("slides/*.png"))))


def forms_of(result, form):
    """The merged numbers and those of each judge, in the shape the page shows."""
    if not result["answers"]:
        return []
    words = [(field, f"{question['ask'].split('.')[0]}: {line}") for question in form.questions for field, line in question["lines"].items()]

    def shown(value):
        return "missing" if value is None else str(value)

    merged = [{"ask": line, "answer": shown(result["answers"][field]["result"]), "note": f"{result['answers'][field]['judges_who_agree']} of 3 judges agree"} for field, line in words]
    return [{"judge": "merged", "result": "judged", "answers": merged}] + [
        {"judge": f"judge {number + 1}", "result": "judged", "answers": [{"ask": line, "answer": shown(result["answers"][field]["judges"][number]), "note": ""} for field, line in words]}
        for number in range(3)]
