#!/bin/python3

import sys

hist = {}

for line in sys.stdin:
    line = line.strip()
    n = int(line)
    if n not in hist:
        hist[n] = 1
    else:
        hist[n] += 1

# part 1
sortpairs = sorted(hist.items(), key=lambda item: item[1], reverse=True)
print(sortpairs[0][0] * sortpairs[1][0] * sortpairs[2][0])

# part 2
print(sortpairs[-1][0] * sortpairs[-2][0] * sortpairs[-3][0])
