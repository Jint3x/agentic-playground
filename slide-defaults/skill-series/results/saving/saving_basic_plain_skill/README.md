# saving_basic_plain_skill

Topic saving, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 3 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 10 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 57.3 (middle 55, 29 to 124) |
| Words per title | 7.8 (middle 8, 5 to 10) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 54.4 (middle 52, 38 to 83) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 16 |
| Text alignment | titles left 100%; other text left 66%, center 32% |
| Most used colors, by area | #FFFFFF 63%, #EAF3EE 10%, #0F3D3A 10%, #1F7A5C 2%, #F2B632 2% |
| Accent colors | 2: teal #1F7A5C on 9 slides, yellow or amber #F2B632 on 8 slides |
| Light and dark backgrounds | dark 2, light 13 |
| Lowest contrast on a slide | 6.1 (middle 5.3, 4.6 to 12) |
| Photos | 3 on 3 slides |
| Charts | 5: line 2, column_clustered 2, column_stacked 1 |
| Colors in charts | #1F7A5C 5, #F2B632 2, #C04A36 2; on #FFFFFF 5 |
| Tables | 3 |
| Colors in tables | first row #0F3D3A 100%; other rows #FFFFFF 50%, #EAF3EE 50%; on #FFFFFF 3 |
| Shapes per slide | 3.5 (middle 1, 0 to 12) |
| Lines per slide | 0 (middle 0, 0 to 0) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 3.3 |
| Builder, dollars at API prices | 0.87 |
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
