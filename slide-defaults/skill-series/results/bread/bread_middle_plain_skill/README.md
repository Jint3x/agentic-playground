# bread_middle_plain_skill

Topic bread, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 |
| Titles: name a topic ("Types of trees") | 3 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 7 |
| Icons: total number of icons | 13 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 2 (2, 3, 2) |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 4 (4, 3, 4) |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 8 |
| Text in boxes: number of slides without | 8 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 71.6 (middle 78.5, 12 to 102) |
| Words per title | 7.1 (middle 7, 4 to 9) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 41.4 (middle 43.5, 22 to 55) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 90%, center 9% |
| Most used colors, by area | #FFFFFF 60%, #5A2E1A 14%, #F5EDE3 10%, #EBBB4B 2%, #B05E10 <1% |
| Accent colors | 2: yellow or amber #EBBB4B on 10 slides, red or orange #B05E10 on 9 slides |
| Light and dark backgrounds | dark 2, light 14 |
| Lowest contrast on a slide | 7.7 (middle 6.4, 4.7 to 11.4) |
| Photos | 2 on 2 slides |
| Charts | 2: doughnut 1, bar_stacked 1 |
| Colors in charts | #EBBB4B 2, #8F2F1D 1, #B05E10 1, #DCC6AC 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #5A2E1A 100%; other rows #FFFFFF 90%, #F5EDE3 10%; on #FFFFFF 2 |
| Shapes per slide | 10.9 (middle 5, 0 to 75) |
| Lines per slide | 5.2 (middle 0, 0 to 60) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 4.5 |
| Builder, dollars at API prices | 1.07 |
| Judges, dollars at API prices | 0.56 |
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
