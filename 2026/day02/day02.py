#!/bin/python3

import sys

foo_map = { 'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5 }

hist = [0, 0, 0, 0, 0, 0]

prog = sys.stdin.readline().strip()

# part 1

dist = 0
for ch in prog:
        i = foo_map[ch]
        hist[i] += 1  # <-- added for part 2
        f = dist % 6
        dist -= f;
        if i <= f:
            dist += 6
        dist += i

print(dist)

# part 2

dist = 0
while sum(hist):
    f = dist % 6
    for ix in range(f,f-6,-1):
        i = ix % 6
        if hist[i] > 0:
            hist[i] -= 1
            dist -= f;
            if i <= f:
                dist += 6
            dist += i
            break

print(dist)
