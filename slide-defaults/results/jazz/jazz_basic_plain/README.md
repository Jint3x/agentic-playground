# jazz_basic_plain

Topic jazz, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 (13, 12, 12) |
| Titles: name a topic ("Types of trees") | 2 (1, 2, 2) |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 3 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 10 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 77.3 (middle 82, 28 to 106) |
| Words per title | 8.9 (middle 7, 3 to 29) |
| Bullet points per slide | 0.8 (middle 0, 0 to 6) |
| Words of speaker notes per slide | 50.5 (middle 54, 28 to 69) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 87%, center 13% |
| Most used colors, by area | #FFFFFF 57%, #EAF1F0 15%, #14202B 11%, #1D3A47 1%, #0F7A78 <1% |
| Accent colors | 2: teal #0F7A78 on 9 slides, yellow or amber #E8B84F on 4 slides |
| Light and dark backgrounds | dark 2, light 13 |
| Lowest contrast on a slide | 7.7 (middle 5.7, 3.8 to 16.5) |
| Photos | 3 on 3 slides |
| Charts | 1: column_clustered 1 |
| Colors in charts | #0F7A78 1; on #FFFFFF 1 |
| Tables | 3 |
| Colors in tables | first row #1D3A47 100%; other rows #FFFFFF 100%; on #FFFFFF 3 |
| Shapes per slide | 3.1 (middle 0, 0 to 26) |
| Lines per slide | 0 (middle 0, 0 to 0) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 4.4 |
| Builder, dollars at API prices | 1.12 |
| Judges, dollars at API prices | 0.50 |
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
