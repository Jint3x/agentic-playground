# bread_middle_list_skill

Topic bread, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 6 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 8 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 13 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 76.6 (middle 74, 10 to 134) |
| Words per title | 6.6 (middle 7, 1 to 10) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 81.2 (middle 82.5, 40 to 112) |
| Title font and size | Cambria, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 17 |
| Text alignment | titles left 100%; other text left 83%, center 17% |
| Most used colors, by area | #FFFFFF 55%, #4A2A16 20%, #F6EEE3 10%, #A8551E 1%, #2F5DA8 <1% |
| Accent colors | 2: red or orange #A8551E on 8 slides, yellow or amber #DFA03A on 3 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 5.4 (middle 5.2, 1 to 11.2) |
| Photos | 2 on 2 slides |
| Charts | 2: doughnut 1, column_clustered 1 |
| Colors in charts | #DFA03A 1, #4A2A16 1, #6F7F3F 1, #2F5DA8 1, #C98B5A 1, #A8551E 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #4A2A16 100%; other rows #F6EEE3 60%, #FFFFFF 40%; on #FFFFFF 1 |
| Shapes per slide | 3.2 (middle 0, 0 to 28) |
| Lines per slide | 0.9 (middle 0, 0 to 9) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 8.8 |
| Builder, dollars at API prices | 1.88 |
| Judges, dollars at API prices | 0.61 |
| Opened the skill | yes |
| Opened the photo folder | yes |

- **bread_middle_list_skill:** The builder stopped early: stopped The builder finished at 09:29:58; a leftover search command kept the container open.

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
