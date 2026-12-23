# saving_full_plain_skill

Topic saving, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 3 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 10 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 (1, 0, 0) |
| Pictures: somewhere else | 1 (0, 1, 1) |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 10 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 64.5 (middle 61, 22 to 100) |
| Words per title | 6.7 (middle 6, 5 to 9) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 48.4 (middle 49, 34 to 73) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 17 |
| Text alignment | titles left 100%; other text left 78%, center 22% |
| Most used colors, by area | #FFFFFF 65%, #12403A 12%, #EAF2EE 8%, #E5AC2E 3%, #1F6F5C <1% |
| Accent colors | 2: teal #1F6F5C on 10 slides, yellow or amber #E5AC2E on 8 slides |
| Light and dark backgrounds | dark 2, light 13 |
| Lowest contrast on a slide | 5.8 (middle 6, 5.3 to 6.2) |
| Photos | 3 on 3 slides |
| Charts | 5: line_markers 2, column_clustered 2, column_stacked 1 |
| Colors in charts | #1F6F5C 4, #E5AC2E 2, #B4502F 2, #9CC4B4 1; on #FFFFFF 5 |
| Tables | 2 |
| Colors in tables | first row #12403A 100%; other rows #FFFFFF 78%, #F6DC9A 11%, #EAF2EE 11%; on #FFFFFF 2 |
| Shapes per slide | 2.3 (middle 2, 0 to 6) |
| Lines per slide | 0.1 (middle 0, 0 to 1) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 3.4 |
| Builder, dollars at API prices | 0.92 |
| Judges, dollars at API prices | 0.51 |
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
