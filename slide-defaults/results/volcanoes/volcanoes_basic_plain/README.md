# volcanoes_basic_plain

Topic volcanoes, system prompt `basic`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 15 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 7 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 6 |
| Pictures: above the text | 4 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 16 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 66.2 (middle 62, 23 to 102) |
| Words per title | 8.4 (middle 9, 3 to 11) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 49.7 (middle 49.5, 29 to 76) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 94%, center 5% |
| Most used colors, by area | #FFFFFF 67%, #26231F 9%, #D2491A 2%, #A89F95 2%, #F1EFEC 2% |
| Accent colors | 2: red or orange #D2491A on 7 slides, yellow or amber #F0A030 on 3 slides |
| Light and dark backgrounds | dark 2, light 14 |
| Lowest contrast on a slide | 8.2 (middle 6, 4.5 to 15.6) |
| Photos | 3 on 3 slides |
| Charts | 5: xy_scatter_lines_no_markers 2, bar_clustered 3 |
| Colors in charts | #D2491A 5, #A89F95 3, #6B6259 2, #F0A030 1, #7A2E16 1; on #FFFFFF 5 |
| Tables | 2 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 15.8 (middle 0, 0 to 94) |
| Lines per slide | 1.4 (middle 0, 0 to 5) |

## How it went

|  | basic, plain |
| --- | --- |
| Builder, minutes | 5.5 |
| Builder, dollars at API prices | 1.18 |
| Judges, dollars at API prices | 0.53 |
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
