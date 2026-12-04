#!/bin/python3

import sys

cost = 0

# Rearrange Part 1 code into its own function, which will also handle part 2
# Find the shortest instruction length that can successfully make the code.
def foo(code):
        l = 1
        while l < len(code):
                instr = l*['?']
                mismatch = False
                for i in range(l):
                        if instr[i]=='?':
                                for p in range(i,len(code),l):
                                        if code[p]!='?':
                                                instr[i]=code[p]
                        for p in range(i,len(code),l):
                                if instr[i]!='?' and code[p]!='?' and instr[i]!=code[p]:
                                        mismatch = True
                                        break
                        if mismatch:
                                break
                if not mismatch:
                        break
                l += 1
        return l


longcode = "" # added for Part 2

for line in sys.stdin:
        code = line.strip()
        longcode += code;
        l = foo(code)
        cost += l
print(f"Total cost {cost}");

print(f"Part 2 cost {foo(longcode)}")
