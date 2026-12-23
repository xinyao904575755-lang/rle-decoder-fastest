"""Fastest run-length decoder (make.fun: Fastest Run-Length Decoder in Python 3.13).

Reads the one test line from the single file in MAKEFUN_INPUT_DIR
(falling back to /input) and writes the decoded string plus one LF to
the matching file in MAKEFUN_OUTPUT_DIR (falling back to /output).

Speed notes: no `re` import (loading it costs more CPU than the whole
decode on the long tests), the letters and the counts are separated with
two C-level bytes.translate passes, counts are parsed with int(), and
runs are emitted from small prebuilt tables so the hot loop stays short.
"""

import os

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
data = open(in_dir + "/" + name, "rb").read()

# The letters of the pairs, in order (digits and the LF removed).
letters = data.translate(None, delete=b"0123456789\n")
# The counts of the pairs, in order (letters turned into spaces, then split).
counts = data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()

out = bytearray()
append = out.append
extend = out.extend
toint = int
single = [bytes((c,)) for c in range(256)]
# Runs of 2-12 copies of every letter, built once: the small counts the
# hidden tests use most, so the hot loop avoids a multiply per pair.
runs = [[single[c] * n for n in range(13)] for c in range(97, 123)]

for ch, num in zip(letters, counts):
    n = toint(num)
    if n == 1:
        append(ch)
    elif n < 13:
        extend(runs[ch - 97][n])
    else:
        extend(single[ch] * n)
append(10)

open(out_dir + "/" + name[:-3] + ".out", "wb").write(out)
