# What does Claude do by default when it makes a PowerPoint?

Claude Opus 5.6 made 60 presentations: 5 topics, 3 system prompts and 2 tasks, each without and with Anthropic's PowerPoint skill. Our tasks never said how they should look. Scripts measured every file, and three separate Claude Opus 5.6 judges counted things like icons and diagrams in the slide pictures.

This folder holds the paper, a short overview, and everything that was saved.

## Start here

| What | Where |
| --- | --- |
| **The paper on all 60: setup, results and analysis** | [paper/](paper/), also as a [PDF](paper/research.pdf) |
| What the skill changes, with all tables | [skill-series/](skill-series/) |
| Every number of all 60 presentations | [skill-series/comparison.csv](skill-series/comparison.csv) |
| The first 30, without the skill: 10 findings as a PDF | [overview/](overview/) |
| The first 30: the first, longer paper | [paper/first-version/](paper/first-version/) |
| The first 30: all results in one page | [results/SUMMARY.md](results/SUMMARY.md) |
| The first 30: every measured number | `data.csv` in each topic's folder, for example [results/bread/data.csv](results/bread/data.csv) |

## All folders

| Folder or file | What |
| --- | --- |
| [skill-series/](skill-series/) | The 30 presentations with the skill: [results](skill-series/results/), and the [scripts](skill-series/scripts/) that differ from the first series |
| [results/](results/) | The 30 without the skill. One folder per topic: [volcanoes](results/volcanoes/), [bread](results/bread/), [jazz](results/jazz/), [saving](results/saving/), [sleep](results/sleep/) |
| [scripts/](scripts/) | The scripts that built, measured and judged the presentations |
| [scripts/material/](scripts/material/) | The exact [task with the list](scripts/material/task_list.txt), [task without it](scripts/material/task_plain.txt), the [middle](scripts/material/prompts/middle.txt) and [basic](scripts/material/prompts/basic.txt) system prompts, and the topics with their photos |
| [JUDGE-QUESTIONS.md](JUDGE-QUESTIONS.md) | What the judges were asked, and how three answers became one |
| [START-HERE.md](START-HERE.md) | The plan, written before the first build |
| [DECISIONS.md](DECISIONS.md) | What was decided along the way, and when |
| [CLEANING.md](CLEANING.md) | What was removed before publishing |

## In a topic's folder

This holds for both series. With the skill, the names end in `_skill`.

- `README.md` has the table with all six presentations.
- `NOTES.md` says what to be careful with. Read it before using the numbers.
- `data.csv` has one number per line: topic, presentation, system prompt, task, source, name and value.
- There is one folder per presentation, named `TOPIC_PROMPT_TASK`, such as [bread_full_list](results/bread/bread_full_list/). `list` is the task that names what to include, `plain` the one that doesn't.

## In a presentation's folder

| File | What |
| --- | --- |
| `presentation.pptx` | The presentation |
| `slides/`, `sheet.png` | A picture of every slide, and all of them on one page |
| `builder/steps.txt` | What the builder did, one step per line. The easiest way in |
| `builder/events.jsonl`, `builder/claude_output.jsonl` | The same in full |
| `builder/model_traffic/` | Every request to the model and every reply |
| `builder/images/` | The pictures the builder looked at. Requests name them by file |
| `builder.json` | Tokens, cost and timing |
| `features.json`, `facts.json`, `from_pictures.json` | Everything the script measured |
| `judges/` | What the judges were shown, each judge's request, reply and answers, and the merged numbers |

## Presentations that don't count

[results/volcanoes/old_task_text_not_counted/](results/volcanoes/old_task_text_not_counted/) holds three volcano presentations built with an earlier text of the plain task, which didn't mention that there is no internet. They are in no table, average or `data.csv`.

## Good to know

- **Times** are in UTC.
- **Costs** are at API prices.
- **Fonts:** the containers had no Georgia, Calibri or Cambria. The slide pictures show free fonts of the same width: Gelasio, Carlito and Caladea. They may also have influenced which fonts Claude chose.
- **Details in the PowerPoint files:** "Microsoft Macintosh PowerPoint", the name Steve Canny and the date 2013 come from the template of python-pptx, the tool the builders used.
- **The scripts won't run as they are.** They need a container setup and a few helpers that aren't part of this folder. `features.py`, `merge.py` and `summary.py` show how the numbers were made.

## The PowerPoint skill

[skill-image/pptx](skill-series/scripts/skill-image/pptx/) is a copy of [Anthropic's PowerPoint skill](https://github.com/anthropics/skills/tree/main/skills/pptx), under the [Apache 2.0 license](skill-series/scripts/skill-image/pptx/LICENSE.txt). Its `scripts/office/schemas` folder is left out here. Take it from the original.

## Photos

The 15 photos are by Carol M. Highsmith, from the Carol M. Highsmith Archive at the Library of Congress, which knows of no restrictions on publishing them. `about.txt` next to the photos says what each one shows. The mural in `mural.jpg` is by Randy Spicer, who may hold the copyright to the painting.
