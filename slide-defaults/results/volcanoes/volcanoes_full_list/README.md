# volcanoes_full_list

Topic volcanoes, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 6 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 4 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 18 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 58.3 (middle 58, 15 to 113) |
| Words per title | 6.7 (middle 7, 3 to 10) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 75.9 (middle 77.5, 18 to 127) |
| Title font and size | Calibri, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 1 |
| Different text sizes | 12 |
| Text alignment | titles left 100%; other text left 83%, center 13% |
| Most used colors, by area | #FFFFFF 66%, #1E2328 17%, #34414C 3%, #5C6872 1%, #C93C08 1% |
| Accent colors | 2: red or orange #C93C08 on 12 slides, yellow or amber #F5A02B on 7 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 5.8 (middle 5.7, 5.1 to 7.4) |
| Photos | 3 on 2 slides |
| Charts | 2: line_markers 1, bar_clustered 1 |
| Colors in charts | #C93C08 2, #A9B3BB 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #34414C 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 8.3 (middle 5.5, 0 to 35) |
| Lines per slide | 1.2 (middle 0, 0 to 8) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 7.4 |
| Builder, dollars at API prices | 1.70 |
| Judges, dollars at API prices | 0.60 |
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
| `builder/model_traffic/` | Every request and reply, in order |
| `builder/claude_output.jsonl` | What Claude Code printed while it worked |
| `builder/images/` | The pictures the builder looked at. Requests and output name them by file |
| `builder.json` | Tokens, cost, total time, time between calls |
| `features.json` | Everything the script measured, slide by slide |
| `facts.json`, `from_pictures.json` | The raw values behind it |
| `judges/judge-1` to `judge-3` | Each judge's answers (`form.json`), full output, requests and log |
| `judges/images/` | Slides that Claude Code sent to the judges as JPEG because of their size. All others were sent exactly as in `slides/` |
| `judges/shown.json` | What all three judges were asked |
| `judges/merged.json` | The merged numbers, all three answers, and how many judges agreed |
| `result.json` | The main results in one file |

Texts by Claude Code itself, ids and usage limits were left out, see [CLEANING.md](../../../CLEANING.md).
