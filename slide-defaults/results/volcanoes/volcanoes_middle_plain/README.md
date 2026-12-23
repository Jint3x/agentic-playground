# volcanoes_middle_plain

Topic volcanoes, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 13 (15, 13, 13) |
| Icons: total number of icons | 3 |
| Pictures: beside the text | 10 |
| Pictures: above the text | 4 (6, 4, 4) |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 2 |
| Text in boxes: number of slides without | 12 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 14 |
| Words per slide | 76.1 (middle 77, 31 to 114) |
| Words per title | 8.7 (middle 9, 3 to 11) |
| Bullet points per slide | 0.6 (middle 0, 0 to 5) |
| Words of speaker notes per slide | 56.1 (middle 56, 28 to 96) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 12 |
| Text alignment | titles left 100%; other text left 87%, center 12% |
| Most used colors, by area | #FFFFFF 74%, #3A2F33 5%, #D2451A 2%, #5B4A45 2%, #F9D4A8 <1% |
| Accent colors | 3: red or orange #D2451A on 9 slides, yellow or amber #F2A03D on 4 slides, blue #3F7391 on 3 slides |
| Light and dark backgrounds | dark 1, light 13 |
| Lowest contrast on a slide | 11 (middle 10.3, 4.6 to 16.2) |
| Photos | 3 on 3 slides |
| Charts | 1: xy_scatter_smooth_no_markers 1 |
| Colors in charts | #7A1F1A 1, #D2451A 1; on #FFFFFF 1 |
| Tables | 2 |
| Colors in tables | first row #3A2F33 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 14.4 (middle 5.5, 0 to 106) |
| Lines per slide | 2 (middle 1, 0 to 9) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 5.2 |
| Builder, dollars at API prices | 1.24 |
| Judges, dollars at API prices | 0.49 |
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
