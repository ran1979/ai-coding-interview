# Apple Infrastructure Task Scheduler

## Context

You are an infrastructure engineer at Apple. A teammate built a system to manage infrastructure
provisioning tasks across Apple's global edge network.

The system has two parts:

- **Scheduler**: keeps track of which provisioning tasks depend on which others, and reports which
  tasks are ready to run once some are finished.
- **Optimizer**: plans how to run all tasks across several workers so the whole deployment finishes
  as early as possible.

The code compiles and some tests pass. Your teammate left two bugs and two unimplemented methods
before going on leave. Your job is to find and fix them.

## How to run the tests

Standard-library Python 3 only. Run these from this folder:

```bash
python3 -m unittest -v                  # everything
python3 -m unittest test_scheduler      # scheduler only
python3 -m unittest test_optimizer      # optimizer only
python3 main.py                         # demo
```

## Your Tasks

Work through these steps in order:

1. **Explore the code**: read the codebase to understand the data model and the existing logic.
2. **Run the tests**: see which tests pass and which fail.
3. **Fix the bugs**: there are bugs in `scheduler.py`.
4. **Implement the optimizer**: `compute_execution_order()` and `parallel_schedule()` in
   `optimizer.py` are stubs. Implement them, then uncomment the corresponding tests in
   `test_optimizer.py`.

Also uncomment and fill in the `???` values in `test_scheduler.py`, using the business rules
rather than whatever the code returns today.

## Rules

- Do not change the existing test assertions. You may uncomment tests and fill in `???`.
- Each method's exact contract is in its docstring.
- Your implementation must finish the performance test in `test_scheduler.py` within its time budget.

## Done when

`python3 -m unittest -v` is all green.
