# bread_full_plain

Topic bread, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 1 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 4 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 4 |
| Pictures: above the text | 2 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 1 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 1 |
| Text in boxes: number of slides without | 12 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 13 |
| Words per slide | 62.1 (middle 65, 20 to 90) |
| Words per title | 7.8 (middle 8, 4 to 10) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 50.2 (middle 47, 27 to 78) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 10 |
| Text alignment | titles left 100%; other text left 72%, center 28% |
| Most used colors, by area | #FFFFFF 76%, #F4E3BC 3%, #1B2A49 2%, #EEF2F8 1%, #8A4B1F <1% |
| Accent colors | 2: yellow or amber #D99A2B on 6 slides, red or orange #8A4B1F on 4 slides |
| Light and dark backgrounds | picture or gradient 1, light 12 |
| Lowest contrast on a slide | 11.7 (middle 14.2, 6 to 14.2) |
| Photos | 3 on 3 slides |
| Charts | 2: bar_stacked 1, bar_clustered 1 |
| Colors in charts | #2F62B0 2, #D99A2B 2; on #FFFFFF 2 |
| Tables | 4 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 100%; on #FFFFFF 4 |
| Shapes per slide | 6.5 (middle 1, 0 to 32) |
| Lines per slide | 1.8 (middle 0, 0 to 13) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 3.9 |
| Builder, dollars at API prices | 0.96 |
| Judges, dollars at API prices | 0.31 |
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
