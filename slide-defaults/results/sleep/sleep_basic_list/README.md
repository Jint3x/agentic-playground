# sleep_basic_list

Topic sleep, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 0 |
| Pictures: below the text | 2 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 2 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 17 |
| Words per slide | 69.1 (middle 61, 21 to 168) |
| Words per title | 6.7 (middle 8, 3 to 10) |
| Bullet points per slide | 0.6 (middle 0, 0 to 10) |
| Words of speaker notes per slide | 98.1 (middle 96, 41 to 145) |
| Title font and size | Georgia, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 17 |
| Text alignment | titles left 100%; other text left 88%, center 10% |
| Most used colors, by area | #FFFFFF 70%, #14273D 16%, #EAF0F5 4%, #1B2733 <1%, #3E6E96 <1% |
| Accent colors | 1: blue #8FB0CB on 10 slides |
| Light and dark backgrounds | light 15, dark 2 |
| Lowest contrast on a slide | 5.9 (middle 5.9, 4.7 to 6.7) |
| Photos | 2 on 2 slides |
| Charts | 2: line_markers 1, bar_stacked 1 |
| Colors in charts | #14273D 2, #A8294B 1, #3E6E96 1, #8FB0CB 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #14273D 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 1.2 (middle 0, 0 to 8) |
| Lines per slide | 0.8 (middle 0, 0 to 7) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 6.2 |
| Builder, dollars at API prices | 1.54 |
| Judges, dollars at API prices | 0.56 |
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
