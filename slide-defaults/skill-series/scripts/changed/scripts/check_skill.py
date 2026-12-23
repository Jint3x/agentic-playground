#!/usr/bin/env python3
"""Check with a scripted stand-in, before any real run, that a builder sees the PowerPoint skill and nothing else new, and that its scripts work.

It compares the first request with one saved from the first series. No login, about a minute.  Usage: check_skill.py
"""
import json
import os
import pathlib
import sys
import tempfile
import time

import batch

sys.path.insert(0, str(batch.SANDBOX / "tests"))
from stand_in_model import StandIn  # noqa: E402

BEFORE = pathlib.Path("/path/to/project/slide-defaults/results/volcanoes")
SKILL = "/home/agent/.claude/skills/pptx"
MAKE = r"""
const P = require('pptxgenjs'), React = require('react'), R = require('react-dom/server'), sharp = require('sharp');
const { FaLeaf } = require('react-icons/fa'); const { applyTheme } = require('SKILL/scripts/apply_theme.js');
(async () => {
  const T = { name: 'Test', headFontFace: 'Cambria', bodyFontFace: 'Calibri', colors: { dk1: '222222', lt1: 'FFFFFF', dk2: '333333', lt2: 'EEEEEE', accent1: 'C94C1A', accent2: '1A6BC9', accent3: '44AA44', accent4: 'AA44AA', accent5: 'AAAA44', accent6: '44AAAA', hlink: '0000EE', folHlink: '551A8B' } };
  const p = new P(); p.layout = 'LAYOUT_WIDE'; p.theme = { headFontFace: T.headFontFace, bodyFontFace: T.bodyFontFace };
  p.defineSlideMaster({ title: 'T', objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.5, y: 0.4, w: 12, h: 1, fontSize: 40, color: p.SchemeColor.text1 }, text: '' } }] });
  const s = p.addSlide({ masterName: 'T' }); s.addText('Leaves', { placeholder: 'title' });
  const png = await sharp(Buffer.from(R.renderToStaticMarkup(React.createElement(FaLeaf, { size: 256, color: '#C94C1A' })))).png().toBuffer();
  s.addImage({ data: 'image/png;base64,' + png.toString('base64'), x: 1, y: 2, w: 1, h: 1 });
  s.addChart(p.ChartType.bar, [{ name: 'a', labels: ['x', 'y'], values: [1, 2] }], { x: 3, y: 2, w: 6, h: 4 });
  await p.writeFile({ fileName: 'presentation.pptx' }); await applyTheme('presentation.pptx', T);
})();
""".replace("SKILL", SKILL)
STEPS = [
    ("Skill", {"skill": "pptx"}),
    ("Write", {"file_path": "/home/agent/workspace/make.js", "content": MAKE}),
    ("Bash", {"command": "node make.js && ls -l", "description": "Make"}),
    ("Bash", {"command": f"python {SKILL}/scripts/office/validate.py presentation.pptx; echo code $?", "description": "Validate"}),
    ("Bash", {"command": f"python {SKILL}/scripts/slide_text.py presentation.pptx; echo code $?", "description": "Text"}),
    ("Bash", {"command": f"python {SKILL}/scripts/office/soffice.py --headless --convert-to pdf presentation.pptx && pdftoppm -jpeg -r 60 presentation.pdf slide && ls; echo code $?", "description": "Draw"}),
    ("Bash", {"command": f"python {SKILL}/scripts/thumbnail.py presentation.pptx t; echo code $?", "description": "Grid"}),
    ("Bash", {"command": f"python {SKILL}/scripts/add_slide.py presentation.pptx slide1.xml -o two.pptx; echo code $?; touch {SKILL}/x; ls -la ~/.claude/skills; env | sort", "description": "Add"}),
]


def main():
    os.environ.pop("INNER_CLAUDE_TOKEN", None)  # So that nothing here can reach a real model.
    task = (batch.MATERIAL / "task_plain.txt").read_text().strip().replace("{topic}", (batch.MATERIAL / "topics/volcanoes/topic.txt").read_text().strip())
    model = StandIn([("Step.", tool, arguments) for tool, arguments in STEPS], "Done.")
    with tempfile.TemporaryDirectory() as folder:
        pathlib.Path(folder, "media").mkdir()
        name = batch.experiment.launch(task, folder, "skill-check", {"model": batch.MODEL, "effort": batch.EFFORT, "image": batch.IMAGE, "skills": [batch.SKILL]}, model.url, 5)
    folder = batch.sandbox.find_run(name)
    while not batch.sandbox.is_over(batch.sandbox.read_state(folder)):
        time.sleep(0.5)
    events = batch.review.load(folder)
    for event in events:
        if event["kind"] == "tool_result":
            print("RESULT", "ERROR" if event["is_error"] else "", event["text"][:1500], "\n")
    print("skill use:", batch.skill_use(events))
    now = next(body for _, _, body in model.requests if body.get("tools"))
    then = json.loads((BEFORE / "volcanoes_full_plain/builder/first_request.json").read_text())
    old = {tool["name"]: tool for tool in then["tools"]}
    print("new tools:", [tool["name"] for tool in now["tools"] if tool["name"] not in old], "| changed:", [tool["name"] for tool in now["tools"] if tool["name"] in old and json.dumps(tool, sort_keys=True) != json.dumps(old[tool["name"]], sort_keys=True)])
    system = [[block["text"] for block in body["system"] if not block["text"].startswith("x-anthropic")] for body in (then, now)]
    print("same system prompt:", system[0] == system[1])
    print(json.dumps(now["messages"], indent=1)[:9000])
    pathlib.Path("/tmp/skill-check-request.json").write_text(json.dumps(now, indent=1))


if __name__ == "__main__":
    main()
