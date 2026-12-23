# jazz_full_plain

Topic jazz, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 13 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 4 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 3 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 3 |
| Text in boxes: number of slides without | 12 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 15 |
| Words per slide | 68.1 (middle 70, 28 to 103) |
| Words per title | 10 (middle 11, 3 to 14) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 68.1 (middle 73, 47 to 87) |
| Title font and size | Calibri, 32 |
| Body font and size | Calibri, 18 |
| Different fonts | 1 |
| Different text sizes | 9 |
| Text alignment | titles left 100%; other text left 76%, center 22% |
| Most used colors, by area | #FFFFFF 73%, #E4F4F2 5%, #5CCBC6 4%, #0F4C50 3%, #0F6E72 1% |
| Accent colors | 2: yellow or amber #E0A526 on 5 slides, teal #0F6E72 on 4 slides |
| Light and dark backgrounds | light 15 |
| Lowest contrast on a slide | 7.1 (middle 7.1, 4.9 to 9.7) |
| Photos | 3 on 3 slides |
| Charts | 2: bar_clustered 1, column_clustered 1 |
| Colors in charts | #B7C7C8 2, #0F6E72 2, #5CCBC6 1; on #FFFFFF 2 |
| Tables | 3 |
| Colors in tables | first row #0F4C50 75%, #FFFFFF 25%; other rows #FFFFFF 100%; on #FFFFFF 3 |
| Shapes per slide | 4.2 (middle 1, 0 to 26) |
| Lines per slide | 0.7 (middle 0, 0 to 6) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 3.6 |
| Builder, dollars at API prices | 0.82 |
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
