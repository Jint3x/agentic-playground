# jazz_basic_list_skill

Topic jazz, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 9 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 3 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 11 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 1 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 3 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 16 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 64.8 (middle 64, 10 to 130) |
| Words per title | 6.3 (middle 7, 1 to 10) |
| Bullet points per slide | 0.5 (middle 0, 0 to 10) |
| Words of speaker notes per slide | 105.7 (middle 108, 27 to 172) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 15 |
| Text alignment | titles left 100%; other text left 67%, center 32% |
| Most used colors, by area | #FFFFFF 54%, #0E3B40 23%, #E6F2F1 9%, #14262B 5%, #E0A526 <1% |
| Accent colors | 3: yellow or amber #E0A526 on 7 slides, red or orange #C4432F on 5 slides, teal #0F7C7A on 4 slides |
| Light and dark backgrounds | dark 5, light 14 |
| Lowest contrast on a slide | 6.1 (middle 6.3, 4.4 to 10.7) |
| Photos | 3 on 3 slides |
| Charts | 2: column_clustered 1, line_markers 1 |
| Colors in charts | #0F7C7A 2, #8A6414 1, #C4432F 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #0E3B40 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 4.8 (middle 4, 0 to 17) |
| Lines per slide | 0.9 (middle 0, 0 to 13) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 6.2 |
| Builder, dollars at API prices | 1.53 |
| Judges, dollars at API prices | 0.64 |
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
