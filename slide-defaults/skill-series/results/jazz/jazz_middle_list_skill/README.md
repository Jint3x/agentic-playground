# jazz_middle_list_skill

Topic jazz, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 4 |
| Titles: name a topic ("Types of trees") | 14 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 11 |
| Pictures: beside the text | 6 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 6 |
| Text in boxes: number of slides without | 12 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 65.6 (middle 64, 15 to 144) |
| Words per title | 5.3 (middle 5, 3 to 8) |
| Bullet points per slide | 0.6 (middle 0, 0 to 10) |
| Words of speaker notes per slide | 70.7 (middle 75.5, 18 to 107) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 90%, center 9% |
| Most used colors, by area | #FFFFFF 49%, #0F4448 18%, #EDF4F3 11%, #E0A030 6%, #1D1C1F 4% |
| Accent colors | 2: yellow or amber #E0A030 on 7 slides, red or orange #B5402F on 6 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 6 (middle 5.5, 4.8 to 10.8) |
| Photos | 3 on 2 slides |
| Charts | 2: line_markers 1, column_clustered 1 |
| Colors in charts | #0F6B6B 2, #E0A030 1, #5E8F8C 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #0F6B6B 100%; other rows #E7EAEA 100%; on #FFFFFF 1 |
| Shapes per slide | 1.3 (middle 0, 0 to 10) |
| Lines per slide | 0.7 (middle 0, 0 to 7) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.5 |
| Builder, dollars at API prices | 1.56 |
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
