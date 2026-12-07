#!/bin/python3

import sys
import copy
import numpy as np

# Part 1

rules = [ ]
known = { }
allnodes = set()

for line in sys.stdin:
        words=line.strip().split(' ')
        allnodes.add(words[0])
        if words[2]=='at':
                xy = words[3].split(',')
                known[words[0]]=(int(xy[0]), int(xy[1]))
        elif words[2]=='between':
                allnodes.add(words[3])
                allnodes.add(words[5])
                rules.append([words[0], 'between', 0, 0, words[3], words[5]])
        elif words[3]=='from':
                xy = words[2].split(',')
                allnodes.add(words[4])
                rules.append([words[0], 'from', int(xy[0]), int(xy[1]), words[4], ""])

count = 0
while "SHOVEL" not in known:
        print(f"Iteration {count}, known {len(known)}")
        count += 1
        oldlen = len(known)
        for r in rules:
                if r[1] == 'between' and r[4] in known and r[5] in known:
                        known[r[0]] = ((known[r[4]][0]+known[r[5]][0]) // 2, (known[r[4]][1]+known[r[5]][1]) // 2 )
                elif r[1] == 'from' and r[4] in known:
                        known[r[0]] = (known[r[4]][0]+r[2], known[r[4]][1]+r[3] )
                elif r[1] == 'from' and r[0] in known:
                        known[r[4]] = (known[r[0]][0]-r[2], known[r[0]][1]-r[3] )
        if len(known) == oldlen:
                break

print(known["SHOVEL"])

# The above doesn't work for Part 2, we have to try something different...
# This feels horribly reminiscent of 2025 Day 10.

unknowns = allnodes - known.keys()
print(f"Total nodes: {len(allnodes)}, known: {len(known)}, unknown: {len(unknowns)}")

name2index = { }
index2name = [ ]
for n in unknowns:
        name2index[n] = len(index2name)
        index2name.append(n)

for xy in range(2):
        equations = []
        values = []
        for r in rules:
                if r[1]=='from':
                        anyunknowns=False
                        e = [0]*len(unknowns)
                        val = r[2+xy]
                        if r[0] in unknowns:
                                anyunknowns=True
                                e[name2index[r[0]]]=1
                        else:
                                val -= known[r[0]][xy]
                        if r[4] in unknowns:
                                anyunknowns=True
                                e[name2index[r[4]]]=-1
                        else:
                                val += known[r[4]][xy]
                        if anyunknowns:
                                equations.append(e)
                                values.append(val)
                else:
                        assert(r[1]=='between')
                        anyunknowns=False
                        e = [0]*len(unknowns)
                        val = 0
                        if r[0] in unknowns:
                                anyunknowns=True
                                e[name2index[r[0]]]=2
                        else:
                               val -= 2*known[r[0]][xy]
                        if r[4] in unknowns:
                                anyunknowns=True
                                e[name2index[r[4]]]=-1
                        else:
                               val += known[r[4]][xy]
                        if r[5] in unknowns:
                                anyunknowns=True
                                e[name2index[r[5]]]=-1
                        else:
                               val += known[r[5]][xy]
                        if anyunknowns:
                                equations.append(e)
                                values.append(val)
        A = np.matrix(equations)
        b = np.matrix(values).T
        P = np.linalg.pinv(A)
        foo = np.linalg.matmul(P,b)
        print(foo[name2index["X"]])
