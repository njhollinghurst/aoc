#!/bin/python3

import sys

cost = 0

buttons = [ ]

def foo(b, n):
        if b[0]=='b':
                return n // 10
        elif b[0]=='/':
                return n // int(b[1:])
        elif b[0]=='*':
                return n * int(b[1:])
        elif b[0]=='o':
                return int(f"{n:o}")
        elif '>' in b:
                bb = b.split('-')
                bb[1] = bb[1][1:]
                return int(str(n).replace(bb[0],bb[1]))
        else:
                return n * 10**len(b) + int(b)


for line in sys.stdin:
        b = line.strip().split(' ')
        buttons += b
buttons = [s[1:-1] for s in buttons]

print(buttons)

# Originally written as Part 1, but Part 2 is so similar
# that I have re-used nearly all the same code:

for part in range(1,3): # silly Python ranges
        reachable = set()
        reachable.add(0)
        for it in range(3 if part == 1 else 9999):
                s1 = set()
                for n in reachable:
                        for b in buttons:
                                n1 = foo(b,n)
                                #print(f"Applying {b} to {n} gives {n1}")
                                if (n1 <= 9999 or part == 1) and n1 not in reachable and n1 not in s1:
                                        s1.add(n1)
                if len(s1) == 0:
                        break
                reachable |= s1

        print(sum(reachable))
