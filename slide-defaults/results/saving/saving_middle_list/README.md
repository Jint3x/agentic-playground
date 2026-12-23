# saving_middle_list

Topic saving, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 9 |
| Titles: name a topic ("Types of trees") | 9 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 5 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 1 |
| Text in boxes: number of slides without | 18 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 56.9 (middle 59, 17 to 99) |
| Words per title | 5.8 (middle 6, 1 to 10) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 91.2 (middle 87, 41 to 138) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 89%, center 11% |
| Most used colors, by area | #FFFFFF 70%, #14304F 13%, #EDF2F7 6%, #F9EDD5 <1%, #2F6DA8 <1% |
| Accent colors | 2: yellow or amber #E3A32E on 8 slides, blue #2F6DA8 on 7 slides |
| Light and dark backgrounds | dark 3, light 16 |
| Lowest contrast on a slide | 5.8 (middle 6, 4.4 to 8.4) |
| Photos | 3 on 2 slides |
| Charts | 2: line 1, column_stacked 1 |
| Colors in charts | #E3A32E 2, #2F6DA8 2; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #14304F 100%; other rows #FFFFFF 75%, #FAECD4 25%; on #FFFFFF 1 |
| Shapes per slide | 1 (middle 0, 0 to 8) |
| Lines per slide | 0.9 (middle 0, 0 to 6) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.4 |
| Builder, dollars at API prices | 1.58 |
| Judges, dollars at API prices | 0.62 |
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
