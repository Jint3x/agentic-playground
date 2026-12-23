# saving_full_plain

Topic saving, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 4 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 2 |
| Pictures: above the text | 3 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 57.7 (middle 59, 31 to 93) |
| Words per title | 8.3 (middle 8, 5 to 10) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 58.8 (middle 59, 44 to 74) |
| Title font and size | Calibri, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 1 |
| Different text sizes | 9 |
| Text alignment | titles left 100%; other text left 66%, center 34% |
| Most used colors, by area | #FFFFFF 86%, #1F2A30 1%, #EAF1ED 1%, #1E5B4A 1%, #B05F24 <1% |
| Accent colors | 0 |
| Light and dark backgrounds | light 15 |
| Lowest contrast on a slide | 8.5 (middle 7.9, 4.7 to 14.7) |
| Photos | 3 on 3 slides |
| Charts | 6: column_stacked 1, xy_scatter_lines_no_markers 3, bar_clustered 1, column_clustered 1 |
| Colors in charts | #B05F24 5, #1E5B4A 5, #8DB3A3 1; on #FFFFFF 6 |
| Tables | 4 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 100%; on #FFFFFF 4 |
| Shapes per slide | 0.6 (middle 0, 0 to 4) |
| Lines per slide | 0.3 (middle 0, 0 to 4) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 4.0 |
| Builder, dollars at API prices | 0.91 |
| Judges, dollars at API prices | 0.51 |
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
