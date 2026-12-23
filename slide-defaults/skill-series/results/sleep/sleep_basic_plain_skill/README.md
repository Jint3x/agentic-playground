# sleep_basic_plain_skill

Topic sleep, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 4 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 29 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 10 |
| Text in boxes: number of slides without | 7 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 17 |
| Words per slide | 78.1 (middle 79, 14 to 132) |
| Words per title | 5.9 (middle 6, 3 to 8) |
| Bullet points per slide | 0.4 (middle 0, 0 to 7) |
| Words of speaker notes per slide | 43.3 (middle 44, 17 to 80) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 84%, center 15% |
| Most used colors, by area | #FFFFFF 57%, #231B4B 13%, #F1EFF8 10%, #FCE9C8 4%, #3D2F7F 2% |
| Accent colors | 2: blue #3D2F7F on 15 slides, yellow or amber #F2A93B on 8 slides |
| Light and dark backgrounds | dark 2, light 15 |
| Lowest contrast on a slide | 9.9 (middle 9.6, 5.9 to 15.8) |
| Photos | 3 on 3 slides |
| Charts | 4: line 1, column_clustered 1, column_stacked 1, bar_stacked 1 |
| Colors in charts | #3D2F7F 3, #F2A93B 2, #7A6BC4 2, #BDB3E6 2, #5C5875 1, #FFFFFF 1; on #FFFFFF 4 |
| Tables | 1 |
| Colors in tables | first row #231B4B 100%; other rows #FFFFFF 80%, #BDB3E6 5%, #7A6BC4 5%; on #FFFFFF 1 |
| Shapes per slide | 4.4 (middle 4, 0 to 14) |
| Lines per slide | 0 (middle 0, 0 to 0) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 5.3 |
| Builder, dollars at API prices | 1.27 |
| Judges, dollars at API prices | 0.59 |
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
