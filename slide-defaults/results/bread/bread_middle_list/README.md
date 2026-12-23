# bread_middle_list

Topic bread, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 2 |
| Text in boxes: number of slides without | 16 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 71 (middle 73, 14 to 142) |
| Words per title | 6.7 (middle 7, 1 to 11) |
| Bullet points per slide | 0.8 (middle 0, 0 to 11) |
| Words of speaker notes per slide | 75.2 (middle 85, 19 to 106) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 100% |
| Most used colors, by area | #FFFFFF 66%, #1B3160 16%, #F3F1EB 5%, #E5AA35 3%, #24457F 1% |
| Accent colors | 3: yellow or amber #E5AA35 on 18 slides, red or orange #A8642A on 13 slides, blue #24457F on 7 slides |
| Light and dark backgrounds | dark 3, light 15 |
| Lowest contrast on a slide | 4.7 (middle 4.6, 4.1 to 6.1) |
| Photos | 3 on 2 slides |
| Charts | 2: pie 1, bar_stacked 1 |
| Colors in charts | #24457F 2, #E5AA35 2, #A8642A 1, #5F7A3D 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #1B3160 100%; other rows #F3F1EB 60%, #FFFFFF 40%; on #FFFFFF 1 |
| Shapes per slide | 3 (middle 0.5, 0 to 18) |
| Lines per slide | 0.6 (middle 0, 0 to 6) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.3 |
| Builder, dollars at API prices | 1.58 |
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
