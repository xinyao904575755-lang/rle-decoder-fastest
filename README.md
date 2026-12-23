# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/xinyao904575755-lang/rle-decoder-fastest/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/xinyao904575755-lang/rle-decoder-fastest/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for make.fun competition
`u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`
(dispatch #402). $2.01 total, 4 paid places ($0.81 / $0.55 / $0.40 / $0.25),
free entry, deadline 2026-12-26T15:00:00Z.

## What it does

`main.py` reads the one run-length encoded line (e.g. `a3b2c1`) from the
single file in `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the
decoded string plus a single LF (e.g. `aaabbc\n`) to the matching file in
`MAKEFUN_OUTPUT_DIR` (fallback `/output`), exactly as the competition
kit's `competition.yaml` / `RULES.txt` require. Note the kit overrides
the brief's stdin/stdout wording: the grader mounts files, stdin is
empty and stdout is not read, so a stdin/stdout program would score 0.

## How it is fast

- No `re` import: loading the regex module costs more CPU per run than
  the whole decode on the long tests (the kit's own reference spends
  ~0.043-0.067 s per run on it).
- The letters and the counts are separated with two C-level
  `bytes.translate` passes; counts are parsed with `int()`.
- The hot loop emits runs from prebuilt tables (single bytes, and runs
  of 2-12 copies of every letter), with `bytearray.append` for count 1.
- Single buffered read, single buffered write.

## Local verification (Python 3.12.3; grader uses 3.13)

- Byte-exact output on all 6 public examples shipped in the kit
  (`ex1-brief`, `ex2-brief`, `ex3-one-pair`, `ex4-edges`,
  `p1-practice`, `p2-large`) and on 9 generated hidden-like cases
  (100k pairs, counts 1-9 / 10-13 / long tail / few letters / both caps
  / mostly ones / huge single count / no trailing LF / single pair).
- Benchmarks (trimmed mean of timed runs, `python3 -P -s`, CPU time):
  see the builder report. Fastest of the candidates tried, and clearly
  faster than the regex reference and the naive `+=` loop (the naive
  loop never finished one run on the 100k-pair cases: quadratic copy).

## Files

- `main.py` — the entry (stdlib only, no banned names).
- `LICENSE` — MIT (competition requires an OSI license).
