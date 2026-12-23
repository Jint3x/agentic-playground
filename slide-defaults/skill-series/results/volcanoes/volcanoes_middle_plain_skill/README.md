# volcanoes_middle_plain_skill

Topic volcanoes, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 5 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 6 (7, 6, 6) |
| Icons: total number of icons | 25 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 7 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 (2, 1, 1) |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 6 |
| Text in boxes: number of slides without | 10 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 68.6 (middle 70, 21 to 96) |
| Words per title | 5.5 (middle 6, 3 to 8) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 48.8 (middle 45, 29 to 74) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 99%, right <1% |
| Most used colors, by area | #FFFFFF 62%, #1E1719 8%, #F2F0F1 7%, #CF3C14 5%, #6B5F63 1% |
| Accent colors | 2: red or orange #CF3C14 on 14 slides, yellow or amber #F2A03D on 5 slides |
| Light and dark backgrounds | picture or gradient 1, light 14, dark 1 |
| Lowest contrast on a slide | 8.5 (middle 8.5, 4.9 to 15.2) |
| Photos | 3 on 3 slides |
| Charts | 2: column_clustered 2 |
| Colors in charts | #CF3C14 2; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #1E1719 67%, left to the table style 17%, #CF3C14 17%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 9.8 (middle 6, 0 to 36) |
| Lines per slide | 1 (middle 0, 0 to 7) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 5.5 |
| Builder, dollars at API prices | 1.34 |
| Judges, dollars at API prices | 0.58 |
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
