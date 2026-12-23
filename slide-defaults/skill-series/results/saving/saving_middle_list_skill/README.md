# saving_middle_list_skill

Topic saving, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 8 |
| Titles: name a topic ("Types of trees") | 6 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 4 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 9 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 0 |
| Pictures: below the text | 2 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 4 (4, 7, 4) |
| Text in boxes: number of slides without | 14 (14, 11, 14) |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 57.1 (middle 62, 10 to 103) |
| Words per title | 5.6 (middle 6, 1 to 9) |
| Bullet points per slide | 0.4 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 73.2 (middle 75.5, 19 to 106) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 16 |
| Text alignment | titles left 100%; other text left 83%, center 17% |
| Most used colors, by area | #FFFFFF 56%, #0F3D3E 23%, #E7F1EF 11%, #E9A56B 2%, #1D2B2B <1% |
| Accent colors | 1: red or orange #E9A56B on 11 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 4.8 (middle 5.3, 1 to 6.1) |
| Photos | 3 on 2 slides |
| Charts | 2: line 1, column_stacked 1 |
| Colors in charts | #2A7F78 2, #A85420 2; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #0F3D3E 100%; other rows #FFFFFF 75%, #E7F1EF 25%; on #FFFFFF 1 |
| Shapes per slide | 1.5 (middle 0, 0 to 9) |
| Lines per slide | 0.3 (middle 0, 0 to 5) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.8 |
| Builder, dollars at API prices | 1.72 |
| Judges, dollars at API prices | 0.64 |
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
