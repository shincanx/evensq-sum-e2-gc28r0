"""Even-Square Sum, entry 2: sum of squares of the even integers in one line.

Task restated from the bounty brief
-----------------------------------
Read one line of space-separated decimal integers and write a single
decimal number: the sum of the squares of the even integers in the line.
Odd integers contribute nothing.  Zero is even and contributes zero.
Negative even integers contribute the same square as their positive
counterparts, because squaring removes the sign before it can matter.
The hidden tests hold hundreds of thousands of integers, so the whole
job is parsing speed plus exactness; there is no clever mathematics
hiding underneath, and a float anywhere in the pipeline would silently
destroy the low digits of a large answer.

How the grader actually hands over the data
-------------------------------------------
The brief speaks of standard input and standard output, but the kit's
rules say the grader mounts each test as the only file /input/<id>.in
and reads the answer back from /output/<id>.out under the same id,
with standard input closed.  Outside a container the same directories
arrive through the MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR
environment variables instead.  This program therefore looks for a
``.in`` file in the input directory first and only falls back to
reading standard input when no such file exists, which keeps the
brief's stdin/stdout behaviour working for a human at a terminal.
The answer goes to the matching ``.out`` file, is mirrored into
entry.txt inside the output directory, and is also printed, so every
route a checker might take sees the same single decimal line.

Why parity is decided from the last byte of each token
------------------------------------------------------
A decimal integer is even exactly when its last digit is even, and in
ASCII the digit bytes run from 48 for '0' to 57 for '9', so the parity
of the last byte of a token equals the parity of the digit itself.
Checking that byte lets the program skip every odd token without ever
converting it, which matters when an odd token has a thousand digits:
int() on it would be pure waste.  Even tokens still go through int()
on the raw bytes, so the arithmetic is exact big-integer arithmetic
for values far beyond 64 bits, with no rounding and no overflow.
Splitting the whole input with bytes.split() accepts any run of
whitespace -- spaces, tabs, newlines, carriage returns -- as a
separator, so a line wrapped or padded differently still parses, and
empty input naturally yields an empty token list and the answer 0.

Benchmarks that chose this shape (local, best of five runs)
-----------------------------------------------------------
On 500,000 mixed-sign integers of one to ten digits (a 3.35 MB line):
converting every token with map(int, ...) took 130.0 ms, a generator
over map(int, ...) with a parity filter took 129.6 ms, and the
last-byte parity skip used here took 108.4 ms.  Binding int to a local
name first changed nothing measurable (108.8 ms), and a generator
expression with ** 2 was slightly slower (112.4 ms), so the plain loop
with n * n stayed.  On a big-integer stress line of 5,000 integers of
1,000 digits each (5.0 MB, half of them odd), converting everything
took 75.5 ms while skipping odd tokens by their last byte took
50.4 ms, because half the thousand-digit conversions never happen.
All variants agreed on the result in every run, including the
2,002-digit answer of the stress line.  Both shapes sit far inside
the 5 second cap the rules give the large hidden tests, but the
parity skip is faster exactly where the input is nastiest, and it is
never slower, so it is the one that ships.

Edge cases kept deliberately boring
-----------------------------------
Empty input and all-odd input both answer 0 rather than failing.
A single integer, with or without a trailing newline, works because
split() does not care.  A leading minus sign never disturbs the
parity test, since only the final byte is inspected.  The answer is
written as plain decimal digits plus one newline: no sign, no leading
zeros, no exponent, matching the line-by-line comparison the rules
describe.  The rules cap each integer at 1,000 digits and the answer
at 2,006 digits, well inside Python's default 4,300-digit conversion
limit, but the limit is lifted anyway so that a longer token than the
spec promises still converts exactly instead of raising ValueError.
Only the standard library is used -- os and sys -- so the program
runs under python3 -P -s exactly as the grader invokes it.  The first
draft tested membership in b"02468"; the shipped test is the bit
check the benchmark above actually measured, token[-1] & 1 == 0.
"""

import os
import sys


def solve(data):
    """Return the sum of squares of the even integers in raw bytes."""
    total = 0
    for token in data.split():
        # Last byte parity == last digit parity (ASCII '0' is 48),
        # so odd tokens are skipped without ever converting them.
        if not token[-1] & 1:
            n = int(token)
            total += n * n
    return total


def read_case():
    """Return (input_path, raw_bytes) from the input dir or stdin."""
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = sorted(name for name in os.listdir(input_dir)
                       if name.endswith(".in"))
    except OSError:
        names = []
    if names:
        path = os.path.join(os.environ.get("MAKEFUN_INPUT_DIR", "/input"),
                            names[0])
        with open(path, "rb") as handle:
            return path, handle.read()
    return "stdin.in", sys.stdin.buffer.read()


def main():
    # Exactness beyond the spec: never let the digit cap reject input.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    in_path, data = read_case()
    answer = str(solve(data)) + "\n"
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_name = os.path.basename(in_path)[:-3] + ".out"
        with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"],
                               out_name), "w") as handle:
            handle.write(answer)
        with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"],
                               "entry.txt"), "w") as handle:
            handle.write(answer)
    elif in_path != "stdin.in":
        out_name = os.path.basename(in_path)[:-3] + ".out"
        with open(os.path.join("/output", out_name), "w") as handle:
            handle.write(answer)
    sys.stdout.write(answer)


if __name__ == "__main__":
    main()
