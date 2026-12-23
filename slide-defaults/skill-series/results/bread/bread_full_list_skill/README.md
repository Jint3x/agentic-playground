# bread_full_list_skill

Topic bread, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 9 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 1 (0, 1, 1) |
| Titles: fit none of these | 0 (1, 0, 0) |
| Diagrams: total number of diagrams | 6 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 9 |
| Pictures: above the text | 3 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 55.5 (middle 60, 16 to 95) |
| Words per title | 6.8 (middle 7, 1 to 22) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 65.8 (middle 73, 22 to 107) |
| Title font and size | Georgia, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 15 |
| Text alignment | titles left 100%; other text left 72%, center 27% |
| Most used colors, by area | #FFFFFF 52%, #1C3384 17%, #F9E3B0 7%, #EDF1FA 6%, #E5A32E 2% |
| Accent colors | 3: blue #1C3384 on 14 slides, yellow or amber #F9E3B0 on 8 slides, red or orange #8A4B1F on 7 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 8.7 (middle 9, 5.2 to 11.3) |
| Photos | 2 on 2 slides |
| Charts | 2: pie 1, column_clustered 1 |
| Colors in charts | #E5A32E 2, #8A4B1F 1, #2F52B8 1, #9DB2E3 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #1C3384 100%; other rows #FFFFFF 80%, #EDF1FA 20%; on #FFFFFF 1 |
| Shapes per slide | 2.4 (middle 0, 0 to 18) |
| Lines per slide | 1 (middle 0, 0 to 9) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 6.5 |
| Builder, dollars at API prices | 1.84 |
| Judges, dollars at API prices | 0.62 |
| Opened the skill | yes |
| Opened the photo folder | yes |

- **bread_full_list_skill:** Titles don't add up: the file has 18 slides with a title; the judges' totals are 17, 17, 17, and after merging 17.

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
