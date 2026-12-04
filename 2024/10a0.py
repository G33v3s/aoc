#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-1])
day  = int(os.path.basename(__file__).split(".")[0][:2])
pz = Puzzle(day=day, year=year)
data="""89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732
"""

data = pz.input_data

directions = [ (0,-1),
         (-1, 0) ,   (1, 0),
               (0, 1) ]

maxx=len(data.splitlines()[0])
maxy=len(data.splitlines())
tmap=tuple(data.splitlines())

@cache
def trail(th):
   t = set([(th[0],th[1],0)])
   c = set([])
   while len(t) > 0:
      n = t.pop()
      h = n[2] + 1
      for d in directions:
         x = n[0] + d[0]
         y = n[1] + d[1]
         if 0 <= x < maxx and 0 <= y < maxy:
            if tmap[y][x] == str(h):
               if tmap[y][x] == str(9):
                  c.add((x,y))
                  #print (c, 9, (x,y))
               else:
                  #print (h, (x,y))
                  t.add((x,y,h))
   return len(c)

total = 0
for y,line in enumerate(tmap):
   for x, h in enumerate(line):
      if h == '0':
         print(x,y)
         total += trail((x,y))

print(total)