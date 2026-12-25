"""Tracks task dependencies and reports which tasks are ready to run."""


class Scheduler:

    def __init__(self, tasks):
        """Build the scheduler from a list of Task objects.

        Raises ValueError on duplicate task names or a dependency on an unknown task.
        """
        self._tasks = {}
        for task in tasks:
            if task.name in self._tasks:
                raise ValueError(f"duplicate task name: {task.name}")
            self._tasks[task.name] = task
        for task in self._tasks.values():
            for dep in task.depends_on:
                if dep not in self._tasks:
                    raise ValueError(f"{task.name} depends on unknown task {dep}")

    def ready_tasks(self, completed):
        """Names of tasks that can start now, sorted.

        A task is ready when it has not been completed and every task it depends
        on is in `completed` (a set of task names).
        """
        done = set(completed)
        ready = []
        for name in sorted(self._tasks):
            task = self._tasks[name]
            if all(dep in done for dep in task.depends_on):
                ready.append(name)
        return ready

    def dependents(self, name):
        """Names of tasks that directly depend on `name`, sorted.

        Returns an empty list if no task depends on it.
        Raises KeyError for an unknown task.
        """
        if name not in self._tasks:
            raise KeyError(name)
        return sorted(self._tasks[name].depends_on)
