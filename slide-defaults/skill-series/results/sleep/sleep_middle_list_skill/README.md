# sleep_middle_list_skill

Topic sleep, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 4 |
| Icons: total number of icons | 9 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 0 |
| Pictures: below the text | 3 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 8 |
| Text in boxes: number of slides without | 10 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 73.3 (middle 72.5, 15 to 220) |
| Words per title | 5.5 (middle 6, 1 to 8) |
| Bullet points per slide | 0.6 (middle 0, 0 to 11) |
| Words of speaker notes per slide | 72.8 (middle 79.5, 27 to 118) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 83%, center 14% |
| Most used colors, by area | #FFFFFF 55%, #0E2E33 25%, #E9F1F0 9%, #EDA63A <1%, #1D6B69 <1% |
| Accent colors | 3: yellow or amber #EDA63A on 9 slides, teal #1D6B69 on 5 slides, red or orange #A94A27 on 4 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 5.9 (middle 5.8, 5 to 7.5) |
| Photos | 2 on 2 slides |
| Charts | 2: line_markers 1, column_clustered 1 |
| Colors in charts | #EDA63A 2, #1D6B69 2; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #0E2E33 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 4 (middle 2, 0 to 24) |
| Lines per slide | 0.9 (middle 0, 0 to 6) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.4 |
| Builder, dollars at API prices | 1.45 |
| Judges, dollars at API prices | 0.62 |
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
