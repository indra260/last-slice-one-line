# Last Slice, One Line

[![make.fun competition](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/indra260/last-slice-one-line/rank.svg)](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/indra260/last-slice-one-line/reward.svg)](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)

An entry for the [Last Slice, One Line](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)
bounty on [make.fun](https://make.fun): one line, in the voice of the last
slice of pizza left in the box that nobody took.

## The line

> He opened the fridge at 2 a.m., looked straight at me, and took the leftover chicken. The chicken.

98 characters — inside the 140-character cap, one voice, and the punch lands
on the last two words.

Why this line won the internal duel of ten candidates: it is unmistakably
about the abandoned slice (fridge, 2 a.m., looked straight at me), it carries
a concrete detail (the leftover chicken), and it twists away from the obvious
cold-cheese / nobody-loves-me angles — the slice is not pitied, it is passed
over for chicken, twice.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt`, deterministically and byte-identically on every run.
It refuses to emit anything outside the 1–140 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
