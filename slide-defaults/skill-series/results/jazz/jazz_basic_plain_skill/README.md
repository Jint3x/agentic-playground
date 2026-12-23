# jazz_basic_plain_skill

Topic jazz, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 4 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 32 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 1 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 3 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 8 |
| Text in boxes: number of slides without | 8 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 63.1 (middle 65.5, 25 to 89) |
| Words per title | 6.8 (middle 7, 3 to 9) |
| Bullet points per slide | 0.4 (middle 0, 0 to 3) |
| Words of speaker notes per slide | 66.4 (middle 69.5, 36 to 98) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 88%, center 12% |
| Most used colors, by area | #FFFFFF 50%, #E6F2F1 15%, #10262B 10%, #1C424A 10%, #17777A 1% |
| Accent colors | 2: teal #17777A on 16 slides, yellow or amber #E3A52E on 12 slides |
| Light and dark backgrounds | dark 3, light 13 |
| Lowest contrast on a slide | 7.3 (middle 6.1, 4.6 to 15.7) |
| Photos | 3 on 3 slides |
| Charts | 1: column_clustered 1 |
| Colors in charts | #17777A 1; on #FFFFFF 1 |
| Tables | 1 |
| Colors in tables | first row #1C424A 100%; other rows #E6F2F1 60%, #FFFFFF 40%; on #FFFFFF 1 |
| Shapes per slide | 7.2 (middle 5.5, 0 to 24) |
| Lines per slide | 0.1 (middle 0, 0 to 1) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 4.0 |
| Builder, dollars at API prices | 0.96 |
| Judges, dollars at API prices | 0.55 |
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
