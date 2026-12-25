# Hints (interviewer only)

## 1. `dependents()` returns the wrong tasks
- **What failed:** `test_dependents_lists_tasks_that_depend_on_it` (`[] != ['B', 'C']`) and `test_dependents_of_task_with_none_is_empty` (`['A'] != []`).
- **Cause:** `dependents()` returns the task's own `depends_on` list instead of the tasks that depend on it.
- **Fix:** in `scheduler.py`, return the names of tasks whose `depends_on` contains `name`.

## 2. `ready_tasks()` reports finished tasks as ready
- **What failed:** `test_completed_task_is_not_ready_again`, `test_dependent_becomes_ready_after_dependency`, and related tests (`['A', 'B'] != ['B']`).
- **Cause:** `ready_tasks()` never checks whether a task is already in `completed`.
- **Fix:** skip any task whose name is in `completed`.

## 3. `test_full_run_of_large_pipeline_within_budget` fails: `2.87s`, budget `2.0s`
- **What failed:** `ready_tasks()` rebuilds its view of the whole pipeline on every call, so a full run costs O(tasks²).
- **Fix:** keep a count of unfinished dependencies for each task, and update it as tasks complete. Then each step only looks at the tasks it unblocks, not all tasks.

## 4. Optimizer stubs and commented tests
- `compute_execution_order()` and `parallel_schedule()` raise `NotImplementedError`. Implement the rule in their docstrings.
- Expected values: single-worker order `['C', 'A', 'B']`; single-worker makespan `15`; 2 workers with three 5-minute tasks `10`; 2 workers with the A→B chain plus C `10`.
- Diamond test in `test_scheduler.py`: `['C']`.
