#!/bin/python3

import sys

map = []

for line in sys.stdin:
        map.append([])
        for ch in line.strip():
                map[-1].append(ch)

# Part 1
nsq = 0
for y in range(len(map)):
        for x in range(len(map[y])):
                if map[y][x] == '#': # is this the TL corner of a square?
                        for r in range(1,min(len(map)-y,len(map[y])-x)):
                                if map[y+r][x+r]=='#' and map[y][x+r]=='#' and map[y+r][x]=='#':
                                        nsq += 1
print(nsq)

# Part 2
nsq = 0
for y in range(len(map)):
        for x in range(len(map[y])):
                if map[y][x] == '#':
                        for y1 in range(len(map)):
                                for x1 in range(len(map[y1])):
                                        if (y1 != y or x1 != x) and map[y1][x1] == '#':
                                                # got two distinct trees, check if they form one side of a square in one orientation
                                                if y+x1-x >= 0 and y+x1-x < len(map) and x+y-y1 >= 0 and x+y-y1 < len(map[0]) and map[y+x1-x][x+y-y1]=='#':
                                                        if y1+x1-x >= 0 and y1+x1-x < len(map) and x1+y-y1 >= 0 and x1+y-y1 < len(map[0]) and map[y1+x1-x][x1+y-y1]=='#':
                                                                nsq += 1
print(nsq/4)

# Part 2, slightly faster
trees = set()
nsq = 0
for y in range(len(map)):
        for x in range(len(map[y])):
                if map[y][x] == '#':
                        trees.add((y,x))
for t in trees:
        for t1 in trees:
                if t1 != t:
                        y=t[0]
                        x=t[1]
                        y1=t1[0]
                        x1=t1[1]
                        if (y+x1-x,x+y-y1) in trees and (y1+x1-x,x1+y-y1) in trees:
                                nsq += 1
print(nsq//4)
