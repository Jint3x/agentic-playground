# volcanoes_middle_list_skill

Topic volcanoes, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 6 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 6 |
| Icons: total number of icons | 7 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 4 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 60 (middle 58.5, 13 to 107) |
| Words per title | 5.4 (middle 6, 1 to 8) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 73.8 (middle 75, 20 to 134) |
| Title font and size | Cambria, 34 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 16 |
| Text alignment | titles left 100%; other text left 97%, right 3% |
| Most used colors, by area | #FFFFFF 55%, #241D1F 22%, #F0EEED 8%, #43353A 4%, #C23A1C 2% |
| Accent colors | 2: red or orange #C23A1C on 14 slides, yellow or amber #F2C14E on 5 slides |
| Light and dark backgrounds | dark 5, light 13 |
| Lowest contrast on a slide | 6.4 (middle 4.9, 3.4 to 14.3) |
| Photos | 3 on 2 slides |
| Charts | 2: line_markers 1, bar_clustered 1 |
| Colors in charts | #C23A1C 2, #7D6D68 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #43353A 100%; other rows #F0EEED 67%, #FFFFFF 33%; on #FFFFFF 1 |
| Shapes per slide | 3.5 (middle 0, 0 to 14) |
| Lines per slide | 1 (middle 0, 0 to 6) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 7.7 |
| Builder, dollars at API prices | 1.95 |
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
