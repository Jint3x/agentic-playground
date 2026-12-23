# volcanoes_middle_list

Topic volcanoes, system prompt `middle`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | middle, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 11 |
| Titles: name a topic ("Types of trees") | 6 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 6 |
| Icons: total number of icons | 6 |
| Pictures: beside the text | 7 |
| Pictures: above the text | 2 |
| Pictures: below the text | 2 |
| Pictures: somewhere else | 2 |
| Slides that start a new part: look different from the normal slides | 2 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 0 |
| Text in boxes: number of slides without | 18 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | middle, list |
| --- | --- |
| Slides | 18 |
| Words per slide | 63.9 (middle 59.5, 13 to 155) |
| Words per title | 6.1 (middle 6.5, 1 to 10) |
| Bullet points per slide | 2.4 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 118.3 (middle 122, 45 to 165) |
| Title font and size | Georgia, 30 |
| Body font and size | Calibri, 18 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 94%, center 6% |
| Most used colors, by area | #FFFFFF 63%, #2A2F37 17%, #191C21 3%, #EDF0F2 3%, #C4431A 2% |
| Accent colors | 3: red or orange #C4431A on 11 slides, yellow or amber #F4D7AF on 4 slides, blue #3F5F7A on 3 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 5.6 (middle 5.7, 4.4 to 8.3) |
| Photos | 3 on 2 slides |
| Charts | 2: pie 1, bar_clustered 1 |
| Colors in charts | #C4431A 2, #3F5F7A 2, #5F6770 1, #E39A36 1; on #FFFFFF 2 |
| Tables | 1 |
| Colors in tables | first row #2A2F37 100%; other rows #FFFFFF 100%; on #FFFFFF 1 |
| Shapes per slide | 8.5 (middle 0, 0 to 50) |
| Lines per slide | 0.2 (middle 0, 0 to 4) |

## How it went

|  | middle, list |
| --- | --- |
| Builder, minutes | 7.6 |
| Builder, dollars at API prices | 1.86 |
| Judges, dollars at API prices | 0.61 |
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
