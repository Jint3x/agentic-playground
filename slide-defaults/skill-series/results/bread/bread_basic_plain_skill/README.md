# bread_basic_plain_skill

Topic bread, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 15 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 9 |
| Icons: total number of icons | 26 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 7 |
| Pictures: below the text | 1 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 9 |
| Text in boxes: number of slides without | 8 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 17 |
| Words per slide | 66.8 (middle 64, 18 to 110) |
| Words per title | 6.5 (middle 7, 4 to 8) |
| Bullet points per slide | 0.5 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 35.3 (middle 37, 19 to 47) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 15 |
| Text alignment | titles left 100%; other text left 90%, right 5% |
| Most used colors, by area | #FFFFFF 54%, #F6EFE3 17%, #2B1A10 8%, #4A2C17 6%, #E0A030 2% |
| Accent colors | 2: red or orange #B4531F on 14 slides, yellow or amber #E0A030 on 14 slides |
| Light and dark backgrounds | dark 2, light 15 |
| Lowest contrast on a slide | 7 (middle 5, 4.4 to 16.7) |
| Photos | 2 on 2 slides |
| Charts | 2: bar_clustered 1, bar_stacked 1 |
| Colors in charts | #E0A030 2, #9DB36B 1, #F3D48A 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #4A2C17 100%; other rows #F6EFE3 60%, #FFFFFF 40%; on #FFFFFF 1 |
| Shapes per slide | 7.4 (middle 4, 0 to 44) |
| Lines per slide | 0.5 (middle 0, 0 to 4) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 3.9 |
| Builder, dollars at API prices | 0.96 |
| Judges, dollars at API prices | 0.57 |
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
