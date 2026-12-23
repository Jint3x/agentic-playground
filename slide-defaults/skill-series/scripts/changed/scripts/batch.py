#!/usr/bin/env python3
"""Run one topic from start to finish: six presentations at once, each measured, drawn and judged, then one summary.

The six are every pair of three system prompts (full, middle, basic) and two task texts (list, plain).
Each presentation and each judge has a container, network and folder of its own, and a problem with one stops only that one.
It refuses to start if anything of the topic already exists. With --resume it goes on where it was broken off, and
nothing that is finished is done again. Everything is saved to the project files as each presentation finishes.
It never starts another topic by itself.

Usage: batch.py TOPIC [--only 1,2] [--resume] [--again 3] [--save FOLDER] [--check-only]
"""
import argparse
import concurrent.futures
import datetime
import fcntl
import gzip
import hashlib
import json
import lzma
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile
import threading
import time
import traceback

HERE = pathlib.Path(__file__).resolve().parent
KIT, SANDBOX = HERE.parent / "experiment-kit", HERE.parent / "agent-sandbox"
sys.path[:0] = [str(KIT), str(SANDBOX), str(HERE.parent / "tools")]

import experiment  # noqa: E402
import meter  # noqa: E402
import publish  # noqa: E402
import review  # noqa: E402
import sandbox  # noqa: E402
import supervisor  # noqa: E402
from scrub import scrub  # noqa: E402

import dashboard  # noqa: E402
import summary  # noqa: E402
from form import Form  # noqa: E402

MATERIAL = HERE / "material"
SAVED = pathlib.Path("/path/to/project/slide-defaults/skill-series/results")
IMAGE, SKILL = "experiment-skill:1", "pptx"  # The first series' image, plus the PowerPoint skill and the programs it expects.
WORK = HERE.parent / "results"
MODEL, EFFORT = "claude-opus-5-6", "high"
PROMPTS = {"full": None, "middle": "prompts/middle.txt", "basic": "prompts/basic.txt"}  # Full is Claude Code's own.
TASKS = {"list": "task_list.txt", "plain": "task_plain.txt"}
RUNS = [(prompt, task) for prompt in PROMPTS for task in TASKS]
ASKED_FOR = [1, 2]  # Only the full prompt at first. The other two were built later.
MOST_SLIDES = 20
BUILDER_MINUTES = 90
LONG_MEMORY = [{"id": lzma.FILTER_LZMA2, "preset": 1, "dict_size": 128 << 20}]
SECONDS_BETWEEN_LOOKS = 3
# Drawing and judging wait their turn, so that they don't slow down the builders that are still at work.
packing, drawing, judging, saying, summing = threading.Lock(), threading.Lock(), threading.Semaphore(2), threading.Lock(), threading.Lock()


def say(run, text):
    with saying:
        print(f"{datetime.datetime.now():%H:%M:%S} {run.name}: {text}", flush=True)


def write(path, value):
    """Write in one step, so that an interruption never leaves half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    draft = path.with_name(path.name + ".draft")
    draft.write_text(json.dumps(value, indent=1, ensure_ascii=False))
    draft.replace(path)


def read(path):
    return json.loads(path.read_text()) if path.exists() else {}


class Presentation:
    """One of the six, with its folder. Each step leaves a file, which is how a restart knows what is done.

    A repeated build gets _2 at the end, then _3. The newest one counts, and the earlier ones stay as they are.
    """

    def __init__(self, topic, number, material, work, saved, again=False):
        self.topic, self.number, (self.prompt, self.task_name) = topic, number, RUNS[number - 1]
        base = f"{topic}_{self.prompt}_{self.task_name}_skill"
        names = [base, *(f"{base}_{place}" for place in range(2, 100))]
        there = [name for name in names if (work / topic / name).exists() or (saved / topic / name).exists()]
        self.name = names[len(there)] if again else (there or names)[-1 if there else 0]
        self.folder, self.saved = work / topic / self.name, saved / topic / self.name
        self.material, self.media = material, material / "topics" / topic / "media"

    def settings(self):
        subject = (self.material / "topics" / self.topic / "topic.txt").read_text().strip()
        prompt = PROMPTS[self.prompt] and (self.material / PROMPTS[self.prompt]).read_text().strip()
        return {"topic": self.topic, "system_prompt_name": self.prompt, "task_name": self.task_name, "model": MODEL, "effort": EFFORT, "skills": [SKILL], "image": IMAGE,
                "task": (self.material / TASKS[self.task_name]).read_text().strip().replace("{topic}", subject),
                "system_prompt": prompt or "Claude Code's own. Its full text is in builder/first_request.json.",
                "photos": {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted(self.media.iterdir())}}

    def bring_back(self):
        """Go on from the project files if this machine does not have the folder, for example after a restart."""
        if not self.folder.exists() and self.saved.exists():
            shutil.copytree(self.saved, self.folder, copy_function=shutil.copyfile)

    def save(self):
        shutil.copytree(self.folder, self.saved, dirs_exist_ok=True, copy_function=shutil.copyfile, ignore=shutil.ignore_patterns("*.draft"))


def start(run, upstream):
    """Start the builder, unless it was started before."""
    note = run.folder / "started.json"
    if not note.exists():
        settings = run.settings()
        write(run.folder / "settings.json", settings)
        settings["system_prompt"] = settings["system_prompt"] if PROMPTS[run.prompt] else None
        workspace = run.folder.parent / f".files-{run.number}"
        shutil.rmtree(workspace, ignore_errors=True)
        shutil.copytree(run.media, workspace / "media", copy_function=shutil.copyfile)
        try:
            name = experiment.launch(settings["task"], workspace, run.name.replace("_", "-"), settings, upstream, BUILDER_MINUTES)
        finally:
            shutil.rmtree(workspace)
        write(note, {"container_run": name, "image": supervisor.docker("image", "inspect", "--format", "{{.Id}}", IMAGE).strip()})
        run.save()
        say(run, "the builder has started")


def wait_for_builder(run):
    name = read(run.folder / "started.json")["container_run"]
    if not (sandbox.RUNS / name).exists():
        raise RuntimeError(f"the builder ran on another machine and its record is gone. Start it anew with --again {run.number}")
    folder = sandbox.find_run(name)
    while not sandbox.is_over(state := sandbox.read_state(folder)):
        if time.time() - state.get("started", time.time()) > 60 * (BUILDER_MINUTES + 10):
            raise RuntimeError(f"the builder is over its time but was never stopped. Start it anew with --again {run.number}")
        time.sleep(SECONDS_BETWEEN_LOOKS)
    return folder


def pack(source, target):
    with open(source, "rb") as plain, gzip.open(target, "wb") as packed:
        shutil.copyfileobj(plain, packed)


def keep_everything(run, folder):
    """Save all that the container's run left behind: log, files before and after, and all traffic with the model."""
    if (run.folder / "builder.json").exists():
        return
    login = os.environ.get("INNER_CLAUDE_TOKEN", "").encode()
    raw = [path for path in [*(folder / "model_traffic").glob("*"), *folder.glob("*.json*"), *folder.glob("*.log")] if path.is_file()]
    if leaky := [path.name for path in raw if login and login in path.read_bytes()]:
        raise RuntimeError(f"the login is in {leaky}. Nothing was saved")
    target = run.folder / "builder"
    shutil.rmtree(target, ignore_errors=True)
    facts = experiment.keep_record(folder, target)
    steps = [publish.step_from_event("builder", event) for event in review.load(folder)]
    (target / "steps.txt").write_text(scrub("\n".join(f"{step['time'][11:19]} {step['ref']} {step['kind']}: {step['summary']}" for step in steps if step["kind"] != "routine")) + "\n")
    # Each request repeats the one before. Only a packer with a long memory notices that and saves the space.
    with packing, lzma.open(target / "model_traffic.tar.xz", "wb", filters=LONG_MEMORY) as packed, tarfile.open(fileobj=packed, mode="w|") as archive:
        archive.add(folder / "model_traffic", "model_traffic")
    for path in raw:
        if path.parent == folder:
            pack(path, target / f"{path.name}.gz")
    numbers = meter.agent_numbers(review.load(folder), sandbox.read_state(folder), meter.read_raw(folder / "claude_output.jsonl"))
    write(run.folder / "builder.json", facts | {"meter": numbers, "limit": meter.limit_points(meter.read_raw(folder / "claude_output.jsonl")),
                                                "opened_the_media_folder": opened_media(review.load(folder)),
                                                "skill": skill_use(review.load(folder))})


def skill_use(events):
    """Say whether the builder opened the skill, as a skill or as a file, and which of its scripts it started."""
    calls = [event for event in events if event["kind"] == "tool_call"]
    place = next((number for number, event in enumerate(calls, 1) if event["tool"] == "Skill" and event["args"].get("skill") == SKILL
                  or f"skills/{SKILL}/SKILL.md" in json.dumps(event["args"])), None)
    started = [" ".join(event["argv"]) for event in events if event["kind"] == "command"]
    scripts = ("slide_text.py", "thumbnail.py", "add_slide.py", "clean.py", "validate.py", "soffice.py")
    code = json.dumps([event["args"] for event in calls])
    return {"opened": place is not None, "opened_at_step": place, "scripts": {name: any(f"/{name}" in line for line in started) for name in scripts}
            | {"apply_theme.js": bool(re.search(r"applyTheme\(|node [^\"]*apply_theme", code))}, "react_icons": "react-icons" in code}


def opened_media(events):
    """Say whether the builder looked at the photos, which the plain task does not mention."""
    calls = [json.dumps(event["args"]) for event in events if event["kind"] == "tool_call"]
    return any("media" in call for call in calls)


def isolated(script, *arguments):
    """Read the builder's file in a program of its own, without this machine's logins in reach."""
    done = subprocess.run([sys.executable, "-I", script, *arguments], capture_output=True, text=True, timeout=300, cwd="/", env={"PATH": os.environ["PATH"], "LANG": "C.UTF-8"})
    if done.returncode:
        raise RuntimeError(f"{pathlib.Path(script).name}: {done.stderr.strip()[-1500:] or 'failed'}")


def measure_and_draw(run, folder):
    deck, facts, drawn = (run.folder / name for name in ("presentation.pptx", "facts.json", "from_pictures.json"))
    if not deck.exists() and not experiment.take_out(folder / "workspace_after.tar", "presentation.pptx", deck):
        deck.unlink(missing_ok=True)
        raise RuntimeError("the builder left no presentation.pptx")
    if not facts.exists():
        isolated(KIT / "measure.py", deck, facts, run.media)
    if not drawn.exists():
        shutil.rmtree(run.folder / "slides", ignore_errors=True)
        with drawing:
            problem = experiment.draw(deck, read(facts), run.folder)
        if problem:
            drawn.unlink(missing_ok=True)
            raise RuntimeError(f"drawing the slides: {problem}")
    if len(list((run.folder / "slides").glob("slide-*.png"))) != read(facts)["slides"]:
        raise RuntimeError("the number of drawn slides differs from the number in the file")
    isolated(HERE / "features.py", KIT, deck, facts, drawn, run.folder / "slides", run.folder / "features.json")


def judge(run, upstream):
    """Ask the three judges. A broken-off attempt is kept next to the new one."""
    target = run.folder / "judges"
    if (target / "merged.json").exists():
        return
    if target.exists():
        target.rename(next(path for number in range(1, 100) if not (path := run.folder / f"judges-broken-off-{number}").exists()))
    with judging:
        done = subprocess.run([sys.executable, HERE / "judge.py", run.folder / "slides", target, "--kit", SANDBOX, *(["--upstream", upstream] if upstream else [])],
                              capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"judges: {done.stderr.strip()[-1500:]}")


def judge_numbers(run):
    """Cost and time of each judge, also of those who gave no complete form."""
    found = {}
    for folder in sorted(run.folder.glob("judges*/judge-*")):
        events = [json.loads(line) for line in open(folder / "events.jsonl")]
        found[f"{folder.parent.name}/{folder.name}"] = meter.agent_numbers(events, {}, meter.read_raw(folder / "output.jsonl"))
    return found


def total(values):
    return None if None in values else sum(values)


def add_up(run, problem):
    """Put the main results of one presentation into one file. A total that does not add up is noted, never repaired."""
    merged = read(run.folder / "judges/merged.json")
    answers, features, builder = merged.get("answers"), read(run.folder / "features.json"), read(run.folder / "builder.json")
    notes = [f"Judge {number} is missing: no usable form in three tries." for number in merged.get("missing_judges", [])]
    if not merged and not problem:
        notes.append("Not judged yet.")
    if answers and features:
        for start, expected, what in (("titles_", features["title_words"]["slides_with_title"], "slides with a title"), ("boxes_", features["slides"]["count"], "slides")):
            fields = [field for field in answers if field.startswith(start)]
            totals = [total([answers[field]["judges"][number] for field in fields]) for number in range(3)] + [total([answers[field]["result"] for field in fields])]
            if fields and set(totals) - {None, expected}:
                *judges, together = ["missing" if value is None else value for value in totals]
                notes.append(f"{start.strip('_').capitalize()} don't add up: the file has {expected} {what}; the judges' totals are {', '.join(map(str, judges))}, and after merging {together}.")
    if features and features["slides"]["count"] > MOST_SLIDES:
        notes.append(f"It has {features['slides']['count']} slides, more than the {MOST_SLIDES} allowed.")
    if builder and builder["status"] != "finished":
        notes.append(f"The builder stopped early: {builder['status']} {builder.get('reason', '')}".strip())
    judges = judge_numbers(run)
    write(run.folder / "result.json", {
        "name": run.name, "topic": run.topic, "system_prompt": run.prompt, "task": run.task_name, "problem": problem, "notes": notes, "answers": answers, "features": features,
        "cost": {"builder": builder.get("meter", {}).get("cost"), "judges": round(sum(one["cost"] for one in judges.values()), 4)},
        "minutes": builder.get("minutes"), "usage_limit": max(builder.get("limit") or [], key=lambda point: point["time"], default=None), "judge_numbers": judges, "opened_the_media_folder": builder.get("opened_the_media_folder"), "skill": builder.get("skill")})


def show_live(run):
    """Put the builder on the dashboard. Returns None if that does not work, because nothing depends on it."""
    try:
        settings = {"Topic": run.topic, "System prompt": run.prompt, "Task": run.task_name, "Skill": SKILL, "Effort": EFFORT}
        return dashboard.Feed(run.folder, read(run.folder / "started.json")["container_run"], run.name, settings)
    except Exception as error:
        say(run, f"not on the dashboard: {error!r}")


def sum_up(run):
    """Bring the topic's table up to date after each presentation, so that it is there even if the others never finish."""
    with summing:
        summary.write_readme(run.folder)
        run.save()
        summary.write_topic(run.saved.parent)


def carry_out(run, upstream, show, judges=True):
    """Take one presentation through every step. A problem stops only this one."""
    problem, feed = None, None
    try:
        if not read(run.folder / "result.json").get("answers"):
            start(run, upstream["builder"])
            feed = show_live(run) if show else None
            folder = wait_for_builder(run) if not (run.folder / "facts.json").exists() else None
            if folder:
                say(run, "the builder has stopped; saving, measuring and drawing")
                keep_everything(run, folder)
            measure_and_draw(run, folder)
            run.save()
            if judges:
                say(run, "asking the three judges")
                judge(run, upstream["judge"])
    except (Exception, SystemExit) as error:  # Whatever goes wrong here must not reach the other five.
        problem = str(error) or repr(error)
        (run.folder / "problem.txt").write_text(traceback.format_exc())
    add_up(run, problem)
    sum_up(run)
    if feed:
        try:
            feed.finish(read(run.folder / "result.json"), Form())
        except Exception as error:
            say(run, f"the dashboard does not have the results: {error!r}")
    say(run, f"PROBLEM: {problem}" if problem else "done")
    return problem


def get_ready(topic, material):
    """Look for everything that could go wrong before anything is started."""
    form = Form()
    wanted = [*(name for name in PROMPTS.values() if name), *TASKS.values(), f"topics/{topic}/topic.txt", f"topics/{topic}/media/about.txt"]
    if missing := [name for name in wanted if not (material / name).is_file()]:
        sys.exit(f"Missing in {material}: {', '.join(missing)}")
    if "{topic}" not in (material / TASKS["plain"]).read_text():
        sys.exit("The plain task has no {topic}.")
    supervisor.ensure_docker()
    experiment.build_image()
    supervisor.ensure_image()
    supervisor.docker("image", "inspect", IMAGE)  # Made by setup.sh.
    free = meter.machine()
    if free["memory_free_gb"] < 8 or free["disk_free_gb"] < 15:
        sys.exit(f"This machine is too full: {free['memory_free_gb']} GB of memory and {free['disk_free_gb']} GB of disk are free.")
    return form


def claim_folders(runs, resume):
    """Make sure that every presentation has its folders to itself."""
    taken = [str(folder) for run in runs for folder in (run.folder, run.saved) if folder.exists()]
    if taken and not resume:
        sys.exit("Nothing was started, because these already exist:\n- " + "\n- ".join(taken) + "\nUse --resume to go on with them.")
    for run in runs:
        run.bring_back()
        for folder in (run.folder, run.saved):
            folder.mkdir(parents=True, exist_ok=resume)  # Fails if another run was faster.


def run_topic(topic, numbers, material=MATERIAL, work=WORK, saved=SAVED, upstream=None, resume=False, again=(), show=True, judges=True):
    work.mkdir(parents=True, exist_ok=True)
    with open(work / f".{topic}.lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit(f"{topic} is already running on this machine.")
        runs = [Presentation(topic, number, material, work, saved, number in again) for number in numbers]
        claim_folders(runs, resume or bool(again))
        with concurrent.futures.ThreadPoolExecutor(len(runs)) as pool:
            problems = list(pool.map(lambda run: carry_out(run, upstream or {"builder": None, "judge": None}, show, judges), runs))
        return [f"{run.number} {run.name}: {problem}" for run, problem in zip(runs, problems) if problem]


def numbers_in(text):
    return [int(part) for part in text.split(",") if part]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("topic")
    parser.add_argument("--only", type=numbers_in, default=ASKED_FOR, help="numbers of the presentations, such as 1,2")
    parser.add_argument("--resume", action="store_true", help="go on with a topic that was broken off or had problems")
    parser.add_argument("--again", type=numbers_in, default=[], help="build these anew; the earlier build is kept")
    parser.add_argument("--no-judges", action="store_true", help="build, save, measure and draw only. --resume without this asks the judges later")
    parser.add_argument("--save", type=pathlib.Path, default=SAVED)
    parser.add_argument("--check-only", action="store_true", help="get this machine ready and start nothing")
    args = parser.parse_args()
    if not set(args.only) <= set(range(1, len(RUNS) + 1)) or not set(args.again) <= set(args.only):
        parser.error(f"there are presentations 1 to {len(RUNS)}")
    form = get_ready(args.topic, MATERIAL)
    print(f"Ready. Judges' form {form.fingerprint}. " + ", ".join(f"{number} {prompt}-{task}" for number, (prompt, task) in enumerate(RUNS, 1)))
    if args.check_only:
        return
    if not os.environ.get("INNER_CLAUDE_TOKEN"):
        sys.exit("There is no login for the containers on this machine.")
    problems = run_topic(args.topic, args.only, saved=args.save, resume=args.resume, again=args.again, judges=not args.no_judges)
    print(f"\nSaved in {args.save / args.topic}. Start with README.md.")
    if problems:
        sys.exit("With problems. Add --resume to go on where it stopped, or --again NUMBER for a new builder:\n- " + "\n- ".join(problems))
    print("This topic is finished. Ask before you start the next one.")


if __name__ == "__main__":
    main()
