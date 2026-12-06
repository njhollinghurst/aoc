#!/bin/python3

import sys
import copy

links = { }

def add_conn(a,b):
        if a not in links:
                links[a] = set()
        links[a].add(b)

for line in sys.stdin:
        tmp0=line.strip().split('-')
        tmp1=tmp0[1].split(',')
        for t in tmp1:
                add_conn(int(t),int(tmp0[0]))
                add_conn(int(tmp0[0]),int(t))


# Part 1: Repeatedly remove corners and edges until only one node left

links1=copy.deepcopy(links)
while len(links1) > 1:
        edges = []
        for n in links1:
                if len(links1[n]) < 4:
                        edges.append(n)
        for n in edges:
                for n1 in links1[n]:
                        links1[n1].remove(n)
                        if len(links1[n1]) == 0:
                                links1
                del links1[n]

centre = list(links1.keys())[0]
print(centre)

# Part 2. Start by finding a corner then assign it to (0,0) and one of its neighbours to (0,1)
grid = [ ]
coords = { }

def add2grid(n,y,x):
        #print(f"add to grid {n} at ({y},{x})")
        while len(grid) <= y + 1:
                grid.append([])
        while len(grid[y]) <= x + 1:
                grid[y].append(-1)
        grid[y][x]=n
        coords[n] = (y,x)

for n in links:
        if len(links[n]) == 2:
                add2grid(n,0,0)
                for m in links[n]:
                        add2grid(m,0,1)
                        break
                break

# Now scan the grid in raster order
y = 0
while y < len(grid):
        x = 0
        while x < len(grid[y]):
                n = grid[y][x]
                if n < 0:
                        break
                nbrs = links[n]

                # Find the below neighbour
                for m in nbrs:
                        if m not in coords:
                                if x == 0 or (y+1 < len(grid) and grid[y+1][x-1] in links[m]):
                                              add2grid(m,y+1,x)
                                              break
                # Find the right neighbour
                for m in nbrs:
                        if m not in coords:
                                add2grid(m,y,x+1)
                                break
                x += 1
        y += 1

if 2026 in coords:
        ref = [47, 30, 29, 59, 56, 35]
        target = 2026
else:
        ref = [11, 20, 10, 22, 12, 20]
        target = 7

print(coords[1])
print(coords[2])
print(coords[3])
print(coords[target])

k = [ coords[1][0], coords[1][1], coords[2][0], coords[2][1], coords[target][0], coords[target][1] ]

if abs(coords[2][0]-coords[1][0]) != abs(ref[2]-ref[0]):  # transpose
        k = [ k[1], k[0], k[3], k[2], k[5], k[4] ]
if (k[2]-k[0] != ref[2]-ref[0]): # flip first coordinate
        k = [ -k[0], k[1], -k[2], k[3], -k[4], k[5] ]
if (k[3]-k[1] != ref[3]-ref[1]): # flip second coordinate
        k = [ k[0], -k[1], k[2], -k[3], k[4], -k[5] ]

print(f"{k[4] + ref[0] - k[0]},{k[5] + ref[1] - k[1]}")
