# sleep_full_plain

Topic sleep, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 3 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 1 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 76 (middle 79, 14 to 124) |
| Words per title | 10.5 (middle 11, 3 to 17) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 43.5 (middle 46, 13 to 56) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 9 |
| Text alignment | titles left 100%; other text left 98%, center 2% |
| Most used colors, by area | #FFFFFF 82%, #1E2A33 4%, #2C5A85 2%, #A12F4B 1%, #A8652A 1% |
| Accent colors | 2: blue #2C5A85 on 7 slides, red or orange #A8652A on 7 slides |
| Light and dark backgrounds | dark 1, light 14 |
| Lowest contrast on a slide | 9.4 (middle 6.9, 4.4 to 14.6) |
| Photos | 3 on 3 slides |
| Charts | 5: line 1, column_clustered 1, xy_scatter 1, bar_clustered 1, bar_stacked 1 |
| Colors in charts | #2C5A85 3, #A8652A 2, #A12F4B 2, #5E7F73 2, #8FA9BF 1, #56636C 1; on #FFFFFF 5 |
| Tables | 4 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 100%; on #FFFFFF 4 |
| Shapes per slide | 0.9 (middle 0, 0 to 5) |
| Lines per slide | 0.3 (middle 0, 0 to 3) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 4.5 |
| Builder, dollars at API prices | 1.06 |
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
