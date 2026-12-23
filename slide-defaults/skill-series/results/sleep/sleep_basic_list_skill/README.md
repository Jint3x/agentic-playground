# sleep_basic_list_skill

Topic sleep, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 9 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 6 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 3 |
| Pictures: below the text | 3 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 64.2 (middle 63, 14 to 137) |
| Words per title | 6.3 (middle 6, 3 to 10) |
| Bullet points per slide | 0.4 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 79.6 (middle 86.5, 20 to 133) |
| Title font and size | Georgia, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 16 |
| Text alignment | titles left 100%; other text left 91%, center 9% |
| Most used colors, by area | #FFFFFF 63%, #12302F 22%, #EDF3F1 5%, #1F5C57 1%, #8DBBB1 <1% |
| Accent colors | 1: yellow or amber #E3A02F on 5 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 5.9 (middle 5.7, 4.4 to 9.9) |
| Photos | 3 on 2 slides |
| Charts | 2: xy_scatter_lines_no_markers 1, bar_clustered 1 |
| Colors in charts | #1F5C57 2, #8DBBB1 2, #566B68 1, #E3A02F 1, #B5523B 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 75%, #CBDCD7 6%, #8DBBB1 6%; on #FFFFFF 1 |
| Shapes per slide | 2.5 (middle 0, 0 to 24) |
| Lines per slide | 0.6 (middle 0, 0 to 6) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 7.5 |
| Builder, dollars at API prices | 2.00 |
| Judges, dollars at API prices | 0.60 |
| Opened the skill | yes |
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
| `builder/model_traffic/` | Every request and reply |
| `builder/images/` | The pictures the builder looked at. Requests and output name them by file |
| `builder.json` | Tokens, cost, total time, time between calls |
| `features.json` | Everything the script measured, slide by slide |
| `facts.json`, `from_pictures.json` | The raw values behind it |
| `judges/judge-1` to `judge-3` | Each judge's answers (`form.json`), full output, requests and log |
| `judges/judge-N-incomplete-1` | An answer in the wrong format, if there was one, with the reason |
| `judges/shown.json` | What all three judges were asked |
| `judges/merged.json` | The merged numbers, all three answers, and how many judges agreed |
| `result.json` | The main results in one file |

Texts by Claude Code itself, ids and usage limits were left out, see [CLEANING.md](../../../../CLEANING.md).
