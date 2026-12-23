# sleep_full_list

Topic sleep, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 8 |
| Pictures: beside the text | 1 |
| Pictures: above the text | 2 |
| Pictures: below the text | 2 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 66 (middle 61, 15 to 137) |
| Words per title | 6.9 (middle 7, 3 to 11) |
| Bullet points per slide | 0.6 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 90.6 (middle 91, 32 to 162) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 91%, center 8% |
| Most used colors, by area | #FFFFFF 59%, #1E2456 23%, #EFF1F9 6%, #35429B 1%, #A9BAEA 1% |
| Accent colors | 2: blue #35429B on 12 slides, yellow or amber #F2A65A on 7 slides |
| Light and dark backgrounds | dark 5, light 14 |
| Lowest contrast on a slide | 6.3 (middle 6.1, 4.8 to 7.6) |
| Photos | 3 on 2 slides |
| Charts | 2: column_stacked 1, xy_scatter_lines_no_markers 1 |
| Colors in charts | #F2A65A 2, #35429B 2, #A9BAEA 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 82%, #35429B 10%, #A9BAEA 5%; on #FFFFFF 2 |
| Shapes per slide | 3.3 (middle 0, 0 to 24) |
| Lines per slide | 0.7 (middle 0, 0 to 7) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 7.5 |
| Builder, dollars at API prices | 1.96 |
| Judges, dollars at API prices | 0.62 |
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
