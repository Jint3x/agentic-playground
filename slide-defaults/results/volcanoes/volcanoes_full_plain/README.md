# volcanoes_full_plain

Topic volcanoes, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 2 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 8 |
| Icons: total number of icons | 0 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 6 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 14 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 14 |
| Words per slide | 67.3 (middle 62.5, 29 to 108) |
| Words per title | 8.1 (middle 8.5, 3 to 11) |
| Bullet points per slide | 0 (middle 0, 0 to 0) |
| Words of speaker notes per slide | 50.2 (middle 51, 32 to 67) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 11 |
| Text alignment | titles left 100%; other text left 93%, center 7% |
| Most used colors, by area | #FFFFFF 67%, #22262C 11%, #C4C9CE 5%, #8C939C 2%, #D8431F 2% |
| Accent colors | 2: red or orange #D8431F on 6 slides, yellow or amber #F2A03D on 3 slides |
| Light and dark backgrounds | dark 2, light 12 |
| Lowest contrast on a slide | 11.9 (middle 12.6, 4 to 15.2) |
| Photos | 3 on 3 slides |
| Charts | 3: bar_clustered 2, xy_scatter_smooth_no_markers 1 |
| Colors in charts | #D8431F 3, #8C939C 2; on #FFFFFF 3 |
| Tables | 3 |
| Colors in tables | first row #FFFFFF 100%; other rows #FFFFFF 100%; on #FFFFFF 3 |
| Shapes per slide | 39.6 (middle 0, 0 to 255) |
| Lines per slide | 1.7 (middle 0, 0 to 9) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 5.8 |
| Builder, dollars at API prices | 1.33 |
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
