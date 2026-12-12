#!/bin/python3

import sys
import copy
import math
import numpy as np

# Comparison, bound, sign, offet
ops = [ ]

for line in sys.stdin:
        ls=line.strip().split()
        op = ['*', 0, 0, 0]
        if len(ls) > 8:
                op[0]=ls[7]
                op[1]=int(ls[8])
        if ls[2]=='acc':
                op[2]=1
                op[3]=int(ls[4])
        else:
                op[2]=-1
                op[3]=int(ls[2])
        ops.append(op)

print(ops)

# Part 1

def part1(i):
        for op in ops:
                cond=True
                if op[0]=='>':
                        cond = (i > op[1])
                elif op[0]=='<':
                        cond = (i < op[1])
                if cond:
                        i = op[2]*i + op[3]
        return i

print(part1(2026))


# Part 2

ops.reverse()

ranges = [ (2026,2026) ]

for op in ops:
        r1 = [ ]
        for rlo,rhi in ranges:
                rlo1 = (rlo - op[3]) * op[2]
                rhi1 = (rhi - op[3]) * op[2]
                if rlo1 > rhi1:
                        tmp=rlo1
                        rlo1=rhi1
                        rhi1=tmp
                # The range of numbers that can be mapped?
                if op[0]=='>' and rlo1 <= op[1]:
                        if rhi1 > op[1]:
                                r1.append((op[1]+1, rhi1))
                elif op[0]=='<' and rhi1 >= op[1]:
                        if rlo1 < op[1]:
                                r1.append((rlo1,op[1]-1))
                else:
                        r1.append((rlo1,rhi1))
                # The range of numbers that can pass without mapping?
                if op[0]=='<' and rhi >= op[1]:
                        if rlo >= op[1]:
                                r1.append((rlo,rhi))
                        else:
                                r1.append((op[1],rhi))
                elif op[0]=='>' and rlo <= op[1]:
                        if rhi <= op[1]:
                                r1.append((rlo,rhi))
                        else:
                                r1.append((rlo,op[1]))
        r1.sort()
        ix = 0
        while ix+1 < len(r1):
                if r1[ix][1] + 1 >= r1[ix+1][0]:
                        r1[ix+1] = (r1[ix][0],r1[ix+1][1])
                        r1.pop(ix)
                else:
                        ix+=1
        ranges = r1

count = 0
print(ranges)
for r in ranges:
        count += r[1] + 1 - r[0]
print(count)
