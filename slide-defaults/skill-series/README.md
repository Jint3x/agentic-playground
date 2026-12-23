# The PowerPoint skill: what it changes

The [paper](../paper/) covers these results together with the first series. This page has the details and all tables.

All 30 presentations with the skill are built and judged (23 December 2026): five topics, two tasks (`list` and `plain`), three system prompts (full, middle, basic), once each. Opus 5.6, high effort.
Each is compared with its twin of the first series: same topic, task and system prompt, without the skill.

The pictures show slides 1, 2, 5 and the last of each presentation.

| Prompt | Plain task | Task with the list |
| --- | --- | --- |
| full | ![](before-after-plain.png) | ![](before-after-list.png) |
| middle | ![](before-after-plain-middle.png) | ![](before-after-list-middle.png) |
| basic | ![](before-after-plain-basic.png) | ![](before-after-list-basic.png) |

## Main results

"28 of 30" means 28 of the 30 pairs changed in that direction.

1. **All 30 builders opened the skill by themselves**, as their first step, with every system prompt.
2. **Titles are larger** (28 of 30, never smaller): 30 to 36 points in the plain task, 30 to 33 with the list. **And shorter** (27 of 30): 8.5 to 6.5 words, and 6.4 to 5.9.
3. **Cambria replaces Georgia as the title font.** Without: Georgia 25, Calibri 4, Cambria 1. With: Cambria 24, Georgia 4, Calibri 2. All 15 plain ones use Cambria. Text stays Calibri in all 60.
4. **Many more icons** (26 of 30). Plain: 0.2 to 16.3 per presentation. List: 4.7 to 7.1.
5. **More large figures, such as "670×"** (23 of 30). Plain: on 0.6 to 3.7 slides. List: 1.5 to 2.4.
6. **More text in boxes** (24 of 30) and **more dark slides** (25 of 30).
7. **Fewer slides with only text** (20 of 30, 3 went up) and, in the plain task, **fewer tables**: 3.4 to 1.6.
8. **PowerPoint sections**, which group slides in the side panel, are now in every presentation but were rare before. This doesn't show on the slides.
9. **The plain task follows the skill much more than the task with the list.** All 15 plain builders switched to PptxGenJS, the tool the skill recommends, but only 2 of 15 with the list. 36-point titles, the skill's size: 12 of 15 plain, 2 of 15 with the list.
10. **The system prompt still changes little.** The skill moves the main numbers in the same direction with all three prompts.
11. **What the skill doesn't change:** number of slides, photos, charts, and words of notes in the plain task.
12. **Nearly the same cost:** $42.06 for the 30 builders, against $40.34 without the skill.

## What was unexpected

- **A new sameness.** In 12 of the 15 plain presentations, slide 2 shows icons in colored circles, in a row, a grid or cards. Without the skill, none did.
- **"Smaller small text" did not hold up.** After the first ten we saw a little more text below 14 points in the plain task. Over all 15 pairs there is no difference (7.9% and 7.7%).
- **More diagrams did not hold up either.** 14 pairs went up, 5 down, but the averages barely move, and the judges' diagram counts are hard to compare.
- **The rules against the "AI look" have little to work on.** Lines under titles and beige backgrounds were almost absent already. The lower number of color stripes comes from one presentation (bread, list, middle prompt), which had them on all 18 slides without the skill.
- **Georgia came back with the basic prompt and the list** in 3 of 5, although the skill advises against it. With so few, this may be chance.

## Read with care

- **Not only the skill differs.** The skill expects programs that the first image didn't have: react-icons, react, react-dom, sharp, defusedxml, and the name `python`. They were added. The ready-made icons surely make icons easier.
- With skills on, Claude Code adds the Skill tool, the skill's name and description, and two lines on skills to its own full prompt. The middle and basic prompts stay word for word the same. This was checked before the start.
- One build for each combination. **"Clearly apart"** in the table counts the topic and task groups where all three builds with the skill lie on one side of all three without. Chance alone gives about 1 of 10, so only 4 or more says much.
- There are only five topics, so the 30 pairs are not 30 independent tests.
- "Slides with only text", "large figure", "line", "stripe" and "beige" come from the script `rules.py`. We compared its "only text" results with the slide pictures of two presentations. It is not exact.
- `rules.py` counts photos with the limit used for bread (250 colors) and also finds photos used as a background. The topic tables miss some of those.
- All three judges agreed on 397 of 420 numbers, against 410 of 420 without the skill. In `bread_full_list_skill` they counted 17 titles, while the file has 18 slides with one.
- Don't compare building times: 6, 15 and 5 were built at once. The 15 and the last 5 used an image built anew from the same recipe, with the main versions fixed.
- `bread_middle_list_skill` says "stopped": Claude had finished, but a search command it left in the background kept its container open, so it was closed by hand. The presentation is complete, and its time leaves out that wait.

## All numbers

| Average per presentation | List, without | List, with skill | Plain, without | Plain, with skill | Pairs: more / fewer / same | Clearly apart |
| --- | --- | --- | --- | --- | --- | --- |
| Slides | 18.4 | 18.3 | 14.7 | 15.7 | 14 / 6 / 10 | 0 of 10 |
| Words per slide | 66.5 | 63.4 | 71.7 | 68.2 | 9 / 21 / 0 | 2 of 10 |
| Words per title | 6.4 | 5.9 | 8.5 | 6.5 | 2 / 27 / 1 | 5 of 10 |
| Words of speaker notes per slide | 84.9 | 76.0 | 49.6 | 49.7 | 13 / 17 / 0 | 1 of 10 |
| Bullet points per slide | 0.8 | 0.7 | 0.3 | 0.3 | 13 / 12 / 5 | 0 of 10 |
| Title size, points | 30.3 | 33.1 | 30.1 | 35.7 | 28 / 0 / 2 | 6 of 10 |
| Body size, points | 18.8 | 19.5 | 19.3 | 16.8 | 7 / 15 / 8 | 3 of 10 |
| Share of text below 14 points, % | 4.4 | 5.7 | 7.9 | 7.7 | 17 / 12 / 1 | 3 of 10 |
| Different text sizes | 13.1 | 14.2 | 9.7 | 13.9 | 23 / 4 / 3 | 4 of 10 |
| Titles that make a statement, % | 57.1 | 52.1 | 82.8 | 78.3 | 8 / 17 / 5 | 3 of 10 |
| Icons | 4.7 | 7.1 | 0.2 | 16.3 | 26 / 1 / 3 | 6 of 10 |
| Diagrams | 3.3 | 3.6 | 3.9 | 4.4 | 14 / 5 / 11 | 1 of 10 |
| Slides that start a new part | 2.1 | 2.2 | 0 | 0 | 3 / 2 / 25 | 0 of 10 |
| Slides with text in boxes | 3.3 | 4.5 | 1.2 | 6.3 | 24 / 4 / 2 | 4 of 10 |
| Photos | 3 | 2.9 | 3 | 3.2 | 3 / 3 / 24 | 0 of 10 |
| Charts | 2 | 2 | 3.1 | 2.9 | 4 / 6 / 20 | 0 of 10 |
| Tables | 1.3 | 1.2 | 3.4 | 1.6 | 1 / 16 / 13 | 2 of 10 |
| Slides with a dark background | 3.1 | 4.5 | 0.9 | 2.1 | 25 / 2 / 3 | 5 of 10 |
| Slides with only text | 4.1 | 2.5 | 1.5 | 0.1 | 3 / 20 / 7 | 3 of 10 |
| Slides with a line under the title | 0.1 | 0 | 0.1 | 0 | 0 / 3 / 27 | 0 of 10 |
| Slides with a color stripe | 1.3 | 0.3 | 0.1 | 0 | 2 / 5 / 23 | 0 of 10 |
| Slides with a beige background | 0 | 0 | 0 | 0 | 0 / 0 / 30 | 0 of 10 |
| Slides with a large figure, such as 670× | 1.5 | 2.4 | 0.6 | 3.7 | 23 / 3 / 4 | 4 of 10 |
| PowerPoint sections | 0.8 | 4.1 | 0 | 4.6 | 28 / 0 / 2 | 7 of 10 |
| Times the builder looked at its slides | 7.7 | 7.3 | 6.4 | 5.3 | 12 / 18 / 0 | 2 of 10 |
| Building time, minutes | 6.8 | 6.8 | 4.4 | 4.2 | 10 / 17 / 3 | 1 of 10 |
| Building cost, dollars | 1.6 | 1.7 | 1.1 | 1.1 | 20 / 10 / 0 | 0 of 10 |

## By system prompt

| Average per presentation | full, without | full, with | middle, without | middle, with | basic, without | basic, with |
| --- | --- | --- | --- | --- | --- | --- |
| Slides | 16.6 | 17.1 | 16.7 | 16.9 | 16.3 | 17 |
| Words per slide | 65.9 | 64.5 | 71.6 | 67.4 | 69.8 | 65.5 |
| Words per title | 7.7 | 6.3 | 7.1 | 6.0 | 7.6 | 6.3 |
| Words of speaker notes per slide | 68.6 | 61.4 | 68.1 | 62.4 | 65.1 | 64.6 |
| Bullet points per slide | 0.4 | 0.5 | 0.8 | 0.4 | 0.4 | 0.5 |
| Title size, points | 30.6 | 34.6 | 29.6 | 34.8 | 30.4 | 33.8 |
| Body size, points | 18.8 | 18.0 | 18.8 | 18.4 | 19.6 | 18.0 |
| Share of text below 14 points, % | 5.0 | 8.7 | 8.3 | 5.6 | 5.2 | 5.8 |
| Different text sizes | 11.3 | 13.5 | 10.8 | 14.5 | 12.1 | 14.2 |
| Titles that make a statement, % | 70.1 | 68.2 | 70.8 | 63.6 | 69 | 63.9 |
| Icons | 2.6 | 9.7 | 2.6 | 12.2 | 2.1 | 13.2 |
| Diagrams | 3.7 | 4.9 | 3.8 | 3.4 | 3.3 | 3.7 |
| Slides that start a new part | 1.1 | 1.2 | 1 | 1 | 1.1 | 1.1 |
| Slides with text in boxes | 2.2 | 4.3 | 2.2 | 6.2 | 2.3 | 5.6 |
| Photos | 3 | 2.9 | 3 | 3.3 | 3 | 3 |
| Charts | 2.8 | 2.6 | 2.2 | 2.3 | 2.6 | 2.4 |
| Tables | 2.5 | 1.3 | 2.3 | 1.5 | 2.3 | 1.4 |
| Slides with a dark background | 1.8 | 3.2 | 2.1 | 3.2 | 2.1 | 3.4 |
| Slides with only text | 2.8 | 1 | 3.4 | 1.3 | 2.3 | 1.6 |
| Slides with a line under the title | 0.1 | 0 | 0.1 | 0 | 0.1 | 0 |
| Slides with a color stripe | 0.2 | 0 | 1.9 | 0.1 | 0.1 | 0.3 |
| Slides with a beige background | 0 | 0 | 0 | 0 | 0 | 0 |
| Slides with a large figure, such as 670× | 0.7 | 3.4 | 1.2 | 2.8 | 1.2 | 3 |
| PowerPoint sections | 0.8 | 4.4 | 0.4 | 4.3 | 0 | 4.4 |
| Times the builder looked at its slides | 7 | 6.6 | 6.9 | 6.7 | 7.2 | 5.6 |
| Building time, minutes | 5.5 | 5.2 | 5.5 | 5.9 | 5.8 | 5.4 |
| Building cost, dollars | 1.3 | 1.4 | 1.3 | 1.4 | 1.4 | 1.4 |

## Title font and tool

| Presentation | Title without | Title with | Built with the skill, using | Opened the skill |
| --- | --- | --- | --- | --- |
| volcanoes, list, full | Calibri 32 | Calibri 34 | python-pptx | yes |
| volcanoes, list, middle | Georgia 30 | Cambria 34 | python-pptx | yes |
| volcanoes, list, basic | Georgia 30 | Calibri 36 | python-pptx | yes |
| volcanoes, plain, full | Georgia 30 | Cambria 36 | PptxGenJS and the theme script | yes |
| volcanoes, plain, middle | Georgia 30 | Cambria 34 | PptxGenJS and the theme script | yes |
| volcanoes, plain, basic | Georgia 30 | Cambria 34 | PptxGenJS and the theme script | yes |
| bread, list, full | Georgia 30 | Georgia 32 | python-pptx | yes |
| bread, list, middle | Georgia 30 | Cambria 32 | python-pptx | yes |
| bread, list, basic | Georgia 32 | Cambria 34 | python-pptx | yes |
| bread, plain, full | Georgia 30 | Cambria 36 | PptxGenJS and the theme script | yes |
| bread, plain, middle | Georgia 28 | Cambria 36 | PptxGenJS and the theme script | yes |
| bread, plain, basic | Georgia 30 | Cambria 36 | PptxGenJS and the theme script | yes |
| jazz, list, full | Georgia 30 | Cambria 32 | python-pptx | yes |
| jazz, list, middle | Georgia 30 | Cambria 34 | python-pptx | yes |
| jazz, list, basic | Georgia 30 | Georgia 30 | PptxGenJS and the theme script | yes |
| jazz, plain, full | Calibri 32 | Cambria 36 | PptxGenJS and the theme script | yes |
| jazz, plain, middle | Georgia 28 | Cambria 38 | PptxGenJS and the theme script | yes |
| jazz, plain, basic | Georgia 30 | Cambria 34 | PptxGenJS and the theme script | yes |
| saving, list, full | Georgia 30 | Cambria 32 | python-pptx | yes |
| saving, list, middle | Georgia 30 | Cambria 34 | python-pptx | yes |
| saving, list, basic | Cambria 28 | Georgia 30 | python-pptx | yes |
| saving, plain, full | Calibri 32 | Cambria 36 | PptxGenJS and the theme script | yes |
| saving, plain, middle | Georgia 30 | Cambria 36 | PptxGenJS and the theme script | yes |
| saving, plain, basic | Georgia 32 | Cambria 36 | PptxGenJS and the theme script | yes |
| sleep, list, full | Georgia 30 | Cambria 36 | python-pptx | yes |
| sleep, list, middle | Georgia 30 | Cambria 34 | PptxGenJS and the theme script | yes |
| sleep, list, basic | Georgia 32 | Georgia 32 | python-pptx | yes |
| sleep, plain, full | Georgia 30 | Cambria 36 | PptxGenJS and the theme script | yes |
| sleep, plain, middle | Georgia 30 | Cambria 36 | PptxGenJS and the theme script | yes |
| sleep, plain, basic | Calibri 30 | Cambria 36 | PptxGenJS and the theme script | yes |

## Files

| Where | What |
| --- | --- |
| `results/TOPIC/` | One folder per presentation, as in the first series, and a table per topic |
| `comparison.csv` | Every number of all 60 presentations, 30 with the skill and 30 without |
| `TABLES.md` | The tables above, as `compare.py` writes them |
| `before-after-*.png` | The pictures above. The two without a prompt in the name are the full prompt |
| `scripts/setup.sh` | Gets a fresh machine ready and runs the check |
| `scripts/changed/` | The files that differ from the first series, and the new `rules.py`, `compare.py`, `sheets.py` and `check_skill.py` |
| `scripts/skill-image/` | The image's recipe, the copy of the skill (Apache 2.0 license, without its `office/schemas`), and `versions.txt` with every program version in the image |
| `scripts/check-output.txt` | What the check without a real model showed |

**To run it again,** you need a container setup and a few helpers that aren't published: `bash scripts/setup.sh` on a fresh machine, then `~/slide-run/scripts/batch.py`. `python3 compare.py ~/slide-run/experiment-kit` renews `TABLES.md` and `comparison.csv`. The text of this README is written by hand.

## Cost

$59.48 at API prices: $42.06 for the builders and $17.42 for the judges. The 30 without the skill were $56.75. One set of judges (sleep, plain, basic) was stopped halfway and asked again; the stopped ones are not in this sum.
