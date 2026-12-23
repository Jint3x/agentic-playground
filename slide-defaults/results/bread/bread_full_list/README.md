# bread_full_list

Topic bread, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 10 |
| Titles: name a topic ("Types of trees") | 8 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 4 |
| Icons: total number of icons | 4 |
| Pictures: beside the text | 8 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 4 |
| Text in boxes: number of slides without | 15 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, list |
| --- | --- |
| Slides | 19 |
| Words per slide | 67.3 (middle 73, 12 to 122) |
| Words per title | 6.1 (middle 6, 1 to 10) |
| Bullet points per slide | 1.1 (middle 0, 0 to 11) |
| Words of speaker notes per slide | 69.1 (middle 77, 16 to 118) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 12 |
| Text alignment | titles left 100%; other text left 98%, center 2% |
| Most used colors, by area | #FFFFFF 61%, #DDA63A 12%, #1C2F57 11%, #F0D49B 7%, #F6F0E3 2% |
| Accent colors | 2: yellow or amber #DDA63A on 7 slides, red or orange #8A4B1F on 4 slides |
| Light and dark backgrounds | dark 2, light 17 |
| Lowest contrast on a slide | 5.9 (middle 5.8, 1.2 to 9.2) |
| Photos | 3 on 2 slides |
| Charts | 2: column_clustered 1, pie 1 |
| Colors in charts | #DDA63A 2, #F0D49B 2, #1C2F57 1, #8A4B1F 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #1C2F57 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 5.5 (middle 0, 0 to 36) |
| Lines per slide | 0.6 (middle 0, 0 to 6) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 6.0 |
| Builder, dollars at API prices | 1.48 |
| Judges, dollars at API prices | 0.62 |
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
