# volcanoes_full_list_skill

Topic volcanoes, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 5 |
| Titles: ask a question ("Why do leaves fall?") | 3 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 7 |
| Icons: total number of icons | 8 |
| Pictures: beside the text | 9 |
| Pictures: above the text | 4 |
| Pictures: below the text | 1 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 3 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 16 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 54.9 (middle 52, 16 to 138) |
| Words per title | 6.1 (middle 6, 1 to 9) |
| Bullet points per slide | 0.8 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 75.4 (middle 83, 32 to 123) |
| Title font and size | Calibri, 34 |
| Body font and size | Calibri, 18 |
| Different fonts | 1 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 91%, center 7% |
| Most used colors, by area | #FFFFFF 51%, #2A2023 20%, #F3F0EE 6%, #433B3D 4%, #C9400F 2% |
| Accent colors | 2: red or orange #C9400F on 11 slides, yellow or amber #F2A33A on 11 slides |
| Light and dark backgrounds | dark 6, light 13 |
| Lowest contrast on a slide | 5.9 (middle 5.7, 2.9 to 8.8) |
| Photos | 3 on 2 slides |
| Charts | 2: line_markers 1, bar_clustered 1 |
| Colors in charts | #C9400F 2, #6F6366 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #2A2023 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 6.9 (middle 8, 0 to 20) |
| Lines per slide | 1.1 (middle 0, 0 to 7) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 7.4 |
| Builder, dollars at API prices | 2.05 |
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
