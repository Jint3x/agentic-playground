# bread_basic_list_skill

Topic bread, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 3 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 4 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 66.6 (middle 72, 12 to 117) |
| Words per title | 6.1 (middle 6, 1 to 10) |
| Bullet points per slide | 0.9 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 53.4 (middle 59, 13 to 82) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 80%, center 18% |
| Most used colors, by area | #FFFFFF 63%, #B04F1A 11%, #3A2016 9%, #F5EEE7 4%, #E3A33B 2% |
| Accent colors | 3: red or orange #B04F1A on 9 slides, yellow or amber #E3A33B on 5 slides, blue #2C5A8A on 4 slides |
| Light and dark backgrounds | dark 4, light 15 |
| Lowest contrast on a slide | 6 (middle 6.4, 4.6 to 8.8) |
| Photos | 2 on 2 slides |
| Charts | 2: bar_clustered 1, doughnut 1 |
| Colors in charts | #B04F1A 2, #D8C2AE 1, #E3A33B 1, #2C5A8A 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #3A2016 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 2.3 (middle 0, 0 to 15) |
| Lines per slide | 0.4 (middle 0, 0 to 6) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 5.6 |
| Builder, dollars at API prices | 1.38 |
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
