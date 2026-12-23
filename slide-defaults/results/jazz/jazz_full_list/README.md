# jazz_full_list

Topic jazz, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 9 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 2 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 1 |
| Pictures: above the text | 2 |
| Pictures: below the text | 2 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 4 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 73.1 (middle 73.5, 21 to 137) |
| Words per title | 6.6 (middle 6.5, 3 to 11) |
| Bullet points per slide | 1.2 (middle 0, 0 to 8) |
| Words of speaker notes per slide | 84.9 (middle 91.5, 27 to 131) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 97%, center 3% |
| Most used colors, by area | #FFFFFF 58%, #84D3CD 14%, #E6F4F2 11%, #0C4A50 6%, #1B1F2A 1% |
| Accent colors | 2: teal #0F7F80 on 9 slides, yellow or amber #C9820F on 4 slides |
| Light and dark backgrounds | light 17, dark 1 |
| Lowest contrast on a slide | 5.5 (middle 5.7, 4.3 to 6.3) |
| Photos | 3 on 2 slides |
| Charts | 2: column_clustered 1, line_markers 1 |
| Colors in charts | #0F7F80 2, #B5402B 1, #C9820F 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #0C4A50 100%; other rows #E6F4F2 50%, #FFFFFF 50%; on #FFFFFF 1 |
| Shapes per slide | 1.8 (middle 0, 0 to 22) |
| Lines per slide | 0.8 (middle 0, 0 to 11) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 5.8 |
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
