# sleep_basic_plain

Topic sleep, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 3 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 7 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 14 |
| Words per slide | 79.1 (middle 79.5, 15 to 140) |
| Words per title | 8.4 (middle 9, 3 to 13) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 73.9 (middle 82, 21 to 100) |
| Title font and size | Calibri, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 1 |
| Different text sizes | 9 |
| Text alignment | titles left 100%; other text left 98%, center 2% |
| Most used colors, by area | #FFFFFF 80%, #23453F 5%, #E8EDEB 2%, #B9C4C1 <1%, #1D2A28 <1% |
| Accent colors | 1: red or orange #A8382F on 3 slides |
| Light and dark backgrounds | dark 1, light 13 |
| Lowest contrast on a slide | 7.8 (middle 6.4, 5.5 to 10.5) |
| Photos | 3 on 3 slides |
| Charts | 4: xy_scatter_lines_no_markers 1, column_clustered 1, xy_scatter 1, bar_stacked 1 |
| Colors in charts | #A8382F 4, #B9C4C1 3, #34587F 2, #C98A3C 1, #5F6B68 1, #23453F 1; on #FFFFFF 4 |
| Tables | 2 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 1.1 (middle 0, 0 to 8) |
| Lines per slide | 0.9 (middle 0, 0 to 6) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 5.8 |
| Builder, dollars at API prices | 1.45 |
| Judges, dollars at API prices | 0.47 |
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
