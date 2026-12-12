#!/bin/python3

import sys
import copy
import math
import numpy as np

sys.setrecursionlimit(2000) # sorry

map = [ ]

maxlen=0

for line in sys.stdin:
        map.append(['#'])
        for c in line.strip():
                if c != '#':
                        maxlen += 1
                map[-1].append(c)
        map[-1].append('#')
map.append('#' * len(map[-1]))
map.insert(0, '#' * len(map[0]))

def possibilities(m,i,j):
        if m[i][j]!='.':
                return [m[i][j]]
        tbad = (m[i-1][j] in '#-LJ')
        lbad = (m[i][j-1] in '#|7J')
        rbad = (m[i][j+1] in '#|FL')
        bbad = (m[i+1][j] in '#-F7')
        tmust = (not tbad) and m[i-1][j] in '|F7'
        lmust = (not lbad) and m[i][j-1] in '-FL'
        rmust = (not rbad) and m[i][j+1] in '-7J'
        bmust = (not bbad) and m[i+1][j] in '|LJ'
        if tmust and bmust and not lmust and not rmust:
                return ['|']
        elif lmust and rmust and not tmust and not bmust:
                return ['-']
        elif lmust and tmust and not rmust and not bmust:
                return ['J']
        elif tmust and rmust and not bmust and not lmust:
                return ['L']
        elif lmust and bmust and not rmust and not tmust:
                return ['7']
        elif bmust and rmust and not lmust and not tmust:
                return ['F']
        else:
                can=[]
                if not tbad and not bbad and not lmust and not rmust:
                        can.append('|')
                if not lbad and not rbad and not tmust and not bmust:
                        can.append('-')
                if not lbad and not tbad and not rmust and not bmust:
                        can.append('J')
                if not tbad and not rbad and not lmust and not bmust:
                        can.append('L')
                if not lbad and not bbad and not rmust and not tmust:
                        can.append('7')
                if not bbad and not rbad and not lmust and not tmust:
                        can.append('F')
                return can

def complete(m):
        while True:
                changed=False
                for i in range(1,len(m)-1):
                        for j in range(1,len(m[i])-1):
                                if m[i][j]=='.':
                                        can = possibilities(m,i,j)
                                        if len(can)==1:
                                                m[i][j]=can[0]
                                                changed=True
                if not changed:
                        break

def cost(m):
        tot=0
        for i in range(1,len(m)-1):
                for j in range(1,len(m[i])-1):
                        if m[i][j]=='|':
                                tot += 2*(i + 1000*(j-1))
                        elif m[i][j]=='-':
                                tot += 3*(i + 1000*(j-1))
                        elif m[i][j]=='F':
                                tot += 5*(i + 1000*(j-1))
                        elif m[i][j]=='7':
                                tot += 7*(i + 1000*(j-1))
                        elif m[i][j]=='L':
                                tot += 11*(i + 1000*(j-1))
                        elif m[i][j]=='J':
                                tot += 13*(i + 1000*(j-1))
        return tot

def pr(m):
        for i in range(len(m)):
                s=""
                for j in m[i]:
                        s+=' ' if j=='.' else j
                print(s)

# Part 1

complete(map)
pr(map)
print(cost(map))

# Part 2 -- horribly slow!

def pathlen(iz,jz):
        d=0
        i0=iz
        j0=jz
        i=iz
        j=jz
        while True:
                i1=i
                j1=j
                if map[i][j]=='-':
                        j1 = j+1 if (j>j0) else j-1
                elif map[i][j]=='|':
                        i1 = i+1 if (i>i0) else i-1
                elif map[i][j]=='F':
                        if j==j0:
                                j1 = j+1
                        else:
                                i1 = i+1
                elif map[i][j]=='7':
                        if j==j0:
                                j1 = j-1
                        else:
                                i1 = i+1
                elif map[i][j]=='L':
                        if j==j0:
                                j1 = j+1
                        else:
                                i1 = i-1
                elif map[i][j]=='J':
                        if j==j0:
                                j1 = j-1
                        else:
                                i1 = i-1
                else:
                        return maxlen
                i0=i
                j0=j
                i=i1
                j=j1
                d+=1
                if i==iz and j==jz:
                        break
        return d

def foo(i,j):
        while True:
                j1=j+1
                i1=i
                if j1+1 >= len(map[i]):
                        i1+=1
                        j1=1
                if i1 >= len(map):
                        return pathlen(1,1)==maxlen
                if map[i][j]=='.':
                        c=possibilities(map,i,j)
                        #print(i,j,c,len(undolist))
                        for k in c:
                                map[i][j]=k
                                if pathlen(i,j) >= maxlen and foo(i1,j1):
                                        return True
                                map[i][j]='.'
                        return False
                elif map[i][j]=='J' and pathlen(i,j) < maxlen:
                        return False
                j=j1
                i=i1

print(foo(1,1))
pr(map)
print(cost(map))

