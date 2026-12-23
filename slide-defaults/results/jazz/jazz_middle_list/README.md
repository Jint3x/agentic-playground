# jazz_middle_list

Topic jazz, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 6 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 13 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 68.2 (middle 74, 16 to 116) |
| Words per title | 6.6 (middle 6.5, 3 to 10) |
| Bullet points per slide | 0.8 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 71.2 (middle 76.5, 19 to 128) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 10 |
| Text alignment | titles left 100%; other text left 96%, center 4% |
| Most used colors, by area | #FFFFFF 68%, #10243E 12%, #EDF2F7 10%, #1C2430 <1%, #8FB9D6 <1% |
| Accent colors | 3: red or orange #A8213F on 12 slides, yellow or amber #D9A233 on 6 slides, blue #8FB9D6 on 5 slides |
| Light and dark backgrounds | dark 3, light 15 |
| Lowest contrast on a slide | 5.9 (middle 5.8, 4.8 to 7.5) |
| Photos | 3 on 2 slides |
| Charts | 2: column_clustered 1, line_markers 1 |
| Colors in charts | #A8213F 2, #8FB9D6 1, #7A5A12 1, #2D78AD 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #10243E 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 3.7 (middle 0, 0 to 52) |
| Lines per slide | 0.6 (middle 0, 0 to 7) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.5 |
| Builder, dollars at API prices | 1.55 |
| Judges, dollars at API prices | 0.59 |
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
