# CLAUDE.md — AI Coding Interview Templates

This repo is a collection of **AI coding interview templates**. Each top-level folder is one self-contained interview project. A candidate clones/opens one folder, reads it, fixes it, and makes its tests pass. Folders may use **any programming language** (Python, Java, JavaScript, TypeScript, Go, etc.). Each folder is independent: it has its own build/test tooling and must not depend on other folders.

Your job when working in this repo: create and maintain these templates following the rules below exactly.

## Folder structure (every template folder)

```
<template-folder>/
├── README.md              # Business-level overview + how to run tests + candidate steps
├── src/  (or language-equivalent source dir)
│   ├── <source file 1>
│   ├── ...                # 3–6 source files total
├── mock/  (or language-equivalent data dir)
│   └── <mock data files or generator code>   # data used by the tests (see "Mock data")
└── tests/  (or language-equivalent test dir)
    ├── <main test file>   # contains the broken test + commented-out tests + perf test
    └── ...                # corresponding test file(s) for the source files
```

- Folder name: lowercase, kebab-case, numbered for ordering, e.g. `01-order-pricing/`.
- Use the idiomatic layout for the language (e.g. `pom.xml`/`build.gradle` for Java, `package.json` for JS/TS, `pyproject.toml` or `requirements.txt` for Python, `go.mod` for Go). Include the minimal build/test config needed to run tests with one command.
- Each folder has **3–6 source files** and **corresponding test files** (one test file per source file, or grouped sensibly).

## Mock data (required, per template folder)

Every folder must include mock data used by the tests, either as data files or as generator code that builds the data at test time. This is critical for the performance test:

- The performance test must run on data large enough that the **naive implementation exceeds the time or memory limit**, and the optimized one passes. Examples: a mock file with very long strings, a large list of records, or a generator that produces 10^5–10^6 items.
- Mock data must be realistic for the business domain (valid records, plausible values), so it also supports the correctness tests.
- Keep data files reasonably small in the repo. If the data is huge, commit a generator (seeded for determinism) instead of the raw file, so tests run the same every time.
- Generated or large files must be deterministic (fixed seed) so the failing and passing behavior is reproducible.
- Verify that the naive code fails the perf test and an optimized version passes it before finishing a template.

## Required test content (per template folder)

1. **Broken logic test (required, at least 1 in the main test file).**
   A test that fails because of a real logic bug in one of the source files. The candidate must find the bug in the source code and fix the logic (not the test). The bug must be genuine and reflect a real requirement, not a typo-only or trivial syntax issue.

2. **Commented-out requirement tests (required, at least 2 per folder).**
   Written as normal tests but commented out, with the expected assertion value replaced by `???`, e.g.:
   ```python
   # def test_discount_applied_for_vip():
   #     assert calculate_total(vip_order) == ???
   ```
   - The purpose is to make the candidate read and understand the project requirements.
   - The correct value must be the **logically correct** answer derived from the README/business rules, never a value chosen to match current (possibly buggy) output.
   - If the correct value requires fixing the logic in a source file, that is expected and intended.
   - Verify by reasoning that the intended answer follows from the documented business rules before writing it into the template (the answer key is not stored in the repo; see "Answer key" below).

3. **Performance test (required, at least 1 per folder).**
   A test that asserts a run-time or space bound (e.g. completes 10^6 items in under N ms, or uses O(n) memory), which **fails with the naive implementation** and **passes only after the candidate optimizes** the code. The naive code must be correct but slow/space-heavy. Make the threshold generous enough that a reasonable optimized solution passes reliably, and tight enough that the naive one fails reliably. Keep the test runtime small (ideally under a few seconds when passing).

4. **Passing tests.** The rest of the tests should pass against the initial code, so the candidate sees a mostly-green suite with a few specific failures.

## Required README content (per template folder)

Each folder's `README.md` must contain:

- **Business overview (high level only):** what the system does for the business, who uses it, key terms. Do **not** describe the code, classes, functions, or algorithms — the candidate has to read the code themselves.
- **How to run the tests:** exact commands for install (if any) and test run, plus expected output shape (e.g. "you should see 1 failing test at start").
- **Candidate steps:**
  1. Read the code and understand the logic.
  2. Run the tests and fix failures in the tests (only where the test itself is wrong — not to hide a source bug).
  3. Uncomment the tests, replace `???` with the correct value, and make all tests pass.
  Keep this list verbatim so every template is consistent.
- Rule reminder: the correct assertion value must reflect the correct business logic — do not change assertions just to make them pass, and do not special-case code to satisfy a test.

## Answer key

Do not put answers in the template's README or in any file the candidate sees. If an answer key is needed for your own verification, keep it outside the repo (scratchpad) or as a clearly named file you are told not to commit. Before finishing a template, run its tests and confirm:
- Exactly the intended broken test(s) fail (the logic bug) and the perf test fails.
- All other active tests pass.
- Commented-out tests are actually commented out (not running).

## Working rules for Claude in this repo

- Create one folder at a time when asked; the user will inject the question content into each folder afterwards, so keep each folder's scaffolding clean and easy to extend.
- Do not add a root-level build system; each folder is standalone.
- Keep business descriptions in READMEs free of implementation detail.
- Do not commit or push unless explicitly asked. Do not create git repos unless asked.
- Never include personal details of the user in template content.
- When adding a new template, check existing folder numbers and use the next one.
- If a requirement here conflicts with a user instruction in the chat, follow the user and update this file.
