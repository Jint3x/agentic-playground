# bread_basic_list

Topic bread, system prompt `basic`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | basic, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 3 |
| Slides that start a new part: look different from the normal slides | 3 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 4 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | basic, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 64.9 (middle 75, 13 to 114) |
| Words per title | 6.2 (middle 7, 1 to 10) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 76.7 (middle 81, 23 to 133) |
| Title font and size | Georgia, 32 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 83%, center 17% |
| Most used colors, by area | #FFFFFF 64%, #14326B 20%, #F5F0E3 3%, #294478 <1%, #B7C8E6 <1% |
| Accent colors | 2: yellow or amber #E0AA33 on 8 slides, red or orange #8A4B1F on 4 slides |
| Light and dark backgrounds | light 16, dark 3 |
| Lowest contrast on a slide | 5.5 (middle 6, 1 to 6) |
| Photos | 4 on 3 slides |
| Charts | 2: bar_clustered 1, pie 1 |
| Colors in charts | #B7C8E6 2, #14326B 2, #5B82C4 1, #E0AA33 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #14326B 100%; other rows #FFFFFF 87%, #F5F0E3 13%; on #FFFFFF 2 |
| Shapes per slide | 4.3 (middle 0, 0 to 29) |
| Lines per slide | 0.4 (middle 0, 0 to 6) |

## How it went

|  | basic, list |
| --- | --- |
| Builder, minutes | 6.9 |
| Builder, dollars at API prices | 1.67 |
| Judges, dollars at API prices | 0.63 |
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
