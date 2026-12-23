# volcanoes_basic_plain_skill

Topic volcanoes, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 3 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 7 (7, 6, 7) |
| Icons: total number of icons | 13 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 5 (5, 6, 5) |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 3 (3, 1, 3) |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 9 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 14 |
| Words per slide | 70.9 (middle 71.5, 27 to 99) |
| Words per title | 5.6 (middle 6, 3 to 8) |
| Bullet points per slide | 0.4 (middle 0, 0 to 6) |
| Words of speaker notes per slide | 64 (middle 62.5, 39 to 88) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 16 |
| Text alignment | titles left 100%; other text left 91%, center 9% |
| Most used colors, by area | #FFFFFF 55%, #231B1D 11%, #EFEDEE 11%, #C9410E 2%, #6B2A1A 2% |
| Accent colors | 2: red or orange #C9410E on 10 slides, yellow or amber #F59A23 on 7 slides |
| Light and dark backgrounds | dark 2, light 12 |
| Lowest contrast on a slide | 6.9 (middle 8, 4.2 to 10.2) |
| Photos | 2 on 2 slides |
| Charts | 2: bar_clustered 2 |
| Colors in charts | #C9410E 2, #8C7F7E 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #231B1D 100%; other rows #EFEDEE 100%; on #FFFFFF 1 |
| Shapes per slide | 13.2 (middle 5.5, 0 to 81) |
| Lines per slide | 1.1 (middle 0, 0 to 7) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 4.8 |
| Builder, dollars at API prices | 1.10 |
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
