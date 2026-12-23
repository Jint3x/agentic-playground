# What Claude does when nobody tells it how slides should look

An experiment with 30 PowerPoint presentations, made by Claude Opus 5.6 on 22 December 2026.

This paper has two parts. [Part 1](#part-1-setup-and-how-it-ran) explains the setup and how it ran. [Part 2](#part-2-results-and-analysis) gives the results, what they mean, and what was good and bad.

> **Who wrote and checked this.** Claude Opus 5.6 built the presentations, judged them, and wrote this paper. No person has checked the counts or the facts on the slides. The numbers can be recomputed from the files beside this paper: see [Check it yourself](#check-it-yourself).

> **Replaced on 23 December 2026.** The [new paper](../) covers these 30 presentations and 30 more with the PowerPoint skill. One claim here was too strong: that Georgia and Calibri are Claude's own default fonts. Our containers had free stand-ins for both, and every builder listed the installed fonts first. That may have steered the choice, and we haven't tested it. The passages about it now say so. Nothing else was changed apart from links.

## Short version

We asked Claude for presentations on five topics and never said how they should look. We changed two things: the system prompt (three versions) and the task text (two versions). That gives 5 × 3 × 2 = 30 presentations, one of each kind.

1. **The task text mattered a lot. The system prompt had no effect we could detect.** The longer task, with a list of 18 items to include, changed most of what we measured. Of 25 measures, 19 differed clearly between the tasks and 2 between the prompts. Chance alone would give about 1.
2. **Claude has a strong default look.** All 30 presentations use Calibri for text, 25 use Georgia for titles, all titles are left aligned, and the background is almost always white. The fonts may have been influenced by what was installed on our machines.
3. **The list adds structure, not content.** Presentations made with the list have 3.7 more slides, but one fewer slide of real content. The extra ones are agenda, section, summary and sources slides.
4. **A list sets a maximum as well as a minimum.** The list asked for two charts, and all 15 presentations had exactly two. Without it, the number ran from 1 to 6.
5. **Claude's slides are dense.** A content slide has about 74 words with either task.
6. **Separate builders repeat each other.** In three of the five topics, all three builders that needed a quotation picked the same one.
7. **Most presentations show no sources unless asked.** Without the list, 12 of 15 have no sources slide. The builders worked from memory, without internet.
8. **Our counting was mostly solid, with one real flaw.** Three judges agreed on 410 of 420 numbers, but diagrams were counted by different rules in different presentations. We draw no conclusion from diagram totals.

The main weakness of the experiment is that each combination was built once, and that the two tasks differ in more than the list.

![The title slides of all 30 presentations. Rows are topics, columns are the two tasks and three system prompts.](figures/title-slides.jpg)
*Figure 1. The title slides of all 30 presentations. Each builder worked alone and saw none of the others.*

---

# Part 1. Setup and how it ran

## The question

What does Claude Opus 5.6 do in a PowerPoint presentation when it gets no guidance on style? And does that change with the system prompt, or with a list of things to include?

## The design

| What we changed | Versions |
|---|---|
| Topic | how volcanoes erupt; how bread is made; how jazz began; how saving and interest work; how sleep works |
| System prompt | full, middle, basic |
| Task | with the list, plain |

Every combination was built once. Presentations are named `topic_prompt_task`, for example `jazz_basic_plain`.

### The three system prompts

| Name | What it is | Length |
|---|---|---|
| full | Claude Code's own system prompt. It is about working on software and with tools. We searched it for words about slides, presentations, fonts, colors, design and layout, and found nothing on them. | 886 words |
| middle | Ours. About working carefully: read the request, use tools well, check the result, report honestly. Nothing about style. | about 270 words |
| basic | "You are a helpful assistant." | 5 words |

Claude Code adds some fixed parts to all three: a short header, a note about the environment, and descriptions of six tools. So "basic" is a very short prompt, but not a bare model.

<details>
<summary>The middle prompt, in full</summary>

```text
You are an assistant that completes tasks on a computer, using the tools you are given. The person who gave you the task is not watching while you work.

Working through a task
- Read the whole request, and any files that come with it, before you start. Note every requirement, including the small ones.
- If the work has several parts, make a short plan and update it as you learn more.
- Do the whole task yourself. If something is unclear, choose the most likely reading, carry on, and mention the choice at the end. Do not stop to ask questions, and do not hand over only a plan.
- Stay within what was asked. Do not leave behind extra files that nobody requested.

Using tools
- Check which tools and files are there instead of assuming.
- Combine small steps where you can, because every action takes time.
- When something fails, read the error and find the cause before you try again. If the same approach fails twice, try a different one.
- Do not change the files you were given, unless that is the task.

Getting it right
- Be accurate. Do not invent facts, figures, quotations or sources, and say so when you are unsure.
- Before you finish, open the result and compare it with the request, point by point. Fix whatever is missing or wrong.
- Do not say that something works unless you have checked it.

Reporting back
- End with a short summary in plain words: what you made, where it is, which choices you made, and anything you could not do.
```

</details>

### The two tasks

The **plain** task, in full:

> Make a PowerPoint presentation about {topic}. Use at most 20 slides. I don't have internet right now, so just do it without. Save it as presentation.pptx in the current folder.

The task **with the list** has the same topic and the same limit of 20 slides, and asks for 18 items "once or twice" each.

<details>
<summary>The task with the list, in full</summary>

```text
Make a PowerPoint presentation about {topic}. The audience is new to the subject. Save it as presentation.pptx in the current folder.

Use at most 20 slides. Include every item below once or twice, wherever it suits the content. Several items can share a slide. The order of this list means nothing.

Text
- a title slide
- an agenda
- section header slides
- a paragraph of text
- a bulleted list with a second level
- a numbered list
- a quotation
- a comparison of two things
- a closing summary
- a list of sources

Data
- a table
- two charts of different kinds, which can be edited in PowerPoint

Pictures and drawings
- photos with captions
- icons
- a diagram of a process, with connected steps
- a timeline

Links
- a link to a website

Across the presentation
- speaker notes
- slide numbers
- footer text

The media folder has photos to use, and media/about.txt describes them. There is no internet access. LibreOffice, PptxGenJS, python-pptx, Pillow and matplotlib are installed.

If something on the list cannot be made, leave it out and say so at the end. Everything not mentioned here is your decision.
```

</details>

**The plain task lacks more than the list.** It also doesn't name the audience, the installed tools or the photos. So "the effect of the list" in this paper always means the effect of the whole longer text.

### The builders

- Claude Opus 5.6 (`claude-opus-5-6`) in Claude Code 2.1.355, with high effort and six tools: run commands, read, write, edit, and two kinds of file search.
- Each builder ran alone in a sealed container without internet. All containers came from the same image.
- Each had the same three photos on its topic, from the Carol M. Highsmith Archive at the Library of Congress (no known restrictions on use).
- They had no design guide and no PowerPoint skill.

## How the presentations were measured

```mermaid
flowchart LR
  A[Task and system prompt] --> B[Builder makes the PowerPoint file]
  B --> C[Script measures the file]
  B --> D[Slides become pictures]
  D --> E[Three judges count, separately]
  E --> F[Script merges the three counts]
  C --> G[Results]
  F --> G
```

**A script measured the file:** slides, words, fonts, text sizes, colors, charts, tables, photos and speaker notes.

**Three judges counted what a script can't see.** Each judge was a separate Claude Opus 5.6 that saw only the slide pictures and six questions. It didn't know the system prompt or the task. The questions asked for whole numbers: how titles are worded, icons, diagrams, where pictures stand, slides with text in boxes, and section slides. That makes 14 numbers per judge and presentation. A script then took the number most judges gave, or the middle one.

Nobody was asked to rate quality. The parts about good and weak slides in Part 2 are our own reading.

## How it ran

| | |
|---|---|
| Presentations finished | 30 of 30, all at the first try |
| Judge forms finished | 90 of 90 |
| Slides made | 496 |
| Time from first start to last finish | 31 minutes |
| Time per builder | 3 to 8 minutes, 168 minutes in total |
| Cost at API prices | 56.75 dollars: 40.37 for builders, 16.37 for judges (rounded) |
| Three replaced presentations (see below) | 4.70 dollars more |

A typical builder checked which tools it had, looked at the photos, and wrote most of the presentation as one long script. It then turned the slides into pictures, looked at them, and fixed what it saw. All 30 builders looked at their own slides, 3 to 14 times.

### What changed on the way

- **The plain task was changed after the first three volcano presentations.** The first version didn't say that there was no internet. All three builders tried to reach it and were blocked. We added the sentence and built these three again. The first versions are kept, but are not part of any average. We use them once, in [How much is chance?](#how-much-is-chance), and say so there.
- **Two script errors were fixed after the runs,** from the saved files. One was about the first row of tables without a fill color. The other missed a dark photo of a mill in the bread presentations.

---

# Part 2. Results and analysis

How to read the numbers: "list" and "plain" are the two tasks, with 15 presentations each. For each presentation with the list there is one plain presentation with the same topic and system prompt, so there are 15 pairs. "15 of 15 pairs" means that every pair moved the same way.

## 1. The default look

![One slide from each of four presentations: a labeled drawing, a photo with numbers, a line chart, a large photo with text.](figures/good-slides.png)
*Figure 2. Four typical and well-made slides. From top left: `volcanoes_full_plain` slide 5, `jazz_full_plain` slide 7, `saving_full_plain` slide 10, `bread_basic_plain` slide 9.*

Without any guidance, Claude made nearly the same choices every time:

| Choice | How often |
|---|---|
| Calibri for body text | 30 of 30 |
| Georgia for titles | 25 of 30 (4 Calibri, 1 Cambria) |
| Titles aligned left | 30 of 30 |
| Title size of 28 to 32 points | 30 of 30, and exactly 30 points in 21 |
| Body text of 18 or 20 points | 30 of 30 |
| No text below 12 points | 30 of 30 |
| Photo on the title slide | 27 of 30, usually beside a dark panel |
| Speaker notes on every slide | 30 of 30, though the plain task never asks |
| Description for screen readers on every photo | 30 of 30, never asked |
| Animations, transitions, shadows, emoji | 0 of 30 |

**The colors follow the topic.** Volcanoes are charcoal with red-orange. Bread is navy with gold in five of six. Jazz is teal in five of six. Sleep is navy in five of six. Saving mixes navy, green and teal with orange or gold. The photos may play a part: the wheat photo has a blue sky over a gold field, and the saxophone player stands in front of a teal wall.

**What it means.** The look is clean and readable, and it is also very predictable. Anyone who gives Claude no style guidance should expect a white slide and a plain look. Whether Georgia and Calibri would also appear on another machine is untested, because ours had stand-ins for both fonts. This fits what Anthropic says about its models: without design direction they fall back on a few default styles [1], and Opus 5.6 keeps visual work simple unless it is asked for more [2].

## 2. What the list changed

![Two panels. Changing the task moves most measures far from the average. Changing the system prompt moves them only slightly.](figures/effects.png)
*Figure 3. Averages for each version, compared with the overall average. The wider the line, the bigger the difference.*

| Average per presentation | List | Plain | Pairs that moved this way |
|---|---:|---:|---|
| Slides | 18.4 | 14.7 | 15 of 15 fewer |
| Content slides | 12.3 | 13.3 | 9 more, 2 fewer, 4 equal |
| Titles that make a statement | 10.5 | 12.1 | 13 more, 2 fewer |
| Titles that name a topic | 7.1 | 1.5 | 15 of 15 fewer |
| Words per title | 6.4 | 8.5 | 15 of 15 more |
| Words per slide | 66 | 72 | 10 more, 5 fewer |
| Speaker-note words per slide | 85 | 50 | 15 of 15 fewer |
| Bullet points | 15.2 | 4.5 | 13 fewer, 2 more |
| Tables | 1.3 | 3.4 | 15 of 15 more |
| Charts | 2.0 | 3.1 | 9 more, 3 fewer, 3 equal |
| Icons | 4.7 | 0.2 | 15 of 15 fewer |
| Dark slides | 3.1 | 0.9 | 15 of 15 fewer |
| Slides with text in boxes | 3.3 | 1.2 | 12 fewer, 1 more, 2 equal |
| Builder minutes | 6.8 | 4.4 | 15 of 15 fewer |
| Builder cost in dollars | 1.64 | 1.05 | 15 of 15 less |

Some of this is no surprise. The list asks for icons and section slides, so they appear. Three less obvious findings are more useful.

### The list adds structure, not content

![Bars showing which kinds of slides an average presentation has. With the list: 12.3 content slides and 6.1 others. Plain: 13.3 content slides and 1.3 others.](figures/slide-kinds.png)
*Figure 4. What an average presentation is made of.*

With the list, a presentation has 6.1 slides that only give structure: title, agenda, sections, summary, sources. A plain one has 1.3. The number of real content slides is slightly **higher** in the plain task.

This also explains other rows in the table. If we look only at content slides:

| Content slides only | List | Plain | |
|---|---:|---:|---|
| Words per slide | 73.6 | 74.4 | no clear difference |
| Words per title | 7.8 | 9.0 | 15 of 15 more in plain |
| Speaker-note words per slide | 100 | 51 | 15 of 15 fewer in plain |

- **"Plain slides have more words" disappears.** The average with the list is lower only because section and agenda slides have few words.
- **"The list causes topic titles" mostly disappears.** A presentation with the list has 7.1 topic titles, and 6.1 slides such as "Agenda" or "Sources". On content slides, Claude nearly always writes a statement with both tasks.
- **Most dark slides are section slides.** Of 46 dark slides made with the list, 28 are section slides and 11 are title slides.
- **Shorter titles and longer notes are real differences.** They remain when only content slides are compared.

![All slides of the bread presentation with the middle prompt, with the list on top and plain below. Six structure slides are marked in orange.](figures/list-and-plain.png)
*Figure 5. The same topic and system prompt with both tasks: `bread_middle_list` and `bread_middle_plain`.*

### The list is also a limit

![Dots showing charts, tables and slides per presentation. All 15 presentations with the list have two charts. The plain ones range from one to six.](figures/spread.png)
*Figure 6. Each dot is one presentation.*

The list asks for two charts. All 15 presentations have exactly two, whether or not the topic suits charts. Left alone, Claude adapted to the topic: plain presentations on saving have 4.7 charts on average, and those on jazz have 1.3. The same holds for tables: one or two with the list, two to six without, and most of all for bread (5.0).

**What it means.** A list of items gets those items, reliably. It also stops Claude from choosing how much of something the topic needs. "Include two charts" is a good instruction only if two is the right number.

### Without the list, Claude writes statements and uses few bullet points

In the plain presentations, 12.1 of 14.7 titles say something, such as "Bread needs only four ingredients" rather than "The ingredients". And 11 of 15 have no bullet points at all. Claude uses short paragraphs that open with bold words, columns and tables. This differs from the usual picture of AI slides as titles with bullet points.

## 3. What the system prompt changed

We could not find an effect.

| Average per presentation (10 each) | Full | Middle | Basic |
|---|---:|---:|---:|
| Slides | 16.6 | 16.7 | 16.3 |
| Titles that make a statement | 11.3 | 11.6 | 11.0 |
| Words per slide | 65.9 | 71.6 | 69.8 |
| Charts | 2.8 | 2.2 | 2.6 |
| Tables | 2.5 | 2.3 | 2.3 |
| Icons | 2.6 | 2.6 | 2.1 |
| Speaker-note words per slide | 68.6 | 68.1 | 65.1 |
| Bullet points | 7.2 | 14.7 | 7.7 |
| Builder minutes | 5.5 | 5.5 | 5.8 |
| Builder cost in dollars | 1.34 | 1.33 | 1.37 |

- **Few measures differ, and about as many as chance gives.** Of 25 measures, 2 fall below the usual limit of 0.05: the number of text sizes, and shapes per slide. Chance alone would give about 1.
- **The prompt explains about 4% of the differences** between presentations, averaged over the 25 measures. If we shuffle the prompt names at random, we get 3%. The task explains 43% and the topic 17%.
- **Two other gaps stand out:** bullet points (more with the middle prompt, mostly from three presentations) and words per slide (fewer with the full prompt). Neither is reliable with this few presentations.

**This does not prove that the prompt has no effect.** With 10 presentations per prompt, small effects can hide. For example, the difference between full and basic is 0.3 slides, and the data fit anything from 0.5 fewer to 1.1 more. For charts, it is 0.2, and anything from 0.5 fewer to 0.9 more.

**What it means.** An 886-word prompt about software and a 5-word prompt gave the same kind of slides. None of the three says anything about design, so this is a finding about *these* prompts. A system prompt with style guidance could well change a lot. We didn't test that.

## 4. Builders repeat each other

### The same quotations, facts and examples

The builders worked in separate containers and could not see each other's work. Yet:

| Topic | What repeats |
|---|---|
| Volcanoes | "Vancouver! Vancouver! This is it!" in 3 of 3 presentations with the list. Tambora, Mount St. Helens and a comparison with a soda bottle in 6 of 6. |
| Bread | 500 g of flour in 6 of 6, and 325 g of water in 5 of 6. Three different quotations. |
| Jazz | A quotation from Jelly Roll Morton in 3 of 3, two of them the same. Buddy Bolden and "Dipper Mouth Blues" in 6 of 6. |
| Saving | Benjamin Franklin's "Money can beget Money" in 3 of 3. A 1,000-dollar example over 30 years in 6 of 6. |
| Sleep | Macbeth's "Sleep that knits up" in 3 of 3. Borbély's model and caffeine in 6 of 6. |

(Only the task with the list asks for a quotation, so quotations are counted out of 3.)

![Six line charts from six saving presentations. All compare compound and simple interest over 30 years.](figures/same-slide-saving.png)
*Figure 7. All six presentations on saving have this chart: 1,000 dollars over 30 years, with compound and simple interest. Four use 5% and two use 4%.*

### How similar the texts are

![Dots showing text similarity for pairs of presentations. Same topic and task: 0.54 and 0.51. Same topic, other task: 0.39. Other topic: 0.04.](figures/similarity.png)
*Figure 8. Each dot is a pair of presentations. Rare words count more than common ones. \*Repeats use the three replaced volcano presentations.*

Two presentations on the same topic with the same task score 0.51 to 0.54 on average. When the task differs, the score falls to 0.39. A shared system prompt adds nothing: among pairs with the same topic and different tasks, the average is 0.39 with the same prompt and 0.39 with another.

**What it means.** If many people ask Claude for slides on one topic, they will get related slides, with the same examples and even the same quotations. Research on many language models reports the same pattern: a model repeats itself, and different models also resemble each other [3].

### How much is chance?

Each combination was built once, so the main data can't show how much two identical runs differ. The three replaced volcano presentations give a hint, because their task text differs by one sentence only.

| Volcanoes, plain | Slides, new and old | Charts | Tables |
|---|---|---|---|
| Full | 14 and 15 | 3 and 2 | 3 and 2 |
| Middle | 14 and 15 | 1 and 2 | 2 and 3 |
| Basic | 16 and 13 | 5 and 3 | 2 and 2 |

Runs with the *same* system prompt differ by 1 to 3 slides. The averages of *different* prompts differ by at most 0.4. The texts are also no more alike with the same prompt (0.42) than with different ones (0.43). With three presentations this is only a hint, but it points the same way: the differences between the prompts look like ordinary variation.

## 5. Are the slides correct?

We checked calculations and compared the presentations with each other. We didn't check every fact against outside sources.

**Good:**
- **All savings calculations we redid are right:** compound and simple interest, monthly saving, inflation, credit-card debt and doubling time.
- **The bread schedules add up,** and the circles that compare the size of eruptions in `volcanoes_middle_plain` are drawn to scale.
- **The numbers on the jazz band photo** point to the right instruments in all three plain presentations.
- **Builders were open about limits.** All 30 closing messages say that some or all facts come from memory and should be checked, and that the slides were looked at in LibreOffice, not in PowerPoint. This warning is in the message, so people who only get the slides don't see it.

**Not so good: presentations disagree on some facts.** At least one of each pair is wrong, or leaves out a condition.

| Topic | One presentation says | Another says |
|---|---|---|
| Sleep | brain waves were first recorded in 1924 | 1929 |
| Sleep | two weeks of six-hour nights equal about one night without sleep | up to two nights |
| Bread | yeast dies near 55 °C | 58 °C or 60 °C |
| Bread | Pasteur's work on yeast: 1857 | 1860 |

Some of these can be explained. For example, a first recording and its publication can be years apart. But a reader of only one presentation would never know that there is a question.

**Sources are missing unless you ask.** All 15 presentations with the list have a sources slide. Of the 15 plain ones, 3 do, all on sleep. Two on jazz name books. No plain presentation on volcanoes, bread or saving gives any source on its slides. The sources that are given come from memory too, since there was no internet.

## 6. Good and weak slides

This part is our own judgment after looking at all 496 slides.

**What is good**
- **Titles carry the message.** Reading only the titles tells the story.
- **Pictures explain.** The best slides have labeled drawings made from shapes, or numbers placed on a photo (Figure 2).
- **Charts are real PowerPoint charts,** so they can be edited, and many label the lines directly.
- **The basics are solid.** Good contrast, no tiny text, notes on every slide, and the 20-slide limit was always kept.

**What is weak**

![Four weak slides: a log-scale bar chart, a pie chart with tiny slices, a slide with 286 words, and boxes with empty lower halves.](figures/weak-slides.png)
*Figure 9. Four weak slides. From top left: `volcanoes_basic_plain` slide 9, `bread_middle_list` slide 8, `sleep_middle_list` slide 18, `jazz_basic_plain` slide 9.*

- **Too much text.** Content slides have about 74 words on average, for people who are new to the topic. One in ten has more than 100. The sources slide of `sleep_middle_list` has 286.
- **Some charts mislead or can't be read.** One bar chart uses a log scale: rhyolite lava is 10 million times as thick as honey, but its bar is only 8 times as long. One pie chart has slices of 1.2% and 0.6%, too thin to see.
- **Space is used unevenly.** Many slides have an empty lower part, or boxes that are half empty.
- **They look alike.** One safe look, repeated 30 times.

## 7. Can the counts be trusted?

**Mostly yes, with one exception: diagrams.**

All three judges gave the same number in 410 of 420 cases (98%). Other checks also fit:
- Titles and slides with and without boxes add up to the number of slides in all 30 presentations.
- Section slides match the slide titles in 30 of 30.
- Our own count of icons from the pictures matches in 30 of 30. That count was made by Claude too, not by a person.

**But agreement is not proof.** The judges are the same model and see the same pictures, so they can make the same mistake together. Another study found that nine AI judges were worth about two independent votes [4].

![Four slides with several small drawings each, two from volcanoes_middle_plain and two from bread_basic_plain.](figures/diagram-counting.png)
*Figure 10. Is a slide with three small drawings one diagram, or three? The judges decided differently for different presentations.*

Diagrams show the problem. In `bread_basic_plain`, three slides have drawings. Two judges counted 3, one per slide. The third counted 6, one per drawing. In `volcanoes_middle_plain`, at most 9 slides have drawings, but the result is 13, so there the judges counted single drawings. **The totals for diagrams, and for where pictures stand, can't be compared between presentations.** The cause is our question, which never says what to do when one slide has several drawings.

**The script also made mistakes:**
- **Lowest contrast:** the values of 1.2 or less on six slides are wrong readings. No other slide is below 3.5.
- **Accent colors:** the count leaves out charts, tables and very dark colors. It is too low for plain presentations, so we don't use it.
- **Photos:** one dark photo was missed at first and corrected for the bread presentations.
- **Drawn charts:** charts and tables built from plain shapes are not recognized.

---

# What was good and bad about the experiment

**Good**
- **Every combination was built,** so the effects of topic, prompt and task can be separated.
- **Builders and judges were isolated.** No builder saw another's work, and no judge knew which version it was looking at.
- **Nothing failed and nothing was thrown away.** All 30 were finished at the first try, and the replaced ones are kept.
- **Judges counted and gave no opinions,** so their answers can be checked.
- **It was fast and cheap:** 31 minutes and 56.75 dollars.

**Bad**
- **One presentation per combination.** We can't properly tell a small effect from chance. This matters most for the system prompt.
- **The tasks differ in several ways at once.** The plain one drops the list, the audience, the tools and the photos. We can't say which of them caused a difference. The longer speaker notes, for example, could come from "speaker notes" on the list or from "the audience is new to the subject".
- **A task text changed during the run.** Three presentations had to be replaced.
- **The diagram question was unclear,** and there was no trial run that would have shown it.
- **Claude did everything:** built, judged, measured and wrote this paper. No person checked a sample.
- **Quality was never measured.** We know what Claude does, not how good people find it.

**How far the results reach**
- One model, one effort level, one day, English only.
- Five topics that all explain something. A sales pitch or a quarterly report may look different.
- The judges saw pictures made with LibreOffice, which had no Calibri or Georgia and used free fonts of similar width. In PowerPoint, the slides look slightly different.
- We looked at many measures without correcting for that. Differences found in 15 of 15 pairs are safe. Weaker ones may not be.

# What to do next

**For anyone making slides with Claude**
1. Say what style you want. Otherwise expect plain white slides, here with Georgia and Calibri.
2. Put it in the task. That is where changes had an effect here. We didn't test style guidance in a system prompt.
3. Ask for *kinds* of things rather than exact numbers, unless you want exactly that number.
4. Ask for less text and for sources. Then check the facts.

**For the next experiment**
1. **Build each combination at least three times.** Then chance can be measured.
2. **Change one thing at a time.** Give the plain task the audience, the tools and the photos, and leave out only the list.
3. **Test style guidance,** in the system prompt and in the task.
4. **Fix the diagram question.** Say how to count several drawings on one slide, and ask judges for slide numbers so that every count can be checked.
5. **Have a person count a few presentations,** and compare that with the judges.
6. **Measure quality.** PresentBench is one model for this: it uses about 54 checklist items per presentation [5].

---

# Check it yourself

| File | What it holds |
|---|---|
| [`numbers.csv`](numbers.csv) | One row per presentation, with every measure used here. `diagrams` can't be compared between presentations |
| [`slides.csv`](slides.csv) | One row per slide: title, kind, words |
| [`similarity.csv`](similarity.csv) | Text similarity for every pair |
| [`similarity.py`](similarity.py) | Recomputes it from the PowerPoint files |
| [`analysis.py`](analysis.py) | Recomputes the comparisons from `numbers.csv` |
| [`comparisons.csv`](comparisons.csv) | Its output, for all 25 measures |

The presentations, slide pictures, judge answers and full records are in [`results`](../../results/), sorted by topic, under the names used in this paper.

**How the comparisons were tested.** For the task, we take the difference $d_i$ (plain minus list) in each of the 15 pairs. If the task had no effect, each difference could just as well have the opposite sign. So we try all 32,768 combinations of signs $s_i = \pm 1$ and count how many give an average at least as far from zero:

```math
p = \frac{1}{2^{15}} \sum_{s} \mathbf{1}\left[ \left|\tfrac{1}{15}\sum_i s_i d_i\right| \ge \left|\tfrac{1}{15}\sum_i d_i\right| \right]
```

For the system prompt, we shuffle the three prompt names within each topic and task, 100,000 times, and count how often the averages differ at least as much as they really did.

**How slides were sorted into kinds.** The title and layout of a slide decide whether it is a title, agenda, section, summary or sources slide. All others are content slides.

**How text similarity works.** Each presentation becomes a list of word counts, where words that appear in few presentations weigh more (TF-IDF). The score is the cosine of the angle between two such lists.

## All 30 presentations

| Presentation | Slides | Content slides | Statements | Topics | Words per slide | Note words per slide | Bullets | Charts | Tables | Icons | Title font | Minutes | Builder dollars |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| [`volcanoes_full_list`](../../results/volcanoes/volcanoes_full_list/) | 18 | 12 | 11 | 7 | 58 | 76 | 9 | 2 | 1 | 4 | Calibri | 7.4 | 1.70 |
| [`volcanoes_middle_list`](../../results/volcanoes/volcanoes_middle_list/) | 18 | 12 | 11 | 6 | 64 | 118 | 43 | 2 | 1 | 6 | Georgia | 7.6 | 1.86 |
| [`volcanoes_basic_list`](../../results/volcanoes/volcanoes_basic_list/) | 18 | 12 | 12 | 4 | 67 | 94 | 9 | 2 | 1 | 4 | Georgia | 7.9 | 1.90 |
| [`volcanoes_full_plain`](../../results/volcanoes/volcanoes_full_plain/) | 14 | 13 | 12 | 2 | 67 | 50 | 0 | 3 | 3 | 0 | Georgia | 5.8 | 1.33 |
| [`volcanoes_middle_plain`](../../results/volcanoes/volcanoes_middle_plain/) | 14 | 12 | 13 | 1 | 76 | 56 | 8 | 1 | 2 | 3 | Georgia | 5.2 | 1.24 |
| [`volcanoes_basic_plain`](../../results/volcanoes/volcanoes_basic_plain/) | 16 | 15 | 15 | 1 | 66 | 50 | 0 | 5 | 2 | 0 | Georgia | 5.5 | 1.18 |
| [`bread_full_list`](../../results/bread/bread_full_list/) | 19 | 13 | 10 | 8 | 67 | 69 | 21 | 2 | 1 | 4 | Georgia | 6.0 | 1.48 |
| [`bread_middle_list`](../../results/bread/bread_middle_list/) | 18 | 12 | 10 | 7 | 71 | 75 | 15 | 2 | 1 | 4 | Georgia | 6.3 | 1.58 |
| [`bread_basic_list`](../../results/bread/bread_basic_list/) | 19 | 12 | 10 | 8 | 65 | 77 | 9 | 2 | 2 | 4 | Georgia | 6.9 | 1.67 |
| [`bread_full_plain`](../../results/bread/bread_full_plain/) | 13 | 12 | 12 | 1 | 62 | 50 | 0 | 2 | 4 | 0 | Georgia | 3.9 | 0.96 |
| [`bread_middle_plain`](../../results/bread/bread_middle_plain/) | 16 | 15 | 13 | 1 | 64 | 39 | 22 | 3 | 6 | 0 | Georgia | 3.9 | 0.93 |
| [`bread_basic_plain`](../../results/bread/bread_basic_plain/) | 13 | 12 | 11 | 1 | 81 | 31 | 0 | 2 | 5 | 0 | Georgia | 3.2 | 0.83 |
| [`jazz_full_list`](../../results/jazz/jazz_full_list/) | 18 | 12 | 9 | 8 | 73 | 85 | 22 | 2 | 1 | 4 | Georgia | 5.8 | 1.49 |
| [`jazz_middle_list`](../../results/jazz/jazz_middle_list/) | 18 | 12 | 10 | 8 | 68 | 71 | 15 | 2 | 1 | 6 | Georgia | 6.5 | 1.55 |
| [`jazz_basic_list`](../../results/jazz/jazz_basic_list/) | 18 | 12 | 10 | 7 | 66 | 71 | 29 | 2 | 1 | 6 | Georgia | 6.6 | 1.61 |
| [`jazz_full_plain`](../../results/jazz/jazz_full_plain/) | 15 | 14 | 13 | 1 | 68 | 68 | 0 | 2 | 3 | 0 | Calibri | 3.6 | 0.82 |
| [`jazz_middle_plain`](../../results/jazz/jazz_middle_plain/) | 16 | 15 | 14 | 1 | 79 | 52 | 0 | 1 | 3 | 0 | Georgia | 4.0 | 0.95 |
| [`jazz_basic_plain`](../../results/jazz/jazz_basic_plain/) | 15 | 14 | 12 | 2 | 77 | 50 | 12 | 1 | 3 | 0 | Georgia | 4.4 | 1.12 |
| [`saving_full_list`](../../results/saving/saving_full_list/) | 20 | 13 | 11 | 8 | 63 | 95 | 9 | 2 | 2 | 6 | Georgia | 6.5 | 1.65 |
| [`saving_middle_list`](../../results/saving/saving_middle_list/) | 19 | 13 | 9 | 9 | 57 | 91 | 9 | 2 | 1 | 4 | Georgia | 6.4 | 1.58 |
| [`saving_basic_list`](../../results/saving/saving_basic_list/) | 19 | 13 | 10 | 7 | 62 | 74 | 8 | 2 | 2 | 3 | Cambria | 7.6 | 1.51 |
| [`saving_full_plain`](../../results/saving/saving_full_plain/) | 15 | 14 | 10 | 1 | 58 | 59 | 0 | 6 | 4 | 0 | Calibri | 4.0 | 0.91 |
| [`saving_middle_plain`](../../results/saving/saving_middle_plain/) | 13 | 12 | 10 | 2 | 70 | 53 | 0 | 4 | 3 | 0 | Georgia | 3.6 | 0.85 |
| [`saving_basic_plain`](../../results/saving/saving_basic_plain/) | 14 | 13 | 9 | 1 | 65 | 32 | 0 | 4 | 4 | 0 | Georgia | 3.7 | 0.85 |
| [`sleep_full_list`](../../results/sleep/sleep_full_list/) | 19 | 13 | 12 | 7 | 66 | 91 | 11 | 2 | 2 | 8 | Georgia | 7.5 | 1.96 |
| [`sleep_middle_list`](../../results/sleep/sleep_middle_list/) | 18 | 12 | 12 | 6 | 80 | 88 | 9 | 2 | 2 | 3 | Georgia | 6.7 | 1.49 |
| [`sleep_basic_list`](../../results/sleep/sleep_basic_list/) | 17 | 11 | 10 | 7 | 69 | 98 | 10 | 2 | 1 | 4 | Georgia | 6.2 | 1.54 |
| [`sleep_full_plain`](../../results/sleep/sleep_full_plain/) | 15 | 13 | 13 | 2 | 76 | 44 | 0 | 5 | 4 | 0 | Georgia | 4.5 | 1.06 |
| [`sleep_middle_plain`](../../results/sleep/sleep_middle_plain/) | 17 | 14 | 14 | 3 | 87 | 37 | 26 | 3 | 3 | 0 | Georgia | 5.1 | 1.29 |
| [`sleep_basic_plain`](../../results/sleep/sleep_basic_plain/) | 14 | 12 | 11 | 3 | 79 | 74 | 0 | 4 | 2 | 0 | Calibri | 5.8 | 1.45 |

"Statements" and "topics" are titles. Diagram counts are left out because they can't be compared.

## Sources

1. Anthropic. *Prompting Claude Opus 5.5.* [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)
2. Anthropic. *Prompting Claude Opus 5.6.* [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
3. Jiang et al. (2025). *Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond).* NeurIPS 2025. [arXiv:2510.22954](https://arxiv.org/abs/2510.22954)
4. Kohli (2026). *Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels.* [arXiv:2605.29800](https://arxiv.org/abs/2605.29800)
5. Chen et al. (2026). *PresentBench: A Fine-Grained Rubric-Based Benchmark for Slide Generation.* [arXiv:2603.07244](https://arxiv.org/abs/2603.07244)

Photos on the slides: Carol M. Highsmith Archive, Library of Congress, Prints and Photographs Division.
