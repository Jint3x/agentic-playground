# jazz_full_plain_skill

Topic jazz, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 15 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 5 |
| Icons: total number of icons | 9 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 4 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 11 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 64.1 (middle 69, 24 to 79) |
| Words per title | 6.2 (middle 6.5, 3 to 8) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 49.9 (middle 51.5, 32 to 65) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 78%, center 22% |
| Most used colors, by area | #FFFFFF 57%, #0D3B40 21%, #E3F1F1 8%, #1B2426 2%, #1F8A8C 1% |
| Accent colors | 2: yellow or amber #D9A22B on 11 slides, teal #1F8A8C on 8 slides |
| Light and dark backgrounds | dark 3, light 13 |
| Lowest contrast on a slide | 6.5 (middle 5.7, 4.1 to 12.2) |
| Photos | 3 on 3 slides |
| Charts | 1: column_clustered 1 |
| Colors in charts | #1F8A8C 1; on #FFFFFF 1 |
| Tables | 1 |
| Colors in tables | first row #0D3B40 100%; other rows #E3F1F1 60%, #FFFFFF 40%; on #FFFFFF 1 |
| Shapes per slide | 7.2 (middle 5.5, 0 to 25) |
| Lines per slide | 0.2 (middle 0, 0 to 3) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 3.4 |
| Builder, dollars at API prices | 0.97 |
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
