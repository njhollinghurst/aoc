#!/bin/python3

import sys
import copy
import math
import numpy as np

maps = [[]]
mapw = [0]
maph = [0]
robots = [[]]
shelters = [[]]

maxlen=0

for line in sys.stdin:
        ls=line.strip()
        if len(ls)==0:
                maps.append([])
                mapw.append(0)
                maph.append(0)
                robots.append([])
                shelters.append([])
                continue
        maps[-1].append([])
        for c in line.strip():
                if c=='@':
                        robots[-1].append((len(maps[-1])-1,len(maps[-1][-1])))
                        c='.'
                elif c=='S':
                        shelters[-1].append((len(maps[-1])-1,len(maps[-1][-1])))
                        c='.'
                maps[-1][-1].append(c)
                maph[-1]=len(maps[-1])
                if len(maps[-1][-1]) > mapw[-1]:
                        mapw[-1] = len(maps[-1][-1])

def pr(m):
        for i in range(len(m)):
                s=""
                for j in m[i]:
                        s+=j
                print(s)

# Part 1

def part1(m,r,s):
        # Dijkstra's algorithm. WKG maps reachable-but-unvisited locations to distance
        wkg = { }
        visited = { }
        wkg[r] = 0
        while s not in visited and len(wkg) > 0:
                dist=999999999
                pos=r
                for p in wkg: # this is not optimal but it will do
                        if wkg[p] < dist:
                                dist=wkg[p]
                                pos = p
                visited[pos]=dist
                wkg.pop(pos)
                if m[pos[0]][pos[1]+1] != '#' and (pos[0],pos[1]+1) not in visited:
                        if (pos[0],pos[1]+1) not in wkg or wkg[(pos[0],pos[1]+1)] > dist+1:
                                wkg[(pos[0],pos[1]+1)] = dist+1
                if m[pos[0]][pos[1]-1] != '#' and (pos[0],pos[1]-1) not in visited:
                        if (pos[0],pos[1]-1) not in wkg or wkg[(pos[0],pos[1]-1)] > dist+1:
                                wkg[(pos[0],pos[1]-1)] = dist+1
                if m[pos[0]+1][pos[1]] != '#' and (pos[0]+1,pos[1]) not in visited:
                        if (pos[0]+1,pos[1]) not in wkg or wkg[(pos[0]+1,pos[1])] > dist+1:
                                wkg[(pos[0]+1,pos[1])] = dist+1
                if m[pos[0]-1][pos[1]] != '#' and (pos[0]-1,pos[1]) not in visited:
                        if (pos[0]-1,pos[1]) not in wkg or wkg[(pos[0]-1,pos[1])] > dist+1:
                                wkg[(pos[0]-1,pos[1])] = dist+1
        return visited[s]

product = 1

for mn in range(len(maps)):
        sum = 0
        for rn in range(len(robots[mn])):
                sum += part1(maps[mn], robots[mn][rn], shelters[mn][rn])
        product *= sum
print(product)


# Part 2

def get_all_distances(m,ss):
        dd=[]
        for row in m:
                dd.append([999999999]*len(row))
        for si in range(len(ss)//2):
                s = (ss[2*si],ss[2*si+1])
                wkg = { }
                visited = { }
                wkg[s] = 0
                while len(wkg) > 0:
                        dist=999999999
                        pos=s
                        for p in wkg: # this is not optimal but it will do
                                if wkg[p] < dist:
                                        dist=wkg[p]
                                        pos = p
                        visited[pos]=dist
                        dd[pos[0]][pos[1]]=dist
                        wkg.pop(pos)
                        if m[pos[0]][pos[1]+1] != '#' and (pos[0],pos[1]+1) not in visited:
                                if (pos[0],pos[1]+1) not in wkg or wkg[(pos[0],pos[1]+1)] > dist+1:
                                        wkg[(pos[0],pos[1]+1)] = dist+1
                        if m[pos[0]][pos[1]-1] != '#' and (pos[0],pos[1]-1) not in visited:
                                if (pos[0],pos[1]-1) not in wkg or wkg[(pos[0],pos[1]-1)] > dist+1:
                                        wkg[(pos[0],pos[1]-1)] = dist+1
                        if m[pos[0]+1][pos[1]] != '#' and (pos[0]+1,pos[1]) not in visited:
                                if (pos[0]+1,pos[1]) not in wkg or wkg[(pos[0]+1,pos[1])] > dist+1:
                                        wkg[(pos[0]+1,pos[1])] = dist+1
                        if m[pos[0]-1][pos[1]] != '#' and (pos[0]-1,pos[1]) not in visited:
                                if (pos[0]-1,pos[1]) not in wkg or wkg[(pos[0]-1,pos[1])] > dist+1:
                                        wkg[(pos[0]-1,pos[1])] = dist+1
        return dd

def heuristic(pos,dd,n):
        metric = 0
        for i in range(n):
                metric = max(metric,dd[pos[2*i]][pos[2*i+1]])
        return metric

def part2(m,rr,ss):
        # Dijkstra's algorithm. WKG maps reachable-but-unvisited locations to distance
        dd = get_all_distances(m,ss)
        n = len(rr)//2
        wkg = { }
        wkgh = { }
        visited = { }
        wkg[rr] = 0
        wkgh[rr] = heuristic(rr,dd,n)
        wsort = [rr]
        print(rr,ss)
        while ss not in visited and len(wkg) > 0:
                pos = wsort[0]
                dist = wkg[pos]
                del wsort[0]
                del wkg[pos]
                del wkgh[pos]
                visited[pos]=dist
                # Now explore the effect of each command...
                for cmd in range(4):
                        di=[0,0,1,-1][cmd]
                        dj=[1,-1,0,0][cmd]
                        pos1=list(pos)
                        for ix in range(n):
                                if m[pos[2*ix]+di][pos[2*ix+1]+dj] != '#':
                                        pos1[2*ix] = pos[2*ix]+di
                                        pos1[2*ix+1] = pos[2*ix+1]+dj
                        pos1=tuple(pos1)
                        if pos1 not in visited and (pos1 not in wkg or wkg[pos1] > dist+1):
                                if pos1 in wkg:
                                        cost = wkgh[pos1]
                                        ix = 0
                                        ixhi = len(wsort)
                                        while ix+1 < ixhi:
                                                piv=(ix+ixhi)//2
                                                if wsort[piv]==pos1:
                                                        ixhi=piv+1
                                                        ix=piv
                                                        break
                                                c = wkgh[wsort[piv]]
                                                if c == cost:
                                                        ix=piv
                                                        ixhi=piv + 1
                                                        while ix>0 and wkgh[wsort[ix-1]]==c:
                                                                ix -= 1
                                                        while ixhi < len(wsort) and wkgh[wsort[ixhi]]==c:
                                                                ixhi += 1
                                                        break
                                                if c > cost:
                                                        ixhi = piv
                                                else:
                                                        ix=piv+1
                                        while ix <= ixhi:
                                                if wsort[ix]==pos1:
                                                        wsort.pop(ix)
                                                        break
                                                ix += 1
                                cost = dist + 1 + heuristic(pos1,dd,n)
                                ix = 0
                                ixhi = len(wsort)
                                while ix < ixhi:
                                        piv = (ix+ixhi)//2
                                        c = wkgh[wsort[piv]]
                                        if c == cost:
                                                ix = piv
                                                break
                                        elif c > cost:
                                                ixhi = piv
                                        else:
                                                ix = piv + 1
                                wsort.insert(ix, pos1)
                                wkgh[pos1] = cost
                                wkg[pos1] = dist + 1
        return visited[ss]

product = 1

for mn in range(len(maps)):
        rr=[]
        ss=[]
        for r in robots[mn]:
                rr+=list(r)
        for s in shelters[mn]:
                ss+=list(s)
        product *= part2(maps[mn],tuple(rr),tuple(ss))

print(product)



