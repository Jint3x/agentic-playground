# jazz_full_list_skill

Topic jazz, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 9 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 8 |
| Pictures: beside the text | 6 |
| Pictures: above the text | 5 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 3 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 7 |
| Text in boxes: number of slides without | 12 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 63.2 (middle 66, 13 to 137) |
| Words per title | 6 (middle 7, 1 to 12) |
| Bullet points per slide | 1.3 (middle 0, 0 to 10) |
| Words of speaker notes per slide | 76.3 (middle 83, 21 to 141) |
| Title font and size | Cambria, 32 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 80%, center 20% |
| Most used colors, by area | #FFFFFF 48%, #0D454B 23%, #E4F2F1 10%, #17232A 4%, #CCD6D8 1% |
| Accent colors | 2: teal #1A7A81 on 11 slides, yellow or amber #D9992B on 11 slides |
| Light and dark backgrounds | dark 5, light 14 |
| Lowest contrast on a slide | 5.3 (middle 5.2, 4.3 to 6) |
| Photos | 3 on 2 slides |
| Charts | 2: bar_clustered 1, line_markers 1 |
| Colors in charts | #D9992B 2, #63C5C1 1, #56666E 1, #1A7A81 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #1A7A81 100%; other rows #CCD6D8 100%; on #FFFFFF 1 |
| Shapes per slide | 2 (middle 0, 0 to 15) |
| Lines per slide | 0.3 (middle 0, 0 to 5) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 6.4 |
| Builder, dollars at API prices | 1.82 |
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
