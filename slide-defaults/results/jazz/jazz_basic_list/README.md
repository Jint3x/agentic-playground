# jazz_basic_list

Topic jazz, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 7 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 6 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 3 |
| Pictures: below the text | 1 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 5 |
| Text in boxes: number of slides without | 13 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 66.3 (middle 64.5, 16 to 131) |
| Words per title | 6.9 (middle 7, 1 to 11) |
| Bullet points per slide | 1.6 (middle 0, 0 to 13) |
| Words of speaker notes per slide | 71.1 (middle 70.5, 21 to 110) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 12 |
| Text alignment | titles left 100%; other text left 85%, center 15% |
| Most used colors, by area | #FFFFFF 60%, #0B6B72 12%, #10222B 9%, #E6F0EF 8%, #5B6B73 <1% |
| Accent colors | 3: red or orange #B8432F on 4 slides, teal #7FB5B5 on 4 slides, yellow or amber #E0A526 on 4 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 5.6 (middle 5.5, 5.4 to 7.1) |
| Photos | 3 on 2 slides |
| Charts | 2: line_markers 1, column_clustered 1 |
| Colors in charts | #0B6B72 2, #E0A526 1, #7FB5B5 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #0B6B72 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 3.9 (middle 0, 0 to 50) |
| Lines per slide | 0.6 (middle 0, 0 to 6) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 6.6 |
| Builder, dollars at API prices | 1.61 |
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
