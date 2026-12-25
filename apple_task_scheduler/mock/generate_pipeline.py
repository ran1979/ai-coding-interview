"""Deterministic mock data for the performance test: a large, acyclic task pipeline.

Each task depends only on earlier tasks, so the pipeline is always acyclic.
"""

import random

from task import Task


def large_pipeline(count=3000, max_deps=3, seed=11):
    """Return `count` tasks with random durations and up to `max_deps` dependencies."""
    rng = random.Random(seed)
    names = [f"step-{i:05d}" for i in range(count)]
    tasks = []
    for i, name in enumerate(names):
        dep_count = rng.randint(0, min(max_deps, i))
        depends_on = tuple(sorted(rng.sample(names[:i], dep_count)))
        tasks.append(Task(name, rng.randint(1, 30), depends_on))
    return tasks
