# How Claude makes PowerPoint slides, with and without a skill

An experiment with 60 presentations, made by Claude Opus 5.6 on 22 and 23 December 2026. This paper is also a [PDF](research.pdf).

It replaces our [first paper](first-version/), which covered only the 30 presentations without the skill. [Part 1](#part-1-setup-and-how-it-ran) explains the setup and how it ran. [Part 2](#part-2-results-and-analysis) gives the results and what they mean.

> **Who wrote and checked this.** Claude Opus 5.6 built the presentations, judged them, and wrote this paper. No person has checked the counts, or the facts on the slides. The numbers can be recomputed from the published files.

## Short version

We asked Claude for presentations and never said how they should look. We changed the topic, the system prompt, the task, and whether Claude had Anthropic's [PowerPoint skill](https://github.com/anthropics/skills/tree/main/skills/pptx), a folder of instructions and scripts that Claude can open.

1. **The skill clearly changes the look.** Titles become larger and shorter, and slides get many more icons, large figures and text in boxes.
2. **It works best when the task says little.** With a plain task, 10 of 27 measures changed beyond doubt. With a task that lists what to include, only 3 did.
3. **The system prompt made no difference we could detect,** with or without the skill.
4. **The skill swaps one sameness for another.** In 12 of 15 plain presentations with the skill, slide 2 shows icons in colored circles. Without it, none does.
5. **The look changes, but the content hardly does.** The number of slides, the amount of text, the examples and the quotations stay nearly the same.
6. **We no longer say that Georgia and Calibri are Claude's own default.** They are what it used here, but the fonts installed on our machines may have steered it.
7. **We never measured quality.** We know what the skill changes, not whether people like it better.

![The same slide about bread in four versions: plain and with the list, without and with the skill.](figures/four-ingredients.jpg)
*Figure 1. The same slide of the bread presentation in four versions.*

---

# Part 1. Setup and how it ran

## The design

| What we changed | Versions |
|---|---|
| Topic | how volcanoes erupt; how bread is made; how jazz began; how saving and interest work; how sleep works |
| System prompt | **full:** Claude Code's own, 886 words. **middle:** ours, about 270 words on working carefully. **basic:** "You are a helpful assistant." None of them mentions style. |
| Task | **plain:** one topic, at most 20 slides. **list:** the same, plus 18 items to include, such as an agenda, two charts, icons and sources |
| Skill | without, with |

That gives 5 × 3 × 2 × 2 = 60 combinations, each built once. The two halves are 30 pairs: same topic, system prompt and task, once without the skill and once with it. The exact texts are in [`scripts/material`](../scripts/material/), and [the first paper](first-version/README.md#the-design) prints them in full.

## How one presentation was made

1. **Building.** Claude Opus 5.6 worked at high effort in Claude Code, in a sealed container without internet. It didn't see any other presentation.
2. **Measuring.** Scripts read sizes, fonts, colors, words, charts and tables from the PowerPoint file and the slide pictures.
3. **Judging.** Three separate Claude Opus 5.6 judges looked at the slide pictures and answered [six questions](../JUDGE-QUESTIONS.md) with counts, such as the number of icons. They gave no opinions and weren't told which version they saw. If at least two gave the same number, it counts. Otherwise the middle one does.

## How it ran

| | Without the skill | With the skill |
|---|---|---|
| Presentations | 30 | 30 |
| Slides | 496 | 510 |
| Cost at API prices | 56.75 dollars | 59.48 dollars |
| Numbers on which all three judges agreed | 410 of 420 | 397 of 420 |

**What went well.** All 60 were finished. All 30 builders with the skill opened it by themselves as their first step. The builders were sealed off from each other.

**What went wrong.**
- **A task text changed at the start.** Three volcano builders tried to go online, so we added a sentence about the missing internet and built those three again for 4.70 dollars. The old ones are kept and not counted.
- **The skill came with extra programs.** It expects some that the first setup didn't have, including one with ready-made icons. We added them. So we compare "skill plus its programs" with "neither".
- **The plain task lacks more than the list.** It also leaves out the audience, the installed tools and the photos. We can't say which of these caused a difference between the tasks.
- **Two counting rules were missing.** Judges counted several drawings on one slide in different ways, so we draw no conclusion about diagrams. Icons inside step diagrams weren't counted, so the real number of icons is higher.

---

# Part 2. Results and analysis

## 1. The skill changes the look, mostly in the plain task

![Eight small charts, each with the average without and with the skill for the two tasks.](figures/changes.png)
*Figure 2. Averages per presentation. Each point is the average of 15. Each chart has its own scale. Those on text size and on words per title don't start at zero.*

With the plain task, 10 of 27 measures changed so clearly that chance is very unlikely, even after correcting for testing many things at once:

- **Titles** are larger and shorter.
- **Icons, text in boxes and large figures** such as "670×" went up a lot.
- **Tables and slides with only text** went down.
- **Body text** got smaller, and there are more different text sizes.
- **PowerPoint sections,** which group slides in the side panel, are now always there.

With the list, only three hold up: larger titles, more dark slides, and sections. Icons just miss the mark.

**Why the difference?** Our reading is that a list already settles what goes on the slides, so less is left for the skill to decide. The tools point the same way. The skill recommends the program PptxGenJS, and all 15 plain builders used it. With the list, 13 of 15 used python-pptx. We didn't test this explanation.

## 2. Claude follows the skill's advice only in part

Each cell counts presentations out of 15.

| The skill's advice | Plain, without → with | List, without → with |
|---|---|---|
| Titles of at least 36 points | 0 → 12 | 0 → 2 |
| Body text of 14 to 16 points | 0 → 9 | 0 → 0 |
| Cambria is a safe title font, Georgia isn't | Cambria 0 → 15 | Cambria 1 → 9 |
| Dark title slide | 10 → 12 | 11 → 15 |
| Dark ending (one of the last two slides) | 3 → 14 | 3 → 14 |
| Don't default to blue | main color blue: 6 → 0 | main color blue: 9 → 1 |

The skill also warns against lines under titles, stripes and beige backgrounds as signs of AI-made slides. Those were already rare without it, so this advice had little to change.

Other work finds the same pattern. In Skill-Use, a benchmark of how well models work with skills, even the best model reached 0.613 out of 1, and following a skill's instructions was a weak point [2].

## 3. The skill brings its own sameness

![Slide 2 of the 15 plain presentations, without the skill above and with it below.](figures/second-slides.jpg)
*Figure 3. Slide 2 of all 15 plain presentations. The upper three rows are without the skill, the lower three with it. Each column is a topic.*

Without the skill, the presentations look alike in one way: Georgia titles on white. With it, they look alike in another: Cambria titles, a dark opening and icons in colored circles. The skill gives circled icons as an example, and 12 of 15 builders used it on slide 2.

Colors are the exception. The main color now depends more on the topic. For example, all three plain sleep presentations turned from blue or teal to violet.

## 4. The content stays the same

- **Amount:** the number of slides, words per slide, charts and photos barely change.
- **Wording:** two presentations on the same topic and task are as similar with the skill as without it: 0.52 against 0.53 with the list, and 0.49 both times for the plain task. Here 1 means the same words equally often, and different topics score 0.04.
- **Quotations:** separate builders pick the same ones. With the list, all 6 volcano presentations quote "Vancouver! Vancouver! This is it!", and 5 of 6 on sleep quote the same line from *Macbeth*.
- **Examples:** all 12 saving presentations use 1,000 dollars and 30 years. All 12 on volcanoes compare magma with a fizzy drink.
- **Sources:** 12 of 15 plain presentations have no sources slide, with or without the skill. With the list, which asks for sources, all have one.

The skill also doesn't stop a misleading chart. Two volcano presentations, one without the skill and one with it, draw bars on a scale where each step is ten times the last. Both say so in small print, but rhyolite lava, ten million times stiffer than honey, gets a bar only eight times as long (`volcanoes_basic_plain`, [slide 9](../results/volcanoes/volcanoes_basic_plain/slides/slide-09.png), and `volcanoes_full_plain_skill`, [slide 7](../skill-series/results/volcanoes/volcanoes_full_plain_skill/slides/slide-07.png)).

## 5. The task matters most, the system prompt not at all

![Bars with the share of the differences explained by task, skill, topic and system prompt.](figures/causes.png)
*Figure 4. How much of the differences between presentations each choice explains, averaged over the measures.*

The task explains 28% of the differences, the skill 15%, the topic 11%, and the system prompt 1.3%. If we shuffle the names of the system prompts at random, they "explain" 1.5%. So the prompts did no more than chance.

This holds for three prompts that say nothing about style. A system prompt that does describe a style could work well. We haven't tested that.

## 6. The fonts may come from our setup

Our first paper called Georgia titles and Calibri text part of Claude's default look. That was too strong. All 60 builders listed the installed fonts in their first command. Our containers had no Georgia, Calibri or Cambria, but they did have free stand-ins of the same width: Gelasio, Carlito and Caladea.

Claude did pass over other installed fonts, such as Open Sans, Roboto, Lato and Montserrat, so the setup didn't force the choice. But without a test on a machine without the stand-ins, nobody can say how much is Claude and how much is our setup. The same doubt applies to Cambria, although the skill recommends that one itself.

## What is good and what is bad

| | Good | Bad |
|---|---|---|
| **Slides without the skill** | Tidy, readable, consistent | Plain. White, similar, and with many tables |
| **Slides with the skill** | More visual, shorter titles, almost no text-only slides in the plain task | Smaller body text in the plain task, and the same circled icons again and again |
| **Both** | Every presentation keeps to 20 slides. Charts can be edited | About 67 words per slide, few sources unless asked, repeated examples |
| **The experiment** | Every combination built, builders sealed off, all raw data here | One build each, no person checked it, quality not measured |

## How far to trust this

- **One build per combination.** Small differences can be chance.
- **Five topics that all explain something,** in English, with one model at one effort level. A sales pitch may look different.
- **The judges are the same model as the builder,** so their agreement doesn't prove that they are right. A study of nine judge models from seven families found that together they were worth only about two independent ones, because they make the same mistakes [3].
- **Some measures are weak.** Diagram counts can't be compared, and the "lowest contrast" values below 3 are script errors. We use neither.
- **The slide pictures show the stand-in fonts.** In PowerPoint, the slides look slightly different.

A larger test did measure results. In SkillsBench, tasks solved rose from 33.9% to 50.5% with well-made skills [1]. That is about solving tasks, not about how slides look.

---

# What to do next

**If you make slides with Claude**
1. Use the skill if you want more visual slides, and keep the task short so that it has room to work.
2. Say what you want in the task. It mattered more than anything else we changed.
3. Ask for sources, and check the facts and the charts.
4. If you don't want icons in circles on slide 2, say so.

**For the next experiment**
1. **Build each combination three times** and drop the three system prompts.
2. **Test the fonts** on a machine without the stand-ins.
3. **Change one thing at a time.** Give the plain task the audience, tools and photos too.
4. **Use one judge that names the slides.** Judge 1 alone matched the final number in 828 of 840 cases.
5. **Write fixed rules** for counting drawings and icons.
6. **Ask people which slides they prefer.**

---

# Check it yourself

| File | What it holds |
|---|---|
| [`numbers.csv`](numbers.csv) | One row per presentation, with all 27 measures |
| [`comparisons.csv`](comparisons.csv) | Averages, tests and shares for every measure |
| [`analysis.py`](analysis.py) | Makes both from [`comparison.csv`](../skill-series/comparison.csv) |
| [`extra_counts.py`](extra_counts.py) | Recounts fonts, colors, repeated phrases and text similarity from the presentations |
| [`figures.py`](figures.py), [`build_pdf.py`](build_pdf.py) | Draw the charts and make the PDF |
| [Results without](../results/) and [with the skill](../skill-series/results/) | Every presentation, slide picture, judge answer and full record |

What we counted by looking at the slides ourselves: the circled icons on slide 2, the sources slides, and the misleading charts.

**Testing the skill and the task.** For each of 15 pairs we take the difference $d_i$. If the skill had no effect, each difference could just as well have the opposite sign $s_i$. So we try all 32,768 combinations of signs and count how many give an average at least as far from zero:

```math
p = \frac{1}{2^{15}} \sum_{s \in \{-1,1\}^{15}} \mathbf{1}\left[ \left|\frac{1}{15}\sum_{i=1}^{15} s_i d_i\right| \ge \left|\frac{1}{15}\sum_{i=1}^{15} d_i\right| \right]
```

For the system prompt we shuffle the three names within each of the 20 groups that differ only in the prompt.

**Correcting for many tests.** With 27 measures, some would look special by chance. We sort the results from smallest to largest, $p_{(1)} \le \dots \le p_{(27)}$, and count one as clear only if it stays below 0.05 after Holm's correction:

```math
\tilde{p}_{(k)} = \max_{j \le k} \, \min\left(1, (27 - j + 1)\, p_{(j)}\right)
```

**Share explained.** For each choice, we divide the variation between its group averages by the total variation, where $n_g$ is the size of group $g$:

```math
\eta^2 = \frac{\sum_g n_g (\bar{x}_g - \bar{x})^2}{\sum_i (x_i - \bar{x})^2}
```

# Sources

1. Li et al., [SkillsBench](https://arxiv.org/abs/2602.12670), 2026.
2. Han et al., [Skill-Use](https://arxiv.org/abs/2608.04828), 2026.
3. Kohli, [Nine Judges, Two Effective Votes](https://arxiv.org/abs/2605.29800), 2026.
4. Anthropic, [the PowerPoint skill](https://github.com/anthropics/skills/tree/main/skills/pptx), Apache 2.0 license. We used the copy in [`skill-image/pptx`](../skill-series/scripts/skill-image/pptx/).

Photos on the slides: Carol M. Highsmith Archive, Library of Congress. The mural in the jazz presentations is by Randy Spicer.
