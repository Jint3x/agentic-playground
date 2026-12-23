# saving_middle_plain

Topic saving, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 1 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 1 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 13 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 13 |
| Words per slide | 70.1 (middle 73, 30 to 103) |
| Words per title | 7.4 (middle 7, 5 to 9) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 53.2 (middle 50, 36 to 76) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 9 |
| Text alignment | titles left 100%; other text left 83%, center 17% |
| Most used colors, by area | #FFFFFF 80%, #33475F 2%, #26734F 2%, #1B2A41 1%, #A6483C 1% |
| Accent colors | 1: green #26734F on 3 slides |
| Light and dark backgrounds | light 13 |
| Lowest contrast on a slide | 9 (middle 9.5, 5.4 to 14.4) |
| Photos | 3 on 3 slides |
| Charts | 4: xy_scatter_lines_no_markers 1, column_clustered 2, column_stacked 1 |
| Colors in charts | #26734F 4, #7E93A8 1, #4F6D8F 1, #A6483C 1; on #FFFFFF 4 |
| Tables | 3 |
| Colors in tables | first row #33475F 100%; other rows #FFFFFF 100%; on #FFFFFF 3 |
| Shapes per slide | 0.2 (middle 0, 0 to 3) |
| Lines per slide | 0.3 (middle 0, 0 to 4) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 3.6 |
| Builder, dollars at API prices | 0.85 |
| Judges, dollars at API prices | 0.43 |
| Opened the photo folder | yes |

No problems.

## Files

| File | What |
| --- | --- |
| `presentation.pptx` | The presentation |
| `slides/`, `sheet.png` | A picture of every slide, and all of them on one page |
| `settings.json` | Topic, task, system prompt, model, effort and photos |
| `builder/steps.txt` | Every step of the builder, one per line |
| `builder/events.jsonl` | The same in full |
| `builder/first_request.json` | The first request to the model |
| `builder/model_traffic/` | Every request and reply, in order |
| `builder/claude_output.jsonl` | What Claude Code printed while it worked |
| `builder/images/` | The pictures the builder looked at. Requests and output name them by file |
| `builder.json` | Tokens, cost, total time, time between calls |
| `features.json` | Everything the script measured, slide by slide |
| `facts.json`, `from_pictures.json` | The raw values behind it |
| `judges/judge-1` to `judge-3` | Each judge's answers (`form.json`), full output, requests and log |
| `judges/images/` | Slides that Claude Code sent to the judges as JPEG because of their size. All others were sent exactly as in `slides/` |
| `judges/shown.json` | What all three judges were asked |
| `judges/merged.json` | The merged numbers, all three answers, and how many judges agreed |
| `result.json` | The main results in one file |

Texts by Claude Code itself, ids and usage limits were left out, see [CLEANING.md](../../../CLEANING.md).
