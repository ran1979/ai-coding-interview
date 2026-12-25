# AI Coding Interview Templates

A collection of coding interview templates. Each folder at the top level is one self-contained
interview project. A candidate opens one folder, reads the code, fixes the bugs, and makes the
tests pass.

Folders can use **any programming language** (Python, Java, JavaScript, TypeScript, Go, ...).

## Structure

```
ai-coding-interview/
├── README.md              # this file
├── CLAUDE.md              # rules for building/maintaining the templates
├── 01-<topic>/            # one interview template
│   ├── README.md          # business overview, how to run tests, candidate steps
│   ├── src/               # 3–6 source files (with a bug and a performance problem)
│   ├── mock/              # mock data or generator used by the tests
│   └── tests/             # tests matching the source files
└── 02-<topic>/
    └── ...
```

Each template contains:

- **3–6 source files** with realistic business logic.
- **A broken test** caused by a real logic bug. The candidate must fix the logic.
- **At least two commented-out tests** whose expected values are `???`. The candidate must read the
  requirements, work out the correct value, and uncomment the test. These check understanding of the
  requirements, not just a green build.
- **A performance test** that fails on the naive implementation and passes only after the candidate
  optimizes run time or memory.
- **Mock data** (`mock/`): data files or a seeded generator, such as very long strings or large
  record sets. The performance test runs on this data, so the naive code is too slow or too
  memory-heavy and must be optimized.

## Candidate workflow (for every template)

1. Read the code and understand the logic.
2. Run the tests and fix failures in the tests.
3. Uncomment the tests, replace `???` with the correct value, and make all tests pass.

Each template's own `README.md` has the business context and the exact commands to run its tests.

## For maintainers

- Read `CLAUDE.md` before adding or changing a template. It defines the required structure,
  test types, and README content.
- Answer keys are never stored in the templates. Keep them outside the repo.
- Each template is standalone. There is no root-level build or test runner.
