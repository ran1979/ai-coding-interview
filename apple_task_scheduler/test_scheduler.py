import time
import unittest

from mock.generate_pipeline import large_pipeline
from scheduler import Scheduler
from task import Task

# Seconds allowed for the full simulated run of the large pipeline.
PERFORMANCE_BUDGET_SECONDS = 2.0


class TestTask(unittest.TestCase):

    def test_rejects_non_positive_duration(self):
        with self.assertRaises(ValueError):
            Task("deploy", 0)

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            Task("", 5)


class TestScheduler(unittest.TestCase):

    def test_tasks_without_dependencies_are_ready_at_start(self):
        s = Scheduler([Task("A", 1), Task("B", 1, ("A",))])
        self.assertEqual(s.ready_tasks(set()), ["A"])

    def test_dependent_becomes_ready_after_dependency(self):
        s = Scheduler([Task("A", 1), Task("B", 1, ("A",))])
        self.assertEqual(s.ready_tasks({"A"}), ["B"])

    def test_task_needs_all_dependencies(self):
        s = Scheduler([Task("A", 1), Task("C", 1), Task("B", 1, ("A", "C"))])
        self.assertEqual(s.ready_tasks(set()), ["A", "C"])

    def test_completed_task_is_not_ready_again(self):
        s = Scheduler([Task("A", 1), Task("B", 1, ("A",))])
        self.assertEqual(s.ready_tasks({"A"}), ["B"])

    def test_dependents_lists_tasks_that_depend_on_it(self):
        s = Scheduler([Task("A", 1), Task("B", 1, ("A",)), Task("C", 1, ("A",))])
        self.assertEqual(s.dependents("A"), ["B", "C"])

    def test_dependents_of_task_with_none_is_empty(self):
        s = Scheduler([Task("A", 1), Task("B", 1, ("A",))])
        self.assertEqual(s.dependents("B"), [])

    def test_unknown_dependency_is_rejected(self):
        with self.assertRaises(ValueError):
            Scheduler([Task("B", 1, ("missing",))])

    def test_duplicate_names_are_rejected(self):
        with self.assertRaises(ValueError):
            Scheduler([Task("A", 1), Task("A", 2)])

    # Uncomment once you understand the requirements. Replace ??? with the correct
    # value. Do not change the assertion just to make it pass.

    # def test_diamond_after_two_steps(self):
    #     s = Scheduler([
    #         Task("A", 1),
    #         Task("B", 1, ("A",)),
    #         Task("C", 1, ("A",)),
    #         Task("D", 1, ("B", "C")),
    #     ])
    #     self.assertEqual(s.ready_tasks({"A", "B"}), ???)


class TestSchedulerPerformance(unittest.TestCase):

    def test_full_run_of_large_pipeline_within_budget(self):
        tasks = large_pipeline()
        s = Scheduler(tasks)
        completed = set()

        spent = 0.0
        while len(completed) < len(tasks):
            start = time.perf_counter()
            ready = s.ready_tasks(completed)
            spent += time.perf_counter() - start
            completed.add(next(name for name in ready if name not in completed))

        self.assertLess(
            spent,
            PERFORMANCE_BUDGET_SECONDS,
            f"ready_tasks took {spent:.2f}s over the run, budget is {PERFORMANCE_BUDGET_SECONDS}s",
        )


if __name__ == "__main__":
    unittest.main()
