# jazz_middle_plain

Topic jazz, system prompt `middle`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 14 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 4 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 3 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 1 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 79.3 (middle 80.5, 30 to 114) |
| Words per title | 8.7 (middle 8.5, 3 to 11) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 51.8 (middle 51.5, 29 to 82) |
| Title font and size | Georgia, 28 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 9 |
| Text alignment | titles left 100%; other text left 70%, center 30% |
| Most used colors, by area | #FFFFFF 79%, #0F4A50 5%, #E6F2F1 2%, #B9791A <1%, #0F6E74 <1% |
| Accent colors | 1: yellow or amber #B9791A on 11 slides |
| Light and dark backgrounds | dark 1, light 15 |
| Lowest contrast on a slide | 4.9 (middle 3.6, 3.6 to 9.9) |
| Photos | 3 on 3 slides |
| Charts | 1: column_clustered 1 |
| Colors in charts | #0F6E74 1, #B9791A 1; on #FFFFFF 1 |
| Tables | 3 |
| Colors in tables | first row #0F4A50 100%; other rows #FFFFFF 100%; on #FFFFFF 3 |
| Shapes per slide | 2.6 (middle 0, 0 to 16) |
| Lines per slide | 0.1 (middle 0, 0 to 1) |

## How it went

|  | middle, plain |
| --- | --- |
| Builder, minutes | 4.0 |
| Builder, dollars at API prices | 0.95 |
| Judges, dollars at API prices | 0.52 |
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
