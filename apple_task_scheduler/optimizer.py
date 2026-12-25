"""Chooses an efficient order and worker assignment for a set of tasks.

Both functions use the same priority rule. A task's critical path is its own
duration plus the longest chain of duration of tasks that depend on it. When
several tasks are ready, the one with the longest critical path goes first.
Ties go to the task with the smaller name.
"""


def compute_execution_order(tasks):
    """Order in which one worker can run all tasks, respecting dependencies.

    Among the tasks that are ready at each step, pick the one with the longest
    critical path. Returns a list of task names.
    Raises ValueError if the dependencies contain a cycle.
    """
    raise NotImplementedError("compute_execution_order is not implemented yet")


def parallel_schedule(tasks, workers):
    """Run tasks on `workers` identical workers, as early as possible.

    Whenever a worker is free, it takes the ready task with the longest critical
    path (ties by name). Time moves forward to the next task completion.
    Returns (makespan, schedule):
      - makespan: minutes until the last task finishes
      - schedule: {task name: (worker index, start minute, end minute)}
    Raises ValueError if workers < 1 or the dependencies contain a cycle.
    """
    raise NotImplementedError("parallel_schedule is not implemented yet")
