# volcanoes_full_plain

Topic volcanoes, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 3 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 7 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 5 |
| Pictures: above the text | 4 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 73.2 (middle 70, 9 to 115) |
| Words per title | 8.8 (middle 10, 3 to 13) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 37.3 (middle 39, 20 to 49) |
| Title font and size | Calibri, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 1 |
| Different text sizes | 10 |
| Text alignment | titles left 100%; other text left 72%, center 28% |
| Most used colors, by area | #FFFFFF 64%, #3A3330 7%, #A8937F 4%, #CF4116 3%, #DBEAF4 3% |
| Accent colors | 2: red or orange #CF4116 on 8 slides, yellow or amber #FACF94 on 5 slides |
| Light and dark backgrounds | picture or gradient 1, light 13, dark 1 |
| Lowest contrast on a slide | 8.6 (middle 5.8, 2.3 to 14.9) |
| Photos | 3 on 3 slides |
| Charts | 2: bar_clustered 1, xy_scatter_smooth_no_markers 1 |
| Colors in charts | #A8937F 1, #CF4116 1, #2F6F98 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #3A3330 100%; other rows #FFFFFF 100%; on #FFFFFF 2 |
| Shapes per slide | 19.5 (middle 2, 0 to 163) |
| Lines per slide | 1.1 (middle 0, 0 to 7) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 5.2 |
| Builder, dollars at API prices | 1.30 |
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

Texts by Claude Code itself, ids and usage limits were left out, see [CLEANING.md](../../../../CLEANING.md).
