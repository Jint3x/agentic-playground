# Slide defaults: what Claude does when nobody tells it how to style slides

Approved on 22 December 2026 at 19:01 (UTC). This is the current plan. It replaces the monitoring and auditing setup of the first series.

**Two questions**
1. What does Claude Opus 5.6 do by default when it makes a PowerPoint?
2. Does the system prompt change that? And does a list of required items change it?

There is no style guidance in this series. It may come later.

## Other files here
| File | What |
| --- | --- |
| `JUDGE-QUESTIONS.md` | The exact text the judges get, and how answers are merged |
| `DECISIONS.md` | What was decided, dropped or left open, and why |
| `scripts/` | The scripts that run one topic from start to finish, with their guide |
| `results/TOPIC/` | One folder per topic, one folder per presentation in it |

## What gets built
30 presentations: 5 topics x 3 system prompts x 2 tasks.

| | Options |
| --- | --- |
| Topics, in order | volcanoes, bread, jazz, saving and interest, sleep. Spares: chess, lighthouses, honeybees |
| System prompt | `full` (Claude Code's own), `middle` (ours, about working carefully, nothing on style), `basic` ("You are a helpful assistant.") |
| Task | `list` (the first series' text with its list of items) or `plain` (only the topic, at most 20 slides, that there is no internet, and the file name). Exact texts in `scripts/material/` |
| Same for all | Opus 5.6, high effort, the topic's three photos, no internet, same container image |

The plain task doesn't mention the photos, although they are in the folder. That way only the text differs.

## How one topic runs
1. The script starts six sealed containers at once, one per presentation. Nothing is shared between them.
2. Each finished presentation is saved with its slide pictures, prompts, every step, cost and timing.
3. A script measures the file.
4. Three Opus 5.6 judges per presentation count things in the slide pictures. Each has its own new container, no tools, and sees only the pictures and the questions.
5. A script merges the three judges. No agent is involved.
6. The topic's table is made: all six presentations, averages by system prompt and by task.
7. A short summary is written before the next topic starts.

There are no auditors, no live monitoring by agents, and no trial run.

## What the script measures
Average, middle, lowest and highest wherever something can be counted.
- **Text:** number of slides, words per slide, words per title, bullets per slide, words of notes per slide
- **Fonts:** title font and size, body font and size, number of fonts, number of text sizes, alignment
- **Color:** most used colors by area, number of accent colors, light and dark backgrounds, contrast, colors used in charts, colors used in tables
- **Content:** photos, charts and their kinds, tables, shapes and lines per slide

Left out on purpose: empty space, transitions and animations. They can still be read from the saved files.

## What is saved for every presentation
Raw data is never thrown away, so other analyses or new judges can run later without building again.
- the PowerPoint file, and a picture of every slide
- the exact system prompt, task and first request
- every step of the builder, tokens, cost, total time, time between calls
- all measured values
- each judge's full answers, failed answers too, with their requests and logs
- the merged result, with all three numbers and how many judges agreed

## Labels
`TOPIC_PROMPT_TASK`, for example `volcanoes_full_list` or `bread_basic_plain`. A repeated build gets `_2` at the end. Judges are `judge-1` to `judge-3`.

## Cost
Estimate: about $16 per topic and $80 for all 30, at API prices.

## After all 30
The overall defaults, what the system prompt and the list change, and charts such as the most used colors or diagrams per presentation.

## State
See "Progress" in `DECISIONS.md`.
