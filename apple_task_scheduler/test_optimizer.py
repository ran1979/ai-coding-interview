import unittest

from optimizer import compute_execution_order, parallel_schedule
from task import Task


class TestOptimizer(unittest.TestCase):

    # The optimizer functions are stubs. Implement them in optimizer.py, then
    # uncomment these tests. Replace ??? with the correct value. Do not change
    # the assertion just to make it pass.

    # def test_single_worker_runs_longest_critical_path_first(self):
    #     # A (3 min) must finish before B (2 min). C (10 min) is independent.
    #     tasks = [Task("A", 3), Task("B", 2, ("A",)), Task("C", 10)]
    #     self.assertEqual(compute_execution_order(tasks), ???)

    # def test_single_worker_makespan_is_sum_of_durations(self):
    #     tasks = [Task("A", 3), Task("B", 2, ("A",)), Task("C", 10)]
    #     makespan, _ = parallel_schedule(tasks, workers=1)
    #     self.assertEqual(makespan, ???)

    # def test_independent_tasks_split_across_workers(self):
    #     tasks = [Task("A", 5), Task("B", 5), Task("C", 5)]
    #     makespan, _ = parallel_schedule(tasks, workers=2)
    #     self.assertEqual(makespan, ???)

    # def test_two_workers_overlap_a_chain_with_an_independent_task(self):
    #     tasks = [Task("A", 3), Task("B", 2, ("A",)), Task("C", 10)]
    #     makespan, _ = parallel_schedule(tasks, workers=2)
    #     self.assertEqual(makespan, ???)

    pass


if __name__ == "__main__":
    unittest.main()
