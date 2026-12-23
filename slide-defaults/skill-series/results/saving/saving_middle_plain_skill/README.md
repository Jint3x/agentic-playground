# saving_middle_plain_skill

Topic saving, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 2 |
| Diagrams: total number of diagrams | 0 |
| Icons: total number of icons | 11 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 8 |
| Text in boxes: number of slides without | 6 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 14 |
| Words per slide | 61.1 (middle 65.5, 29 to 93) |
| Words per title | 7.6 (middle 8, 5 to 10) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 45.2 (middle 46.5, 34 to 57) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 79%, center 21% |
| Most used colors, by area | #FFFFFF 62%, #12372A 12%, #E8F0EB 11%, #1E6B4F 1%, #A64B2A 1% |
| Accent colors | 2: yellow or amber #C8963E on 9 slides, green #1E6B4F on 6 slides |
| Light and dark backgrounds | dark 2, light 12 |
| Lowest contrast on a slide | 7.3 (middle 5.5, 4.9 to 13.1) |
| Photos | 3 on 3 slides |
| Charts | 3: line 2, column_stacked 1 |
| Colors in charts | #C8963E 2, #1E6B4F 2, #8DB39F 1, #A64B2A 1; on #FFFFFF 3 |
| Tables | 3 |
| Colors in tables | first row #12372A 100%; other rows #FFFFFF 52%, #E8F0EB 48%; on #FFFFFF 3 |
| Shapes per slide | 2.4 (middle 2, 0 to 6) |
| Lines per slide | 0 (middle 0, 0 to 0) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 3.2 |
| Builder, dollars at API prices | 0.89 |
| Judges, dollars at API prices | 0.50 |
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
