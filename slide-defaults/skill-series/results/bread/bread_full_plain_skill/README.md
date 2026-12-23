# bread_full_plain_skill

Topic bread, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 14 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 6 (6, 6, 5) |
| Icons: total number of icons | 7 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 3 (3, 2, 3) |
| Pictures: below the text | 0 (1, 0, 0) |
| Pictures: somewhere else | 3 (3, 5, 3) |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 60.9 (middle 66, 20 to 83) |
| Words per title | 7.3 (middle 7, 4 to 11) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 31.2 (middle 30, 23 to 42) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 10 |
| Text alignment | titles left 100%; other text left 94%, center 6% |
| Most used colors, by area | #FFFFFF 69%, #4A2511 8%, #F4E9D8 3%, #E9B44C 2%, #C8791B 1% |
| Accent colors | 2: red or orange #8A4513 on 10 slides, yellow or amber #C8791B on 10 slides |
| Light and dark backgrounds | picture or gradient 1, light 13, dark 1 |
| Lowest contrast on a slide | 6.9 (middle 7.1, 3.4 to 13.4) |
| Photos | 1 on 1 slides |
| Charts | 3: doughnut 1, column_clustered 1, bar_stacked 1 |
| Colors in charts | #C8791B 2, #E9B44C 1, #7D8433 1, #8A4513 1, #F4E9D8 1; on #FFFFFF 3 |
| Tables | 2 |
| Colors in tables | first row #4A2511 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 2.9 (middle 4, 0 to 6) |
| Lines per slide | 1.1 (middle 0, 0 to 4) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 3.4 |
| Builder, dollars at API prices | 1.01 |
| Judges, dollars at API prices | 0.53 |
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
