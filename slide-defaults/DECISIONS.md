# Decisions, and how the work went

All on 22 December 2026, in UTC.

## Progress
- 19:01: the plan was approved. Volcanoes is first.
- 19:07: the scripts were saved in `scripts/`. Volcanoes started, and all six builders were working from 19:10.
- 19:14: the three plain volcano builders are being replaced, because their task text changed. The stopped ones don't count.
- 19:23: volcanoes is finished, all six presentations, without problems. Results in `results/volcanoes/`; read `NOTES.md` there too.
- After the run, how `scripts/features.py` reads the first row of tables without a fill was corrected.
- 19:17: the three new plain volcano builders started. The old ones are in `results/volcanoes/old_task_text_not_counted/`.
- 19:18: bread was started, at the same time as volcanoes.
- 19:28: jazz was started while bread was still running.
- 19:30: saving and sleep were started, at the same time as bread and jazz.
- 19:44: all five topics are finished, 30 of 30 presentations. The overall summary is `results/SUMMARY.md`.
- 19:29: bread is finished, all six presentations, without problems. Results in `results/bread/`; read `NOTES.md` there too.
- 19:38: jazz is finished, all six presentations, without problems. Results in `results/jazz/`; read `NOTES.md` there too.
- 19:40: sleep is finished, all six presentations, without problems. Results in `results/sleep/`; read `NOTES.md` there too.
- 19:41: saving is finished, all six presentations, without problems. Results in `results/saving/`; read `NOTES.md` there too.

## Decided
| Time | Decision |
| --- | --- |
| 18:04 | No more monitoring and no auditors. Judging only: three judges per presentation, then two out of three |
| 18:12 | How we plan: questions with alternatives, then the full process, then approval or changes, repeated until work starts |
| 18:20 | Study the defaults and whether the system prompt changes them. Five topics with nothing in common, same prompts as before. No style guidance for now |
| 18:20 | Judges only collect data. They never rate, rank or analyze |
| 18:20 | Three Opus 5.6 as judges. Can change later, because everything is kept |
| 18:20 | Judges have no access to anything else and run in clean containers of their own |
| 18:24 | No testing first |
| 18:41 | Twice as many presentations: each one also without the list of items. Six at a time, topic by topic |
| 18:41 | No person answers the judges' questions for now, perhaps later. Save all presentations and data |
| 18:47 | One set of numbers per presentation, not per slide. Simple questions only |
| 18:47 | Add the colors used in charts and tables. Leave the layout measures out |
| 18:49 to 18:53 | Six judge questions, all counts. Diagrams and icons are separate questions |
| 19:01 | Save everything in documents, then begin |
| 19:14 | Tell the plain builders about the internet too: "I don't have internet right now, so just do it without." Stop the three plain volcano builders and start new ones with this text |

## Dropped along the way
- Judge questions on: overall look, whether text is mostly lists or boxes, the first slide, the ending, color with a meaning, and what fills a slide. Reasons: too open, too vague, or not useful.
- Ratings, "which is better" comparisons, and scores.
- Ablations and a trial on the first series' presentations.

## Good to know when reading the results
- The plain task leaves out more than the list: also the audience, the installed tools and the photos. It was meant to be this short.
- The middle prompt tells the builder to look at the files, so it may use the photos more in the plain task for that reason alone. The script records whether a builder opened them.
- If one judge is missing, a number counts only when the other two agree. Otherwise it stays empty.

## Open
- Whether a person checks some of the judges' answers.
- Style guidance as a later series.
- Other judge models, or a comparison with another model.
