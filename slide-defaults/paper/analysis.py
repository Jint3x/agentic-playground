"""Recompute every comparison in this paper.

Usage: python analysis.py        (needs pandas and numpy; reads ../skill-series/comparison.csv, writes numbers.csv and comparisons.csv)

Skill:   15 pairs per task, with the same topic and system prompt, with and without the skill.
Task:    15 pairs per series, with the same topic and system prompt, with and without the list.
Both use an exact sign-flip test over all 2^15 sign patterns.
Prompt:  20 groups of three presentations that differ only in the system prompt. Test by shuffling the prompts inside each group.
"held" columns are corrected for testing many measures at once (Holm's method, over all measures in that column).
"""
import itertools
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
KEYS = ["topic", "task", "system_prompt", "skill"]
PROMPTS = ["full", "middle", "basic"]
SIGNS = np.array(list(itertools.product([1, -1], repeat=15)))
ORDERS = np.array(list(itertools.permutations(range(3))))
SHUFFLES = 20_000


def sign_flip(change):
    change = change.to_numpy(float)
    return (np.abs((SIGNS * change).mean(axis=1)) >= abs(change.mean()) - 1e-9).mean()


def holm(values):
    """Correct p values for the number of measures tested."""
    values = np.asarray(values)
    corrected, highest = np.empty(len(values)), 0
    for place, number in enumerate(np.argsort(values)):
        highest = max(highest, min(1, values[number] * (len(values) - place)))
        corrected[number] = highest
    return corrected


def explained(cells, whole):
    """Share of the variation that lies between the averages of the groups in the last axis."""
    means = cells.mean(axis=-2)
    return cells.shape[-2] * ((means - means.mean(axis=-1, keepdims=True)) ** 2).sum(axis=-1) / whole


def share(values, level):
    whole = ((values - values.mean()) ** 2).sum()
    return sum(len(group) * (group.mean() - values.mean()) ** 2 for _, group in values.groupby(level=level)) / whole if whole else np.nan


def compare(values, random):
    skill = values.unstack("skill")
    change = skill["yes"] - skill["no"]
    row = {f"{task}_{word}": skill[key].xs(task, level="task").mean() for task in ("list", "plain") for word, key in (("without", "no"), ("with", "yes"))}
    for task in ("list", "plain"):
        one = change.xs(task, level="task")
        row |= {f"skill_{task}_more": int((one > 0).sum()), f"skill_{task}_fewer": int((one < 0).sum()), f"p_skill_{task}": sign_flip(one)}
    by_task = change.unstack("task")
    row["p_skill_differs_by_task"] = sign_flip(by_task["plain"] - by_task["list"])
    for word, key in (("without", "no"), ("with", "yes")):
        tasks = skill[key].unstack("task")
        row[f"p_task_{word}_skill"] = sign_flip(tasks["plain"] - tasks["list"])

    groups = values.unstack("system_prompt")[PROMPTS].to_numpy(float)
    chosen = ORDERS[random.integers(0, len(ORDERS), (SHUFFLES, len(groups)))]
    shuffled = np.take_along_axis(np.broadcast_to(groups, (SHUFFLES, *groups.shape)), chosen, axis=2)
    row |= dict(zip(PROMPTS, groups.mean(axis=0)))
    row["p_prompt"] = (shuffled.mean(axis=1).var(axis=1) >= groups.mean(axis=0).var() - 1e-9).mean()
    row |= {f"share_{name}": share(values, name) for name in ("task", "skill", "topic", "system_prompt")}
    whole = ((groups - groups.mean()) ** 2).sum()
    row["share_system_prompt_by_chance"] = explained(shuffled, whole).mean() if whole else np.nan
    return row


def main():
    table = pd.read_csv(HERE.parent / "skill-series" / "comparison.csv")
    numbers = table.pivot(index=KEYS, columns="name", values="value")[list(dict.fromkeys(table["name"]))]
    numbers.to_csv(HERE / "numbers.csv")
    random = np.random.default_rng(1)
    result = pd.DataFrame([{"measure": name, **compare(numbers[name].astype(float), random)} for name in numbers])
    for name in [column for column in result if column.startswith("p_")]:
        result[name.replace("p_", "held_", 1)] = holm(result[name]) < 0.05
    result.round(4).to_csv(HERE / "comparisons.csv", index=False)

    print(f"{len(result)} measures, {len(numbers)} presentations")
    for name in [column[2:] for column in result if column.startswith("p_")]:
        held = result[f"held_{name}"]
        print(f"\n{name}: {(result[f'p_{name}'] < 0.05).sum()} below 0.05, {held.sum()} still after the correction: {', '.join(result.measure[held])}")
    print("\nAverage share of the variation explained")
    print(result.filter(like="share_").mean().round(3).to_string())


if __name__ == "__main__":
    main()
