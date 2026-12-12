#!/bin/python3

import sys
import copy
import math
import numpy as np

recursive = { }
mundane = { }
W=0
H=0

tag=''
rdstate=0
for line in sys.stdin:
        ls=line.strip()
        if "Room" in ls:
                tag=ls[-3]
                rdstate = 1
                recursive[tag]=[]
                mundane[tag]=[]
        elif len(ls)==0:
                rdstate += 1
        elif rdstate == 2:
                recursive[tag].append(ls)
        elif rdstate == 3:
                mundane[tag].append(ls)
                W=len(ls)
                H=len(mundane[tag])

print(W,H)

# Let's explore the mundane rooms from edge to edge.
# Distance is inside-to-inside (add 1 for a connection)

def corner_distance(m,ix0,ix1):
        i0=([0,1,1,2][ix0]*(H-1))//2
        j0=([1,0,2,1][ix0]*(W-1))//2
        i1=([0,1,1,2][ix1]*(H-1))//2
        j1=([1,0,2,1][ix1]*(W-1))//2
        if m[i0][j0]=='#' or m[i1][j1]=='#':
                return -1   # never happens IRL but useful for test inputs
        dd=[]
        for i in range(H):
                dd.append([-1]*W)
        dd[i0][j0]=0
        visited=set()
        wkg={}
        wkg[(i0,j0)]=0
        while (i1,j1) not in visited and len(wkg) > 0:
                dist=-1
                pos=(-1,-1)
                for w in wkg:
                        if dist < 0 or wkg[w] < dist:
                                pos = w
                                dist = wkg[w]
                del wkg[pos]
                dd[pos[0]][pos[1]]=dist
                visited.add(pos)
                if pos[0] > 0 and m[pos[0]-1][pos[1]] !='#' and (pos[0]-1,pos[1]) not in visited:
                        if (pos[0]-1,pos[1]) not in wkg or wkg[(pos[0]-1,pos[1])] > dist+1:
                                wkg[(pos[0]-1,pos[1])] = dist+1
                if pos[0]+1 < H and m[pos[0]+1][pos[1]] !='#' and (pos[0]+1,pos[1]) not in visited:
                        if (pos[0]+1,pos[1]) not in wkg or wkg[(pos[0]+1,pos[1])] > dist+1:
                                wkg[(pos[0]+1,pos[1])] = dist+1
                if pos[1] > 0 and m[pos[0]][pos[1]-1] !='#' and (pos[0],pos[1]-1) not in visited:
                        if (pos[0],pos[1]-1) not in wkg or wkg[(pos[0],pos[1]-1)] > dist+1:
                                wkg[(pos[0],pos[1]-1)] = dist+1
                if pos[1]+1 < W and m[pos[0]][pos[1]+1] !='#' and (pos[0],pos[1]+1) not in visited:
                        if (pos[0],pos[1]+1) not in wkg or wkg[(pos[0],pos[1]+1)] > dist+1:
                                wkg[(pos[0],pos[1]+1)] = dist+1
        return dd[i1][j1]


icons = { }

connectivity=[{}]

for mc in mundane:
        print(mc)
        m=mundane[mc]
        for i in range(H):
                print(m[i])
        tl = corner_distance(m,0,1)
        tr = corner_distance(m,0,2)
        tb = corner_distance(m,0,3)
        lr = corner_distance(m,1,2)
        lb = corner_distance(m,1,3)
        rb = corner_distance(m,2,3)
        print("TL", tl)
        print("TR", tr)
        print("TB", tb)
        print("LR", lr)
        print("LB", lb)
        print("RB", rb)
        if tb>0 and tl<0 and tr<0:
                ic='|'
        elif lr>0 and tl<0 and lb<0:
                ic='-'
        else:
                a = 1 if tl>0 else 0
                a += 2 if tr>0 else 0
                a += 4 if lb>0 else 0
                a += 8 if rb>0 else 0
                ic='#\'`^.<\\+,/>+v+++'[a]
        print("Signature:", ic)
        icons[mc]=ic
        connectivity[0][mc]=[tl,tr,tb,lr,lb,rb]

for rc in recursive:
        print(rc)
        for i in range(H):
                s=''
                for j in range(W):
                        s+=icons[recursive[rc][i][j]]
                print(s)

# OK let's guess that Eric has given us the nice constraint that any tile at
# any scale can only ever be entered/exited through the centre of each face!

def corner_distance_recursive(depth,m,ix0,ix1):
        # Locations are now edge positions on a quincunx grid!
        i0=[0,1,1,2][ix0]*H
        j0=[1,0,2,1][ix0]*W
        i1=[0,1,1,2][ix1]*H
        j1=[1,0,2,1][ix1]*W
        dd=[]
        for i in range(2*H+1):
                dd.append([-1]*(2*W+1))
        dd[i0][j0]=0
        visited=set()
        wkg={}
        wkg[(i0,j0)]=0
        while (i1,j1) not in visited and len(wkg) > 0:
                dist=-1
                pos=(-1,-1)
                for w in wkg:
                        if dist < 0 or wkg[w] < dist:
                                pos = w
                                dist = wkg[w]
                del wkg[pos]
                dd[pos[0]][pos[1]]=dist
                visited.add(pos)
                # From a given point there are now 6 possible moves
                if not (pos[0]&1):
                        vv=[(-2,0,2),(2,0,2),(-1,-1,4),(-1,1,5),(1,-1,0),(1,1,1)]
                else:
                        vv=[(0,-2,3),(0,2,3),(-1,-1,1),(-1,1,0),(1,-1,5),(1,1,4)]
                for v in vv:
                        p1=(pos[0]+v[0],pos[1]+v[1])
                        if p1[0] >= 0 and p1[0] <= 2*H and p1[1] >= 0 and p1[1] <= 2*W:
                                gridi=(2*pos[0]+v[0])//4
                                gridj=(2*pos[1]+v[1])//4
                                transit=connectivity[depth-1][m[gridi][gridj]][v[2]]
                                if transit > 0:
                                        dist1 = dist + 1 + transit
                                        if p1 not in visited and (p1 not in wkg or wkg[p1] > dist1):
                                                wkg[p1]=dist1
        dist = dd[i1][j1]
        if dist > 0:
                dist -= 1
        return dist

print(corner_distance_recursive(1,recursive['T'],1,2))

for depth in range(1,10):
        connectivity.append({})
        for rc in recursive:
                r=recursive[rc]
                tl = corner_distance_recursive(depth,r,0,1)
                tr = corner_distance_recursive(depth,r,0,2)
                tb = corner_distance_recursive(depth,r,0,3)
                lr = corner_distance_recursive(depth,r,1,2)
                lb = corner_distance_recursive(depth,r,1,3)
                rb = corner_distance_recursive(depth,r,2,3)
                connectivity[depth][rc]=[tl,tr,tb,lr,lb,rb]
                print(depth,rc,lr)

print(connectivity[9]['T'][3])
