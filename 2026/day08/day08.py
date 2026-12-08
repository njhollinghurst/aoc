#!/bin/python3

import sys
import copy
import math
import numpy as np

for line in sys.stdin:
        kv=line.strip().split(':')
        if kv[0]=='Seed':
                seed = kv[1].strip()
        elif kv[0]=='Password start':
                pw_start = int(kv[1])
        elif kv[0]=='Password length':
                pw_length = int(kv[1])

print(seed, pw_start, pw_length)

# Part 1

step=1
pw = seed
while len(pw) < pw_start + pw_length - 1:
        pw = pw + pw[0] if step==1 else pw + pw[2*step-2:step-2:-1]
        step += 1

print(pw[pw_start-1:pw_start-1+pw_length])

# Part 2

# Hmm, so the string only grows. The nth character never changes once defined.
# Can we find a function for the nth character? Obviously the first ones are
# the seed. The step in which each character is generated is a quadratic series.
# Once we know the step we should be able to figure out where it was copied from...

def charat(i): # indexing from zero
        global seed
        if i < len(seed):
                return seed[i]
        ix = i - len(seed)
        step = (1 + math.isqrt(1 + 8*ix)) // 2
        stepstart = (step*(step-1))//2
        stepend = (step*(step+1))//2
        assert(stepend > ix)
        return charat(step + (stepend - ix) - 2)

offset = 100000000000000
#offset = 0

str = ""
for i in range(offset + pw_start - 1, offset + pw_start - 1 + pw_length):
        str += charat(i)
print(str)

