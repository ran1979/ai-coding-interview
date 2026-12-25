"""Demo: shows which tasks are ready and, once implemented, the optimized plan."""

from optimizer import compute_execution_order, parallel_schedule
from scheduler import Scheduler
from task import Task


def main():
    tasks = [
        Task("provision-vm", 10),
        Task("configure-network", 5, ("provision-vm",)),
        Task("deploy-edge-cache", 15, ("configure-network",)),
        Task("run-smoke-tests", 4, ("deploy-edge-cache",)),
        Task("update-dns", 2, ("configure-network",)),
    ]

    scheduler = Scheduler(tasks)
    print("ready at start:", scheduler.ready_tasks(set()))
    print("ready after provision-vm:", scheduler.ready_tasks({"provision-vm"}))

    try:
        print("single-worker order:", compute_execution_order(tasks))
        makespan, _ = parallel_schedule(tasks, workers=2)
        print("makespan with 2 workers:", makespan)
    except NotImplementedError as error:
        print("optimizer:", error)


if __name__ == "__main__":
    main()
