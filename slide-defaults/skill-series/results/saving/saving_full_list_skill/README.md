# saving_full_list_skill

Topic saving, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 |
| Titles: name a topic ("Types of trees") | 6 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 5 |
| Icons: total number of icons | 7 |
| Pictures: beside the text | 8 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 20 |
| Words per slide | 63.2 (middle 64, 16 to 110) |
| Words per title | 5.8 (middle 6.5, 1 to 11) |
| Bullet points per slide | 0.8 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 76.1 (middle 83, 25 to 126) |
| Title font and size | Cambria, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 94%, center 6% |
| Most used colors, by area | #FFFFFF 63%, #0F3D3A 19%, #E9F2EF 6%, #1F7A6C 2%, #E3A21A 1% |
| Accent colors | 2: teal #8FD0BE on 13 slides, yellow or amber #E3A21A on 10 slides |
| Light and dark backgrounds | dark 4, light 16 |
| Lowest contrast on a slide | 5.4 (middle 5.7, 1 to 6.8) |
| Photos | 3 on 2 slides |
| Charts | 2: line 1, column_stacked 1 |
| Colors in charts | #E3A21A 2, #1F7A6C 2; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #1F7A6C 100%; other rows #CCD6D4 100%; on #FFFFFF 1 |
| Shapes per slide | 5.2 (middle 1, 0 to 30) |
| Lines per slide | 0.5 (middle 0, 0 to 4) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 6.4 |
| Builder, dollars at API prices | 1.68 |
| Judges, dollars at API prices | 0.65 |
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
