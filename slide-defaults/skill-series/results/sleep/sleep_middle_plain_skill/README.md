# sleep_middle_plain_skill

Topic sleep, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 (13, 13, 12) |
| Titles: name a topic ("Types of trees") | 4 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 (0, 0, 1) |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 15 |
| Pictures: beside the text | 6 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 6 |
| Text in boxes: number of slides without | 11 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 17 |
| Words per slide | 73.6 (middle 77, 15 to 120) |
| Words per title | 5.7 (middle 6, 3 to 9) |
| Bullet points per slide | 0.9 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 46.4 (middle 49, 24 to 61) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 86%, center 14% |
| Most used colors, by area | #FFFFFF 68%, #2B2150 12%, #F1EEF8 6%, #5B4A9C 2%, #F0A93B 1% |
| Accent colors | 3: blue #5B4A9C on 13 slides, yellow or amber #F0A93B on 5 slides, teal #2F6B5E on 4 slides |
| Light and dark backgrounds | dark 2, light 15 |
| Lowest contrast on a slide | 8.2 (middle 6.3, 6.2 to 14.6) |
| Photos | 6 on 4 slides |
| Charts | 5: line 2, column_clustered 1, doughnut 1, bar_stacked 1 |
| Colors in charts | #5B4A9C 5, #F0A93B 3, #2B2150 1, #9A8BCB 1; on #FFFFFF 5 |
| Tables | 2 |
| Colors in tables | first row left to the table style 100%; other rows #FFFFFF 85%, #9A8BCB 4%, #5B4A9C 4%; on #FFFFFF 2 |
| Shapes per slide | 2.4 (middle 1, 0 to 8) |
| Lines per slide | 0 (middle 0, 0 to 0) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 4.8 |
| Builder, dollars at API prices | 1.14 |
| Judges, dollars at API prices | 0.57 |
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
