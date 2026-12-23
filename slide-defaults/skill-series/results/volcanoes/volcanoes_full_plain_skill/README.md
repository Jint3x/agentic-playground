# volcanoes_full_plain_skill

Topic volcanoes, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 11 |
| Icons: total number of icons | 12 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 8 (8, 8, 7) |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 (1, 1, 2) |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 4 |
| Text in boxes: number of slides without | 11 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 71.3 (middle 75, 21 to 117) |
| Words per title | 5.3 (middle 5, 3 to 7) |
| Bullet points per slide | 0.5 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 51.5 (middle 51, 32 to 69) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 17 |
| Text alignment | titles left 100%; other text left 74%, center 23% |
| Most used colors, by area | #FFFFFF 59%, #1E1A1D 11%, #F1EFF0 9%, #D2401A 3%, #51464B 2% |
| Accent colors | 2: red or orange #D2401A on 14 slides, yellow or amber #F2A02C on 6 slides |
| Light and dark backgrounds | picture or gradient 1, light 13, dark 1 |
| Lowest contrast on a slide | 6.6 (middle 4.7, 1.9 to 17.2) |
| Photos | 3 on 3 slides |
| Charts | 2: column_clustered 1, bar_clustered 1 |
| Colors in charts | #D2401A 2; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #1E1A1D 100%; other rows #F1EFF0 60%, #FFFFFF 40%; on #FFFFFF 1 |
| Shapes per slide | 9.1 (middle 5, 0 to 29) |
| Lines per slide | 1.5 (middle 0, 0 to 5) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 4.0 |
| Builder, dollars at API prices | 1.15 |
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
