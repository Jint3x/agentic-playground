# jazz_middle_plain_skill

Topic jazz, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 18 |
| Pictures: beside the text | 7 (7, 6, 7) |
| Pictures: above the text | 1 (1, 2, 1) |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 8 |
| Text in boxes: number of slides without | 8 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 66.4 (middle 70, 20 to 95) |
| Words per title | 6.1 (middle 6, 3 to 8) |
| Bullet points per slide | 0.4 (middle 0, 0 to 6) |
| Words of speaker notes per slide | 70.9 (middle 73, 40 to 101) |
| Title font and size | Cambria, 38 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 15 |
| Text alignment | titles left 100%; other text left 85%, center 15% |
| Most used colors, by area | #FFFFFF 47%, #0C3538 21%, #E3F1F0 12%, #1D1A18 2%, #0F7B7A 1% |
| Accent colors | 3: teal #0F7B7A on 12 slides, yellow or amber #E0A526 on 10 slides, red or orange #A8324A on 5 slides |
| Light and dark backgrounds | dark 4, light 12 |
| Lowest contrast on a slide | 7.2 (middle 5.6, 4.4 to 13.3) |
| Photos | 4 on 4 slides |
| Charts | 1: column_clustered 1 |
| Colors in charts | #0F7B7A 1; on #FFFFFF 1 |
| Tables | 1 |
| Colors in tables | first row #0C3538 100%; other rows #E3F1F0 50%, #FFFFFF 50%; on #FFFFFF 1 |
| Shapes per slide | 7.4 (middle 6.5, 0 to 17) |
| Lines per slide | 0.1 (middle 0, 0 to 1) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 4.5 |
| Builder, dollars at API prices | 1.09 |
| Judges, dollars at API prices | 0.54 |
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
