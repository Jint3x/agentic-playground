# saving_basic_list_skill

Topic saving, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 9 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 2 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 3 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 13 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 60.1 (middle 57.5, 12 to 129) |
| Words per title | 5.6 (middle 6, 1 to 9) |
| Bullet points per slide | 0.9 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 75.7 (middle 81.5, 20 to 115) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 12 |
| Text alignment | titles left 100%; other text left 95%, center 5% |
| Most used colors, by area | #FFFFFF 54%, #0F4038 26%, #E9F3F0 11%, #E3A21A 1%, #A9D6C9 <1% |
| Accent colors | 2: yellow or amber #E3A21A on 12 slides, teal #14705F on 6 slides |
| Light and dark backgrounds | dark 5, light 13 |
| Lowest contrast on a slide | 5.4 (middle 5.3, 4.7 to 7.3) |
| Photos | 3 on 2 slides |
| Charts | 2: xy_scatter_lines_no_markers 1, column_stacked 1 |
| Colors in charts | #14705F 2, #E3A21A 2; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #0F4038 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 6.1 (middle 0, 0 to 35) |
| Lines per slide | 0.6 (middle 0, 0 to 6) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 6.6 |
| Builder, dollars at API prices | 1.55 |
| Judges, dollars at API prices | 0.60 |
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
