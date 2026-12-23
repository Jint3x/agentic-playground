"""Make overview.html and overview.pdf from data.json, img/ and fonts/.

Usage: python3 build.py [path to Chrome or Chromium]
"""
import html, json, subprocess, sys
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "data.json").read_text())
TOPICS = ["volcanoes", "bread", "jazz", "saving", "sleep"]
PROMPTS = ["full", "middle", "basic"]
TASKS = ["list", "plain"]
WITH, WITHOUT = "#1F3FD0", "#D4145A"
COLOR = {"list": WITH, "plain": WITHOUT}
TINTS = {"list": (WITH, "#A3B3F2", "#E9EDFF"), "plain": (WITHOUT, "#F6A3BF", "#FFE9F0")}
INK, SOFT, RULE, GROUND = "#15153A", "#4D4619", "#DDB926", "#FFDD4A"


def decks(task=None, prompt=None):
    return [f"{t}_{p}_{k}" for t in TOPICS for p in PROMPTS for k in TASKS
            if task in (None, k) and prompt in (None, p)]


def values(name, **which):
    return [D[d][name] for d in decks(**which)]


def avg(name, **which):
    return mean(values(name, **which))


def mount(deck, n, width, caption=None, style=""):
    """A slide in a slide mount. Blue: task with the list. Pink: without it."""
    topic, prompt, task = deck.split("_")
    text = f"{topic.capitalize()}, {prompt} prompt" if caption is None else caption
    small = " small" if width < 200 else ""
    label = f"<figcaption>{html.escape(text)}</figcaption>" if text else ""
    return (f'<figure class="mount {task}{small}" style="width:{width}px;{style}">'
            f'<img src="img/{deck}-{n:02d}.jpg" alt="{html.escape(text or deck)}">{label}</figure>')


def svg(w, h, body):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{body}</svg>'


def text(x, y, s, size=15, anchor="start", weight=450, fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}">{html.escape(str(s))}</text>'


def line(x1, y1, x2, y2, color=RULE, width=1):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'


# ---------- charts ----------

EFFECT_ROWS = [("Slides that start a new part", "new_parts_different"), ("Icons", "icons"),
            ("Titles that only name a topic", "titles_topic"), ("Bullet points", "bullets.total"),
            ("Dark slides", "backgrounds.slides.dark"), ("Slides with text in boxes", "boxes_with"),
            ("Tables", "tables.count"), ("Words of notes per slide", "note_words.average"),
            ("Charts", "charts.count"), ("Words per title", "title_words.average"),
            ("Slides", "slides.count"), ("Titles that make a statement", "titles_statement"),
            ("Words per slide", "words.average"), ("Photos", "photos.total")]


def same_way(measure):
    """Whether all 15 pairs of tasks differ in the same direction."""
    gaps = [b - a for a, b in zip(values(measure, task="list"), values(measure, task="plain"))]
    return all(g > 0 for g in gaps) or all(g < 0 for g in gaps)


def effect_chart():
    data = []
    for label, m in EFFECT_ROWS:
        everything = avg(m)
        task = abs(avg(m, task="list") - avg(m, task="plain")) / everything * 100
        by_prompt = [avg(m, prompt=p) for p in PROMPTS]
        data.append((label, task, (max(by_prompt) - min(by_prompt)) / everything * 100))
    data.sort(key=lambda r: -r[1])
    w, left, right, top, step = 760, 244, 24, 36, 31
    x = lambda v: left + v / 200 * (w - left - right)
    h = top + step * len(data) + 8
    b = ""
    for v in (0, 50, 100, 150, 200):
        b += line(x(v), top - 10, x(v), h - 8) + text(x(v), top - 18, f"{v}%", 14, "middle", fill=SOFT)
    for i, (label, task, prompt) in enumerate(data):
        y = top + step * i + 10
        b += text(left - 18, y + 5, label, 16, "end")
        b += line(x(prompt), y, x(task), y, INK, 2)
        b += f'<circle cx="{x(task):.1f}" cy="{y}" r="8" fill="{INK}" stroke="{GROUND}" stroke-width="2"/>'
        b += f'<circle cx="{x(prompt):.1f}" cy="{y}" r="6.5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return svg(w, h, b)


def quota_chart(measure, name):
    """One dot per presentation, stacked three wide over the count."""
    w, left, col, r, pitch = 560, 2, 79, 6.5, 16
    b = text(left, 14, name, 17, weight=650)
    for task, base in (("list", 118), ("plain", 172)):
        b += line(left, base, left + col * 7, base, INK, 1)
        counts = [int(v) for v in values(measure, task=task)]
        for n in range(7):
            cx = left + col * n + col / 2
            for i in range(counts.count(n)):
                b += f'<circle cx="{cx + (i % 3 - 1) * pitch:.1f}" cy="{base - 11 - (i // 3) * pitch}" r="{r}" fill="{COLOR[task]}"/>'
    for n in range(7):
        b += text(left + col * n + col / 2, 193, n, 15, "middle", fill=SOFT)
    return svg(w, 200, b)


def slope_chart(measure, title, top_value, digits=1):
    w, h, x1, x2, y0, y1 = 262, 240, 62, 200, 44, 224
    y = lambda v: y1 - v / top_value * (y1 - y0)
    b = text(0, 18, title, 18, weight=650)
    b += line(x1, y1, x2, y1)
    pairs = list(zip(values(measure, task="list"), values(measure, task="plain")))
    for a, c in pairs:
        b += f'<line x1="{x1}" y1="{y(a):.1f}" x2="{x2}" y2="{y(c):.1f}" stroke="{INK}" stroke-width="1.3" stroke-opacity=".32"/>'
    a, c = avg(measure, task="list"), avg(measure, task="plain")
    b += line(x1, y(a), x2, y(c), INK, 3)
    for px, v, k, anchor, dx in ((x1, a, "list", "end", -14), (x2, c, "plain", "start", 14)):
        b += f'<circle cx="{px}" cy="{y(v):.1f}" r="8" fill="{COLOR[k]}" stroke="{GROUND}" stroke-width="2"/>'
        b += text(px + dx, y(v) + 7, f"{v:.{digits}f}".removesuffix(".0"), 22, anchor, 700)
    return svg(w, h, b)


def titles_chart():
    w, h, b = 560, 150, ""
    for i, k in enumerate(TASKS):
        total = sum(values("slides.count", task=k))
        said = sum(values("titles_statement", task=k)) / total * 100
        named = sum(values("titles_topic", task=k)) / total * 100
        y, px = 32 + i * 68, 0
        b += text(0, y - 10, "With the list" if k == "list" else "Without the list", 16, weight=600)
        for share, fill, ink in zip((said, named, 100 - said - named), TINTS[k], ("#fff", INK, INK)):
            width = share / 100 * w
            b += f'<rect x="{px:.1f}" y="{y}" width="{width - 2:.1f}" height="28" rx="4" fill="{fill}"/>'
            if width > 44:
                b += text(px + 10, y + 20, f"{share:.0f}%", 16, weight=700, fill=ink)
            px += width
    return svg(w, h, b)


def columns_chart(measure, top_value, ticks, w=560, h=236):
    """One column per presentation, tallest first, with and without the list."""
    left, base, top = 36, h - 30, 12
    y = lambda v: base - v / top_value * (base - top)
    b = ""
    for t in ticks:
        b += line(left, y(t), w, y(t), INK if t == 0 else RULE) + text(left - 8, y(t) + 5, t, 14, "end", fill=SOFT)
    half = (w - left - 24) / 2
    for s, k in enumerate(TASKS):
        x0 = left + s * (half + 24)
        for i, v in enumerate(sorted(values(measure, task=k), reverse=True)):
            px, pw = x0 + 4 + i * (half - 4) / 15, (half - 4) / 15 - 3
            if v:
                b += f'<path d="M{px:.1f} {base}V{y(v) + 3:.1f}q0 -3 3 -3H{px + pw - 3:.1f}q3 0 3 3V{base}Z" fill="{COLOR[k]}"/>'
        b += text(x0 + 4, h - 8, "With the list" if k == "list" else "Without the list", 15, weight=600)
    return svg(w, h, b)


def agreement_chart():
    cols, size, gap, b = 35, 13, 3, ""
    split = sum(d["split_counts"] for d in D.values())
    total = sum(d["counts"] for d in D.values())
    for i in range(total):
        fill = INK if i < total - split else "#fff"
        b += f'<rect x="{i % cols * (size + gap)}" y="{i // cols * (size + gap)}" width="{size}" height="{size}" rx="2" fill="{fill}"/>'
    return svg(cols * (size + gap), total // cols * (size + gap), b)


def palettes():
    out = '<div class="palettes"><span></span><b>With the list</b><b>Without the list</b>'
    for t in TOPICS:
        out += f"<strong>{t.capitalize()}</strong>"
        for k in TASKS:
            out += '<div class="trio">'
            for p in PROMPTS:
                strips = "".join(f'<i style="background:{c}"></i>' for c in D[f"{t}_{p}_{k}"]["colors"][:3])
                out += f'<div class="swatch">{strips}</div>'
            out += "</div>"
    return out + "</div>"


# ---------- pages ----------
PAGES = []


def page(body, kind=""):
    PAGES.append(f'<section class="page {kind}">{body}</section>')


def finding(rank, title, body, key=True):
    legend = ('<div class="key"><span class="list">With the list of items</span>'
              '<span class="plain">Without the list</span></div>') if key else ""
    page(f'<header><div class="rank">{rank}</div><h2>{title}</h2></header>{body}'
         f'<footer>{legend}<span class="no">{rank + 2}</span></footer>', "finding")


PILE = f"""<div class="pile">
{mount("volcanoes_basic_plain", 1, 420, style="left:20px;top:26px;transform:rotate(-5deg)")}
{mount("bread_full_list", 1, 420, style="left:300px;top:0;transform:rotate(3deg)")}
{mount("jazz_full_list", 1, 420, style="left:0;top:236px;transform:rotate(2.5deg)")}
{mount("sleep_basic_plain", 1, 420, style="left:322px;top:214px;transform:rotate(-3.5deg)")}
{mount("saving_full_plain", 1, 420, style="left:150px;top:424px;transform:rotate(1deg)")}
</div>"""
page("""
<h1>10 things about Claude’s default slides</h1>
<p class="lead">Claude Opus 5.6 made 30 PowerPoint presentations. Nobody told it how they should look.</p>
<img class="pile-picture" src="img/cover.png" alt="Five title slides from the experiment, in slide mounts">""", "cover")

grid = '<div class="design"><span></span><b class="list">With the list</b><b class="plain">Without the list</b>'
for t in TOPICS:
    grid += f"<strong>{t.capitalize()}</strong>"
    for k in TASKS:
        grid += '<div class="trio">' + "".join(mount(f"{t}_{p}_{k}", 1, 122, "") for p in PROMPTS) + "</div>"
grid += '<span></span>' + '<div class="trio names"><i>full</i><i>middle</i><i>basic</i></div>' * 2 + "</div>"
page(f"""
<div class="setup"><div>
<h2>How it was done</h2>
<p>5 topics, 3 system prompts and 2 tasks make 30 combinations. Claude built one presentation for each, alone in a sealed container with no internet.</p>
<h3>Two tasks</h3>
<p><span class="chip list">With the list</span> names the audience, the tools, the photos, and the items to include, such as icons, a table and two charts.</p>
<p><span class="chip plain">Without the list</span> gives only the topic, a limit of 20 slides, the file name, and that there is no internet.</p>
<h3>Three system prompts</h3>
<p><b>Full</b> is Claude Code’s own. <b>Middle</b> is ours, about careful work. <b>Basic</b> is one line: “You are a helpful assistant.” None of the three was given to set a style.</p>
<h3>Counting</h3>
<p>A script measured each file. Three judges, also Claude Opus 5.6, counted things like icons in the slide pictures.</p>
</div>{grid}</div><footer><span class="no">2</span></footer>""", "setup-page")

finding(1, "The task text changed the slides. The system prompt hardly did.", f"""
<div class="split wide-left"><div>
<div class="dots-key"><span><i class="full-dot"></i>Between the two tasks</span><span><i class="open-dot"></i>Between the three system prompts</span></div>
{effect_chart()}</div>
<div class="say"><p>Each dot shows how far apart the averages are, as a share of the overall average.</p>
<p>Taking the list away moved most things a lot. In {sum(same_way(m) for _, m in EFFECT_ROWS)} of these {len(EFFECT_ROWS)}, all 15 pairs moved the same way.</p>
<p>Changing the system prompt moved little. Bullet points are the exception: two presentations with the middle prompt have many.</p>
<p class="care">The list asks for some of these things by name, such as icons. The shorter task also leaves out the audience, the tools and the photos.</p></div></div>""", key=False)

white = sum(values("backgrounds.colors.#FFFFFF"))
slides = sum(values("slides.count"))
finding(2, "The usual look here: a white slide, a Georgia title, Calibri text", f"""
<div class="anatomy">{mount("volcanoes_basic_plain", 5, 700, "Volcanoes, basic prompt. A typical slide, not a special one.")}
<svg class="leads" width="1168" height="440">{line(142, 52, 264, 52, INK, 2)}{line(122, 164, 264, 164, INK, 2)}{line(742, 52, 950, 52, INK, 2)}{line(908, 236, 950, 236, INK, 2)}<circle cx="266" cy="52" r="4"/><circle cx="266" cy="164" r="4"/><circle cx="742" cy="52" r="4"/><circle cx="908" cy="236" r="4"/></svg>
<div class="call c1"><b>Georgia titles</b><span>25 of 30 presentations, at about 30 points</span></div>
<div class="call c2"><b>Aligned left</b><span>Every title in all 30</span></div>
<div class="call c3"><b>Calibri text</b><span>30 of 30, at about 19 points</span></div>
<div class="call c4"><b>White background</b><span>{white:.0f} of {slides:.0f} slides, or {white / slides * 100:.0f}%</span></div>
</div>
<p class="under">Of the other five titles, four use Calibri and one Cambria. <b>The fonts may come from our setup.</b> It had free stand-ins for these fonts (shown here), and every builder looked up the installed fonts first.</p>""")

finding(3, "Each topic gets its own colors", f"""
<div class="split even"><div>{palettes()}
<p class="note">Each tile is one presentation: its most used colors by area, without white, black and gray. In each group of three: full, middle, basic prompt.</p></div>
<div class="say"><p>Six separate builders got the volcano topic. All six chose nearly the same burnt orange.</p>
<p>Bread is mostly navy and gold. Jazz is teal in five of six. Saving and sleep lean to dark blue, with green in places.</p>
<p>Nobody asked for any color. The photos may have helped: the wheat field is blue and gold, and the saxophone player stands in front of a teal wall.</p>
<div class="row">{mount("bread_basic_list", 1, 272, "Bread, basic prompt")}{mount("jazz_full_plain", 1, 272, "Jazz, full prompt")}</div></div></div>""")

finding(4, "A list works like a quota", f"""
<div class="split even"><div class="quota">{quota_chart("charts.count", "Charts per presentation")}
{quota_chart("tables.count", "Tables per presentation")}<p class="note">One dot is one presentation.</p></div>
<div class="say"><p>The list asked for two charts, and all 15 presentations had exactly two. Without the list, the number ran from one to six.</p>
<p>The list also asked for a table, and said to include each item once or twice. Ten presentations had one table and five had two. Without the list, all had at least two, and one had six.</p>
<div class="row">{mount("sleep_full_plain", 12, 272, "Sleep, full prompt")}{mount("bread_middle_plain", 14, 272, "Bread, middle prompt")}</div></div></div>""")

finding(5, "Without the list, presentations got shorter and plainer", f"""
<div class="slopes">{slope_chart("slides.count", "Slides", 20)}{slope_chart("new_parts_different", "Section slides", 3.2)}{slope_chart("icons", "Icons", 8.5)}{slope_chart("backgrounds.slides.dark", "Dark slides", 5.2)}</div>
<div class="split wide-left low"><div class="row">{mount("jazz_full_list", 5, 222, "Jazz, section slide")}{mount("saving_middle_list", 10, 222, "Saving, section slide")}{mount("bread_basic_list", 6, 222, "Bread, icons")}</div>
<div class="say"><p>Thin lines are the 15 pairs, thick lines the averages. All 60 thin lines go down.</p>
<p>The list asks for section slides and icons. Left alone, Claude made no section slides at all, and 3 icons in 15 presentations.</p></div></div>""")

tone = "".join(f'<span><i style="background:{a}"></i><i style="background:{b}"></i>{name}</span>'
               for a, b, name in zip(*TINTS.values(), ("Makes a statement", "Names a topic", "Other")))
finding(6, "Left alone, Claude writes titles that say something", f"""
<div class="split even"><div>{titles_chart()}
<div class="tone">{tone}</div>
<p>Without the list, titles are also longer: 8.5 words on average, up from 6.5. That holds in all 15 pairs.</p>
<p>Part of this comes from the list itself. An agenda, section slides and a list of sources usually get titles that name a topic.</p></div>
<div class="titles"><div class="list"><h3>With the list</h3><ul><li>What we will cover</li><li>How interest works</li><li>Benjamin Franklin on compounding</li><li>Growing and protecting your savings</li><li>What to remember</li><li>Sources</li></ul></div>
<div class="plain"><h3>Without the list</h3><ul><li>The gap starts small and becomes large over time</li><li>An early start adds far more than you put in</li><li>Your savings must earn more than inflation takes</li><li>On debt, the same interest works against you</li><li>Start small, start now, and let time do the work</li></ul></div>
<p class="note">Our pick of titles from two presentations on saving, both with the basic prompt.</p></div></div>""")

zero = sum(v == 0 for v in values("bullets.total", task="plain"))
finding(7, "Left alone, Claude rarely uses bullet points", f"""
<div class="split even"><div>{columns_chart("bullets.total", 45, (0, 15, 30, 45))}
<p class="note">Bullet points per presentation, most first. One column is one presentation.</p>
<p>Without the list, {zero} of 15 presentations have no bullet points. With it, all 15 do, because the list asks for them.</p>
<p>What we saw instead: short paragraphs that open with a few bold words, columns, and tables.</p></div>
<div class="grid2">{mount("jazz_middle_plain", 14, 272, "Jazz, middle prompt")}{mount("sleep_full_plain", 2, 272, "Sleep, full prompt")}{mount("bread_basic_plain", 9, 272, "Bread, basic prompt")}{mount("saving_middle_plain", 6, 272, "Saving, middle prompt")}</div></div>""")

finding(8, "Claude uses photos and writes notes without being asked", f"""
<div class="split even"><div class="say big"><h3>Photos: 15 of 15</h3>
<p>The short task never mentioned the three photos in the folder. All 15 builders found them, and all 15 used all three.</p>
<p class="care">The middle prompt tells Claude to check which files are there. The basic prompt doesn’t, and it made no difference.</p>
<div class="row">{mount("bread_basic_plain", 3, 270, "Bread, basic prompt")}{mount("saving_middle_plain", 2, 270, "Saving, middle prompt")}</div></div>
<div class="say big"><h3>Notes: on every slide</h3>
<p>All 220 slides made without the list have speaker notes, about 50 words each. When the list asks for notes, they are longer, about 85 words.</p>
<div class="notes-page">{mount("volcanoes_basic_plain", 7, 288, "Volcanoes, basic prompt")}
<blockquote>The expansion figure: a kilogram of steam at magma temperature and surface pressure fills several cubic metres, compared with well under a litre when dissolved. Fragmentation is commonly placed near 70 to 75 percent bubbles by volume, though it also depends on how fast the magma is stretched.</blockquote></div></div></div>""")

quotes = "".join(
    f"<strong>{t}</strong>" + "".join(mount(f"{t.lower()}_{p}_list", n, 206, "") for p, n in zip(PROMPTS, ns))
    for t, ns in (("Volcanoes", (15, 15, 15)), ("Saving", (13, 9, 9)), ("Sleep", (4, 10, 11))))
finding(9, "Separate builders reached for the same quotes and sentences", f"""
<div class="split wide-left"><div class="quotes"><span></span><b>Full prompt</b><b>Middle prompt</b><b>Basic prompt</b>{quotes}</div>
<div class="say"><p>The list asks for a quotation. In three of five topics, all three builders chose the same one. They couldn’t see each other’s work.</p>
<p>Without the list, some titles nearly repeat:</p>
<ul class="same"><li>A four-hour loaf takes only 30 minutes of work</li><li>A loaf takes over four hours, but only 30 minutes of work</li><li>A loaf takes over four hours, but only 30 minutes is work</li></ul>
<p class="care">Jazz: the same quote in two of three. Bread: three different ones. We found these by searching the text. The judges didn’t count them.</p></div></div>""")

split = sum(d["split_counts"] for d in D.values())
total = sum(d["counts"] for d in D.values())
finding(10, "Three judges can agree and still count wrong", f"""
<div class="split even"><div>{agreement_chart()}
<p class="note">Each square is one count. In the {split} white ones, the judges didn’t all agree.</p>
<p>All three judges gave the same number on {total - split} of {total} counts, or {(total - split) / total * 100:.0f}%. That sounds reliable, but it only shows that they make the same choices.</p>
<p>Eight of the ten disagreements were about diagrams or pictures, and two about titles.</p></div>
<div class="say"><div class="row">{mount("volcanoes_middle_list", 5, 272, "Seems to count as 1 diagram")}{mount("volcanoes_full_plain", 3, 272, "Seems to count as 3 diagrams")}</div>
<p>Both slides show three small drawings of the same three places. Judging by the totals, one slide counted once and the other three times.</p>
<p>So this document leaves out diagram totals. Next time, judges should also say on which slide they saw each thing.</p></div></div>""")

cost = sum(values("builder")) + sum(values("judges"))
page(f"""<h2>What went well, and what didn’t</h2>
<div class="columns"><div><h3>Went well</h3><ul>
<li><b>All 30 finished.</b> No build or judge failed, and no presentation went over 20 slides.</li>
<li><b>Everything is saved.</b> Two mistakes in the measuring script were corrected later from the saved files. That needed no new builds.</li>
<li><b>It was quick and fairly cheap.</b> A build took {min(values("minutes")):.0f} to {max(values("minutes")):.0f} minutes. All builders and judges together cost ${cost:.2f} at API prices.</li>
<li><b>Everyone worked apart.</b> No builder saw another’s work. The judges saw only the slide pictures and the questions, not which prompt or task was used.</li></ul></div>
<div><h3>Didn’t go well</h3><ul>
<li><b>The two tasks differ in too many ways.</b> The short one drops the list, but also the audience, the tools and the photos. We can’t say which of these did what.</li>
<li><b>The task changed during the run.</b> The first three volcano builders without the list tried to go online. We added a sentence about it and built those three again, for another $4.70.</li>
<li><b>Some measurements can’t be trusted.</b> The script got lowest contrast and accent colors wrong in places, and judges counted diagrams unevenly.</li>
<li><b>Nobody checked the facts.</b> We counted what is on the slides, not whether it is true.</li></ul></div></div>
<footer><span class="no">13</span></footer>""", "end")

page("""<h2>How far to trust this</h2>
<div class="columns"><div><h3>Read with care</h3><ul>
<li><b>One presentation per combination.</b> Small differences, above all between system prompts, can be chance.</li>
<li><b>One model on one day.</b> Claude Opus 5.6 at high effort. Other models may behave differently.</li>
<li><b>Five easy topics.</b> All are “how something works or began”, explained in general terms. A sales deck could look different.</li>
<li><b>The judges are the same model as the builder.</b> No person has checked their counts one by one.</li></ul></div>
<div><h3>What to try next</h3><ul>
<li><b>Change one thing at a time.</b> Give the short task the audience, the tools and the photos, and leave out only the list.</li>
<li><b>Build each combination several times.</b> Then chance and real differences can be told apart.</li>
<li><b>Add style guidance.</b> See whether a few lines move Claude away from plain white slides.</li>
<li><b>Test the fonts.</b> Use a machine without stand-ins for Georgia and Calibri.</li></ul>
<h3>If you use Claude for slides</h3>
<p>Put what you want in the task. In our test, that is what changed the result. Ask for “at least two charts” if two shouldn’t be the limit.</p></div></div>
<p class="credit">Photos on the slides: Carol M. Highsmith Archive, Library of Congress. No known restrictions on publication. Typeface: Archivo.</p>
<footer><span class="no">14</span></footer>""", "end")

CSS = (HERE / "style.css").read_text()
CHROME = [sys.argv[1] if len(sys.argv) > 1 else "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu"]


def write(name, title, body):
    path = HERE / name
    path.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
                    f"<style>{CSS}</style></head><body>{body}</body></html>")
    return path


# The tilted slides on the cover become one picture first, because some PDF
# viewers draw tilted pictures with rough edges.
pile = write("pile.html", "cover", PILE)
subprocess.run([*CHROME, "--force-device-scale-factor=2", "--window-size=730,720", "--hide-scrollbars",
                "--default-background-color=00000000", f"--screenshot={HERE / 'img' / 'cover.png'}", pile.as_uri()],
               check=True, capture_output=True, timeout=120)
pile.unlink()
overview = write("overview.html", "10 things about Claude’s default slides", "".join(PAGES))
subprocess.run([*CHROME, "--no-pdf-header-footer", f"--print-to-pdf={HERE / 'overview.pdf'}", overview.as_uri()],
               check=True, capture_output=True, timeout=120)
