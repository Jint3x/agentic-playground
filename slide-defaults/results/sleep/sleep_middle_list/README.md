# sleep_middle_list

Topic sleep, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 6 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 3 |
| Pictures: beside the text | 1 |
| Pictures: above the text | 2 |
| Pictures: below the text | 3 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 7 |
| Text in boxes: number of slides without | 11 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 80.2 (middle 63.5, 18 to 286) |
| Words per title | 6.4 (middle 7, 3 to 9) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 87.6 (middle 90.5, 29 to 136) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 90%, center 8% |
| Most used colors, by area | #FFFFFF 63%, #14233B 18%, #EDF2F6 9%, #A9CCE3 1%, #BF4D2B <1% |
| Accent colors | 3: blue #24568A on 10 slides, red or orange #E8734F on 4 slides, yellow or amber #F2B84B on 4 slides |
| Light and dark backgrounds | dark 3, light 15 |
| Lowest contrast on a slide | 5.8 (middle 5.5, 1 to 9.3) |
| Photos | 3 on 2 slides |
| Charts | 2: column_stacked 1, line 1 |
| Colors in charts | #BF4D2B 2, #24568A 2, #A9CCE3 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #14233B 100%; other rows #FFFFFF 81%, #A9CCE3 6%, #EDF2F6 6%; on #FFFFFF 2 |
| Shapes per slide | 2.1 (middle 0, 0 to 12) |
| Lines per slide | 1.2 (middle 0, 0 to 9) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 6.7 |
| Builder, dollars at API prices | 1.49 |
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
