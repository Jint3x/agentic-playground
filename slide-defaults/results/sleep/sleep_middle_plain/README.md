# sleep_middle_plain

Topic sleep, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 14 |
| Titles: name a topic ("Types of trees") | 3 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 17 |
| Words per slide | 86.6 (middle 84, 16 to 164) |
| Words per title | 6.9 (middle 7, 3 to 11) |
| Bullet points per slide | 1.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 37.2 (middle 40, 19 to 52) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 8 |
| Text alignment | titles left 100%; other text left 76%, center 21% |
| Most used colors, by area | #FFFFFF 75%, #16263A 8%, #EDF2F6 2%, #2F6597 1%, #9CC0DD <1% |
| Accent colors | 2: blue #2F6597 on 7 slides, yellow or amber #E0A030 on 3 slides |
| Light and dark backgrounds | dark 2, light 15 |
| Lowest contrast on a slide | 8 (middle 6.1, 5.5 to 15.3) |
| Photos | 3 on 3 slides |
| Charts | 3: column_clustered 2, bar_stacked 1 |
| Colors in charts | #2F6597 3, #EDF2F6 1, #E0A030 1, #9CC0DD 1; on #FFFFFF 3 |
| Tables | 3 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 92%, #9CC0DD 2%, #2F6597 2%; on #FFFFFF 3 |
| Shapes per slide | 2.1 (middle 0, 0 to 23) |
| Lines per slide | 2.2 (middle 0, 0 to 32) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 5.1 |
| Builder, dollars at API prices | 1.29 |
| Judges, dollars at API prices | 0.55 |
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
