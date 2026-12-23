"""Recompute the comparisons in this paper from numbers.csv.

Usage: python analysis.py        (needs pandas and numpy; writes comparisons.csv)

Task:   15 pairs with the same topic and system prompt. Exact sign-flip test over all 2^15 sign patterns.
Prompt: 10 groups of three with the same topic and task. Test by shuffling the three prompts inside each group.
"""
import itertools
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PROMPTS = ["full", "middle", "basic"]
MEASURES = ["slides", "content_slides", "titles_statement", "titles_topic", "words_per_title", "words_per_title_content_slides",
            "words_per_slide", "words_per_slide_content_slides", "note_words_per_slide", "bullet_points", "charts", "tables",
            "diagrams", "icons", "section_slides", "slides_with_text_boxes", "dark_slides", "title_points", "body_points",
            "text_sizes", "shapes_per_slide", "minutes", "builder_dollars", "tokens_written", "looks_at_own_slides"]
SIGNS = np.array(list(itertools.product([1, -1], repeat=15)))
ORDERS = np.array(list(itertools.permutations(range(3))))
SHUFFLES = 100_000


def task_test(data, measure):
    pairs = data.pivot(index=["topic", "system_prompt"], columns="task", values=measure).astype(float)
    change = (pairs["plain"] - pairs["list"]).to_numpy()
    p = (np.abs((SIGNS * change).mean(axis=1)) >= abs(change.mean()) - 1e-9).mean()
    return {"list": pairs["list"].mean(), "plain": pairs["plain"].mean(), "pairs_higher_in_plain": int((change > 0).sum()),
            "pairs_lower_in_plain": int((change < 0).sum()), "pairs_equal": int((change == 0).sum()), "p_task": p}


def prompt_test(data, measure, random):
    groups = data.pivot(index=["topic", "task"], columns="system_prompt", values=measure)[PROMPTS].to_numpy(float)
    means = groups.mean(axis=0)
    chosen = ORDERS[random.integers(0, len(ORDERS), (SHUFFLES, len(groups)))]
    shuffled = np.take_along_axis(np.broadcast_to(groups, (SHUFFLES, *groups.shape)), chosen, axis=2).mean(axis=1)
    p = (shuffled.var(axis=1) >= means.var() - 1e-9).mean()
    return {**dict(zip(PROMPTS, means)), "p_prompt": p}


def share_explained(data, measure, factor):
    values = data[measure].astype(float)
    total = ((values - values.mean()) ** 2).sum()
    return sum(len(group) * (group.mean() - values.mean()) ** 2 for _, group in values.groupby(data[factor])) / total


def main():
    data, random = pd.read_csv(HERE / "numbers.csv"), np.random.default_rng(1)
    rows = [{"measure": measure, **task_test(data, measure), **prompt_test(data, measure, random),
             **{f"share_explained_by_{factor}": share_explained(data, measure, factor) for factor in ("task", "system_prompt", "topic")}}
            for measure in MEASURES]
    result = pd.DataFrame(rows).round(4)
    result.to_csv(HERE / "comparisons.csv", index=False)
    print(result.to_string())
    print(f"\n{len(MEASURES)} measures. Below 0.05: task {(result.p_task < 0.05).sum()}, prompt {(result.p_prompt < 0.05).sum()}")
    print(result.filter(like="share_").mean().round(3).to_string())


if __name__ == "__main__":
    main()
