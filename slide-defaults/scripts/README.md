# Scripts that run one topic

One topic is six presentations, built at the same time. The plan is in [START-HERE.md](../START-HERE.md), the judges' text in [JUDGE-QUESTIONS.md](../JUDGE-QUESTIONS.md).

> These scripts also need a container setup and a few helpers (`agent-sandbox`, `experiment-kit`, `tools`) that aren't part of this folder. They are here to show how the work was done.

## Run a topic

Replace `volcanoes` with `bread`, `jazz`, `saving` or `sleep` for the others.

```bash
bash /path/to/project/slide-defaults/scripts/setup.sh volcanoes      # about 3 minutes; must end with "Ready."
cd ~/slide-run/scripts
nohup setsid python3 batch.py volcanoes > ~/slide-run/volcanoes.log 2>&1 &
```

Then follow it. Repeat this until the log says "This topic is finished" or "With problems":

```bash
timeout 570 tail -n +1 -f ~/slide-run/volcanoes.log
```

**How long:** about 10 to 15 minutes. For volcanoes, the builders took 5 to 8 minutes each with six at once, and three judges took about 15 seconds. A builder is stopped after 90 minutes.

## Results

They are in `slide-defaults/results/volcanoes/`. Its `README.md` has the table of all six and the averages by system prompt and task. `data.csv` has every number.
Each presentation has a folder such as `volcanoes_full_list/` with a README that names every file. All of it is saved after each presentation, not only at the end.
While they work, the builders can be followed on the dashboard under the study `slide-defaults`.

## If something goes wrong

A problem stops only the presentation it is in. The log and the topic's README say what happened.

| What happened | What to do |
| --- | --- |
| The script stopped | `python3 batch.py volcanoes --resume`. Builders that are still at work or finished on this machine are picked up again, and nothing finished is done twice |
| Measuring, drawing or judging failed | The same: `--resume` does only what is missing |
| A builder failed, or its machine is gone | `python3 batch.py volcanoes --again 5`. It builds number 5 anew in `volcanoes_basic_list_2` and keeps the first one. Needs no `--resume` |
| "Nothing was started, because these already exist" | This topic was run before, or is running. Look before you use `--resume` |

Numbers: 1 `full_list`, 2 `full_plain`, 3 `middle_list`, 4 `middle_plain`, 5 `basic_list`, 6 `basic_plain`.

## The files

| File | What it does |
| --- | --- |
| `batch.py` | Runs a topic: build, save, measure, draw, judge, merge, sum up |
| `judge.py` | Three judges for one presentation. Can be run alone on any folder of slide pictures |
| `form.json`, `form.py` | The judges' questions, and the check of each answer |
| `merge.py` | Two of three, otherwise the middle number |
| `features.py`, `colors.py` | Measures a presentation. Can be run again later on saved files |
| `feature_list.json` | Which measured values the tables show, and in what words |
| `summary.py` | Writes the tables. Can be run again at any time: `python3 summary.py TOPIC_FOLDER` |
| `dashboard.py` | Feeds the dashboard. If that fails, the work goes on |
| `material/` | The two task texts, the system prompts, and topics with their photos |
| `claude_code_note.txt` | What Claude Code adds to a judge's request by itself. Anything else is blocked |
| `check.py`, `check_batch.py` | Checks with a scripted stand-in. They never reach a real model |

## Good to know

- Each builder and each judge has a container, network and log folder of its own. Builders get only the photos, judges only the slide pictures and the questions.
- The login stays outside all containers.
- A judge whose answer is in the wrong format is replaced by a new one, up to three tries. If one judge is still missing, a number stands only if the other two agree.
  With two judges missing, nothing is merged and the presentation is reported.
- Titles that don't add up are only noted. The number of titles in the file is the script's own finding, so it can be off where a title is hard to recognize.
- A photo is recognized by its many different colors. Charts and tables drawn from plain shapes are not found by the script.
- First real topic: volcanoes, 22 December 2026, six of six without problems.
- Tested on 22 December 2026 with a stand-in for the model only: a whole topic, a failed builder, wrong answers from judges, a restart, and the dashboard feed. The leak check found nothing for all six pairs of prompt and task.
