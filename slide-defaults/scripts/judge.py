#!/usr/bin/env python3
"""Let three judges fill in the form for one presentation, then merge their answers.

Each judge is one call without tools, in a new container of its own with no files, no shared folders and no network
except the recorded line to the model. Every request is compared with what the judge should see before it is let through.

Usage: judge.py SLIDES_FOLDER OUT_FOLDER --kit AGENT_SANDBOX_FOLDER [--upstream URL]
"""
import argparse
import base64
import concurrent.futures
import datetime
import hashlib
import io
import json
import os
import pathlib
import re
import secrets
import subprocess
import sys

from PIL import Image

from form import SYSTEM, Form
from merge import merge

MODEL, EFFORT = "claude-opus-5-6", "high"
LARGEST_PNG = 400_000  # Claude Code turns large pictures into JPEG by itself, so we do it first, the same way for all judges.
MOST_REQUESTS = 6
ATTEMPTS = 3
# All that Claude Code adds by itself. Anything else stops the judge. Only the version and today's date may differ.
NOTE = re.escape(pathlib.Path(__file__).with_name("claude_code_note.txt").read_text().strip())
KNOWN_EXTRAS = [re.compile(pattern) for pattern in (
    r"x-anthropic-billing-header: [\w.;=\- ]*",
    r"You are a Claude agent, built on Anthropic's Claude Agent SDK\.",
    NOTE.replace(re.escape("{version}"), r"[\w.\-]+").replace(re.escape("{date}"), r"\d{4}-\d\d-\d\d"),
)]


def pictures_in(folder):
    """Return the slides in order as (kind, bytes). The names of the files are not passed on."""
    pictures = []
    for path in sorted(folder.glob("slide-*.png")):
        data = path.read_bytes()
        if len(data) > LARGEST_PNG:
            small = io.BytesIO()
            Image.open(io.BytesIO(data)).convert("RGB").save(small, "JPEG", quality=90)
            pictures.append(("image/jpeg", small.getvalue()))
        else:
            pictures.append(("image/png", data))
    if not pictures:
        sys.exit(f"There are no slides in {folder}.")
    return pictures


def content_for(form, pictures):
    parts = []
    for number, (kind, data) in enumerate(pictures, 1):
        parts += [{"type": "text", "text": f"Slide {number}"},
                  {"type": "image", "source": {"type": "base64", "media_type": kind, "data": base64.b64encode(data).decode()}}]
    return [*parts, {"type": "text", "text": form.message()}]


def differences(body, content):
    """Compare a request with what the judge should see, and list everything that is missing or extra."""
    found = [f"tool {tool.get('name')}" for tool in body.get("tools") or [] if tool.get("name") != "StructuredOutput"]
    if body.get("model") != MODEL:
        found.append(f"model {body.get('model')}")
    system = body.get("system") or []
    texts = [system] if isinstance(system, str) else [block["text"] for block in system]
    shown = []
    for message in body["messages"]:
        blocks = [{"type": "text", "text": message["content"]}] if isinstance(message["content"], str) else message["content"]
        for block in blocks:
            if message["role"] == "assistant" or block["type"] == "tool_result":
                continue  # The judge's own answer, and the note that it was received.
            if block["type"] == "image":
                shown.append(block["source"]["data"])
            elif block["type"] == "text":
                texts.append(block["text"])
            else:
                found.append(f"a block of type {block['type']}")
    if shown != [part["source"]["data"] for part in content if part["type"] == "image"]:
        found.append("the pictures differ")
    for expected in [SYSTEM, *(part["text"] for part in content if part["type"] == "text")]:
        if expected in texts:
            texts.remove(expected)
        else:
            found.append(f"missing: {expected[:60]!r}")
    return found + [f"extra text: {text[:300]!r}" for text in texts if not any(known.fullmatch(text.strip()) for known in KNOWN_EXTRAS)]


def checked_gateway(gateway, content):
    """Make the kit's gateway refuse any request that differs from what a judge should see, before it leaves this machine."""
    own_rules = gateway.check_request

    def check(body):
        own_rules(body)
        if found := differences(body, content):
            raise gateway.Refused("not what the judge should see: " + "; ".join(found))

    gateway.check_request = check
    return gateway


def sealed_call(number, form, content, folder, kit, upstream):
    """Run one judge in a new container and return its answers."""
    gateway, supervisor = kit
    traffic = folder / "model_traffic"
    traffic.mkdir(parents=True)
    tag, log = "j-" + secrets.token_hex(4), open(folder / "events.jsonl", "a")

    def record(kind, details):
        log.write(json.dumps({"time": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds"), "kind": kind, **details}) + "\n")
        log.flush()

    env = {"ANTHROPIC_BASE_URL": f"http://127.0.0.1:{gateway.LISTEN_PORT}", "CLAUDE_CODE_OAUTH_TOKEN": gateway.PLACEHOLDER,
           "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "ENABLE_TOOL_SEARCH": "false",
           **{f"ANTHROPIC_DEFAULT_{size}_MODEL": MODEL for size in ("OPUS", "SONNET", "HAIKU")}}
    try:
        supervisor.docker("run", "--detach", "--name", tag, "--network", "none", "--hostname", "workstation", "--read-only",
                          "--user", "65534:65534", *supervisor.SEALED, "--entrypoint", "sleep", supervisor.IMAGE, "infinity")
        pid = int(supervisor.docker("inspect", "--format", "{{.State.Pid}}", tag))
        door = gateway.Gateway(gateway.listen_inside(pid, gateway.LISTEN_PORT), gateway.PROVIDERS["claude"],
                               "" if upstream else os.environ["INNER_CLAUDE_TOKEN"], traffic, record, MOST_REQUESTS, upstream)
        door.start()
        supervisor.docker("create", "-i", "--name", tag + "-judge", "--network", f"container:{tag}", "--user", "1000:1000", *supervisor.SEALED,
                          *[part for name, value in env.items() for part in ("--env", f"{name}={value}")], supervisor.IMAGE,
                          "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose", "--no-session-persistence",
                          "--strict-mcp-config", "--setting-sources", "", "--tools", "", "--model", MODEL, "--effort", EFFORT,
                          "--system-prompt", SYSTEM, "--json-schema", json.dumps(form.schema()))
        # Before it starts: nothing shared in, and not one file added to the plain image.
        about = json.loads(supervisor.docker("inspect", tag + "-judge"))[0]
        added = supervisor.docker("diff", tag + "-judge").strip()
        record("container", {"image": about["Image"], "shared_folders": about["Mounts"], "files_added": added})
        if about["Mounts"] or added:
            raise RuntimeError(f"judge {number}: the container is not empty: {about['Mounts']} {added}")
        done = subprocess.run(["docker", "start", "--attach", "--interactive", tag + "-judge"], capture_output=True, text=True, timeout=1800,
                              input=json.dumps({"type": "user", "message": {"role": "user", "content": content}}) + "\n")
        door.stop()
    finally:
        subprocess.run(["docker", "rm", "--force", tag, tag + "-judge"], capture_output=True)
        log.close()
    (folder / "output.jsonl").write_text(done.stdout)
    (folder / "errors.txt").write_text(done.stderr)
    result = next((json.loads(line) for line in reversed(done.stdout.splitlines()) if '"type":"result"' in line), {})
    answers = result.get("structured_output")
    if not answers:
        refused = [event["reason"] for event in map(json.loads, open(folder / "events.jsonl")) if event["kind"] == "model_refused"]
        raise RuntimeError(f"judge {number} gave no form: {refused or result.get('result') or done.stderr[-500:]}")
    (folder / "form.json").write_text(json.dumps(answers, indent=1, ensure_ascii=False))
    return answers


def judge_until_complete(number, form, content, slides, out, kit, upstream):
    """Return a usable form, or None after three tries. Each try is a new judge in a new container with the same request.

    It is not told what was wrong before. Every failed answer is kept.
    """
    for attempt in range(1, ATTEMPTS + 1):
        folder = out / f"judge-{number}"
        try:
            answers = sealed_call(number, form, content, folder, kit, upstream)
            if not (found := form.problems_in(answers, slides)):
                return answers
        except (RuntimeError, subprocess.TimeoutExpired) as error:
            found = [str(error)]
        (folder / "problem.txt").write_text("\n".join(found))
        folder.rename(out / f"judge-{number}-incomplete-{attempt}")
    print(f"Judge {number} is missing after {ATTEMPTS} tries: {'; '.join(found)}", file=sys.stderr)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slides", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--kit", type=pathlib.Path, required=True)
    parser.add_argument("--upstream", help="for tests: a stand-in model at this http address")
    args = parser.parse_args()
    sys.path.insert(0, str(args.kit))
    import gateway
    import supervisor

    form = Form()
    supervisor.ensure_docker()
    supervisor.ensure_image()
    pictures = pictures_in(args.slides)
    content = content_for(form, pictures)
    args.out.mkdir(parents=True)  # Fails if it exists, so that no earlier result is overwritten.
    (args.out / "shown.json").write_text(json.dumps({
        "form": form.fingerprint, "questions": form.questions, "model": MODEL, "effort": EFFORT, "system": SYSTEM, "message": form.message(),
        "pictures": [{"slide": n, "type": kind, "sha256": hashlib.sha256(data).hexdigest()} for n, (kind, data) in enumerate(pictures, 1)]}, indent=1))
    kit = checked_gateway(gateway, content), supervisor
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        waiting = [pool.submit(judge_until_complete, number, form, content, len(pictures), args.out, kit, args.upstream) for number in (1, 2, 3)]
    try:
        merged = merge(form, [judge.result() for judge in waiting], len(pictures))
    except ValueError as error:
        sys.exit(f"Not merged: {error}")
    (args.out / "merged.json").write_text(json.dumps(merged, indent=1, ensure_ascii=False))
    print(json.dumps(merged, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
