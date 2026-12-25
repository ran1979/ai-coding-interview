# Flight Router

## The business

An airline network connects airports in different cities with two-way flights. Each flight has a
duration in minutes. The planning team needs three things from the system:

1. **Fastest route:** the shortest travel time between two airports, counting flight time rather
   than the number of stops.
2. **Batch route answers:** answer many route questions at once, such as for a booking site that
   checks many trips in one request.
3. **Network coverage (bonus):** the fewest new flights needed so that every airport can reach
   every other airport.

## How to run the tests

Standard-library Python 3 only. No install step is needed. Run these from this folder:

```bash
python3 -m unittest -v                   # everything
python3 -m unittest test_flight_network  # network only
python3 -m unittest test_planner         # planner only
```

At the start, some tests fail because of bugs in the code. The performance test in
`test_planner` also fails until the batch answers are fast enough.

## Candidate steps

1. Read the code and understand the logic.
2. Run the tests and fix failures in the tests.
3. Uncomment the tests, replace `???` with the correct value, and make all tests pass.

## Rules

- Do not change any test file, except to uncomment tests and fill in `???`.
- Put your work in the source files. Each method's exact contract is in its docstring.
- A correct assertion value comes from the business rules, not from whatever the code returns today.

## Done when

`python3 -m unittest -v` is all green.
