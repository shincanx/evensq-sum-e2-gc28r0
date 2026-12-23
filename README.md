# Even-Square Sum, entry 2

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/shincanx/evensq-sum-e2-gc28r0/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/shincanx/evensq-sum-e2-gc28r0/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads one line of
space-separated integers — from the grader's `/input/<id>.in` file via
`MAKEFUN_INPUT_DIR`, or from standard input when no input file exists —
and writes the sum of the squares of the even integers as a single
decimal number to `/output/<id>.out` (via `MAKEFUN_OUTPUT_DIR`),
mirrored to `entry.txt`, and to standard output.

Odd integers are skipped by checking the parity of each token's last
byte (ASCII digit parity), so thousand-digit odd tokens are never
converted; even tokens use exact big-integer arithmetic. Empty input
answers `0`; negative evens, arbitrary whitespace, and integers far
beyond 64 bits are all handled. Local benchmark on 500,000 mixed
integers: 108.4 ms for the parity-skip loop versus 130.0 ms converting
every token.

Run it by hand:

```sh
echo "1 2 3 4" | python3 -P -s main.py   # prints 20
```
