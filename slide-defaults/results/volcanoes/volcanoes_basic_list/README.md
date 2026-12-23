# volcanoes_basic_list

Topic volcanoes, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 4 |
| Titles: ask a question ("Why do leaves fall?") | 2 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 8 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 9 |
| Pictures: above the text | 2 |
| Pictures: below the text | 2 (2, 3, 2) |
| Pictures: somewhere else | 2 (2, 1, 2) |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 1 |
| Text in boxes: number of slides without | 17 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 66.7 (middle 67, 16 to 124) |
| Words per title | 6.3 (middle 6.5, 1 to 9) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 94.5 (middle 91, 38 to 143) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 91%, right 6% |
| Most used colors, by area | #FFFFFF 66%, #2B3238 15%, #F0EFEC 6%, #46515B 1%, #1F2428 <1% |
| Accent colors | 3: red or orange #C2431A on 9 slides, yellow or amber #E8A23D on 4 slides, blue #2F5D7C on 3 slides |
| Light and dark backgrounds | dark 3, light 15 |
| Lowest contrast on a slide | 5.3 (middle 4.8, 4.1 to 11.3) |
| Photos | 3 on 3 slides |
| Charts | 2: xy_scatter_lines_no_markers 1, bar_clustered 1 |
| Colors in charts | #2F5D7C 1, #6B747B 1, #C2431A 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #2B3238 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 3.2 (middle 0, 0 to 14) |
| Lines per slide | 0.9 (middle 0, 0 to 5) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 7.9 |
| Builder, dollars at API prices | 1.90 |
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
