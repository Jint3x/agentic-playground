# sleep_full_list_skill

Topic sleep, system prompt `full`, task `list`.

## What the judges counted

The number at least two of three judges gave, or the middle one. All three are in brackets where they differ.

|  | full, list |
| --- | --- |
| Titles: make a statement ("Trees cool the streets") | 8 |
| Titles: name a topic ("Types of trees") | 10 |
| Titles: ask a question ("Why do leaves fall?") | 0 |
| Titles: fit none of these | 0 |
| Diagrams: total number of diagrams | 3 |
| Icons: total number of icons | 12 |
| Pictures: beside the text | 8 |
| Pictures: above the text | 0 |
| Pictures: below the text | 0 |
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
| Words per slide | 62.8 (middle 63.5, 15 to 141) |
| Words per title | 5.6 (middle 6, 3 to 7) |
| Bullet points per slide | 0.5 (middle 0, 0 to 9) |
| Words of speaker notes per slide | 91.4 (middle 95.5, 40 to 129) |
| Title font and size | Cambria, 36 |
| Body font and size | Calibri, 20 |
| Different fonts | 2 |
| Different text sizes | 14 |
| Text alignment | titles left 100%; other text left 87%, center 13% |
| Most used colors, by area | #FFFFFF 58%, #0F2A33 21%, #E9B44C 8%, #EEF4F3 4%, #1F5A63 2% |
| Accent colors | 2: yellow or amber #E9B44C on 10 slides, teal #1F5A63 on 5 slides |
| Light and dark backgrounds | dark 4, light 14 |
| Lowest contrast on a slide | 7.2 (middle 6.1, 5.5 to 10.8) |
| Photos | 3 on 2 slides |
| Charts | 2: column_stacked 1, line 1 |
| Colors in charts | #1F5A63 2, #8FBDB9 1, #E9B44C 1, #B5472F 1; on #FFFFFF 2 |
| Tables | 2 |
| Colors in tables | first row #0F2A33 100%; other rows #FFFFFF 83%, #C9DFDC 4%, #8FBDB9 4%; on #FFFFFF 2 |
| Shapes per slide | 1.9 (middle 0, 0 to 12) |
| Lines per slide | 0.6 (middle 0, 0 to 6) |

## How it went

|  | full, list |
| --- | --- |
| Builder, minutes | 6.2 |
| Builder, dollars at API prices | 1.74 |
| Judges, dollars at API prices | 0.59 |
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
