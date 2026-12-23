# sleep_full_plain_skill

Topic sleep, system prompt `full`, task `plain`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, plain |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 12 |
| Titles: name a topic ("Types of trees") | 3 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 1 |
| Diagrams: total number of diagrams | 1 |
| Icons: total number of icons | 20 |
| Pictures: beside the text | 6 |
| Pictures: above the text | 1 |
| Pictures: below the text | 0 |
| Pictures: somewhere else | 0 |
| Slides that start a new part: look different from the normal slides | 0 |
| Slides that start a new part: look the same as the normal slides | 0 |
| Text in boxes: number of slides with text in boxes | 7 |
| Text in boxes: number of slides without | 9 |

## What the script measured

Per slide: the average, then the middle, lowest and highest value.

|  | full, plain |
| --- | --- |
| Slides | 16 |
| Words per slide | 84.8 (middle 78.5, 14 to 155) |
| Words per title | 7 (middle 7.5, 1 to 12) |
| Bullet points per slide | 0.4 (middle 0, 0 to 6) |
| Words of speaker notes per slide | 48 (middle 50.5, 15 to 75) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 16 |
| Different fonts | 2 |
| Different text sizes | 13 |
| Text alignment | titles left 100%; other text left 87%, center 10% |
| Most used colors, by area | #FFFFFF 64%, #2A1E4F 12%, #F1EEF8 10%, #4B3687 1%, #D9D2EC 1% |
| Accent colors | 2: purple #4B3687 on 16 slides, yellow or amber #F0A830 on 6 slides |
| Light and dark backgrounds | dark 2, light 14 |
| Lowest contrast on a slide | 8.1 (middle 7.9, 5.9 to 15) |
| Photos | 2 on 2 slides |
| Charts | 5: column_clustered 1, column_stacked 2, line 1, bar_stacked 1 |
| Colors in charts | #4B3687 5, #F0A830 2, #D9D2EC 2, #F1EEF8 1, #A99AD6 1; on #FFFFFF 5 |
| Tables | 1 |
| Colors in tables | first row #2A1E4F 100%; other rows #F1EEF8 50%, #FFFFFF 50%; on #FFFFFF 1 |
| Shapes per slide | 3.5 (middle 3, 0 to 12) |
| Lines per slide | 0 (middle 0, 0 to 0) |

## How it went

|  | full, plain |
| --- | --- |
| Builder, minutes | 4.5 |
| Builder, dollars at API prices | 1.29 |
| Judges, dollars at API prices | 0.54 |
| Opened the skill | yes |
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
| `builder/model_traffic/` | Every request and reply |
| `builder/images/` | The pictures the builder looked at. Requests and output name them by file |
| `builder.json` | Tokens, cost, total time, time between calls |
| `features.json` | Everything the script measured, slide by slide |
| `facts.json`, `from_pictures.json` | The raw values behind it |
| `judges/judge-1` to `judge-3` | Each judge's answers (`form.json`), full output, requests and log |
| `judges/judge-N-incomplete-1` | An answer in the wrong format, if there was one, with the reason |
| `judges/shown.json` | What all three judges were asked |
| `judges/merged.json` | The merged numbers, all three answers, and how many judges agreed |
| `result.json` | The main results in one file |

Texts by Claude Code itself, ids and usage limits were left out, see [CLEANING.md](../../../../CLEANING.md).
