# saving_basic_list

Topic saving, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 2 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 3 |
| Pictures: beside the text | 5 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 62.3 (middle 56, 16 to 113) |
| Words per title | 6.9 (middle 8, 1 to 11) |
| Bullet points per slide | 0.4 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 74.3 (middle 73, 27 to 117) |
| Title font and size | Cambria, 28 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 16 |
| Text alignment | titles left 100%; other text left 96%, right 4% |
| Most used colors, by area | #FFFFFF 59%, #14305A 19%, #E2A324 7%, #EEF3F9 6%, #2B62A8 1% |
| Accent colors | 2: blue #2B62A8 on 8 slides, yellow or amber #E2A324 on 8 slides |
| Light and dark backgrounds | dark 3, light 16 |
| Lowest contrast on a slide | 5.9 (middle 5.9, 1 to 11.8) |
| Photos | 3 on 2 slides |
| Charts | 2: xy_scatter_lines_no_markers 1, column_stacked 1 |
| Colors in charts | #E2A324 2, #2B62A8 2; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #14305A 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 1.4 (middle 0, 0 to 9) |
| Lines per slide | 0.4 (middle 0, 0 to 3) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 7.6 |
| Builder, dollars at API prices | 1.51 |
| Judges, dollars at API prices | 0.63 |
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
