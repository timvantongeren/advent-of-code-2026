# advent-of-code-2026

## Usage

```sh
uv run new 3          # create files for day 3
uv run solve 3 1      # print the answer of day 3 part 1 on the real input
uv run pytest tests/test_day3.py          # check day 3 against the examples
uv run pytest tests/test_day3.py::test_part1
```

`uv run new <day>` creates these files, skipping any that already exist. Run it again to add files that are missing.

- `src/day<N>/part1.py`, `part2.py`: each has a `solve(lines)` to fill in
- `data/day<N>/part<P>/test.txt`, `real.txt`: paste the example and your own input here
- `tests/test_day<N>.py`: fill in `PART<P>_EXAMPLE_ANSWER`

Inputs are passed to `solve` as lines without trailing newlines.
