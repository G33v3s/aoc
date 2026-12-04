#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-1])
day  = int(os.path.basename(__file__).split(".")[0][:2])
pz = Puzzle(day=day, year=year)
input_data="""............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............"""

data = input_data
data = pz.input_data

ant = {}
for y, d in enumerate(data.splitlines()):
   for x, c in enumerate(d):
      if c != '.':
         if c not in ant:
            ant[c] = []
         ant[c].append((x,y))
pprint(ant)
value = 0
maxy = len(data.splitlines())
maxx = len(data.splitlines()[0])
antinodes = set([])
lines = set([])
for a in ant.values():
   for i in a:
      for j in a:
         if i != j:
            diffx = i[0] - j[0]
            diffy = i[1] - j[1]
            m = diffy/diffx
            c = i[1] - m*i[0]
            lines.add((round(m,5),round(c,5)))

for x in range(maxx):
   for y in range(maxy):
      for i in lines:
         m = i[0]
         c = i[1]
         if round(m*x+c-y,3) == 0.0:
            antinodes.add((x,y))
pprint(antinodes)
print(len(antinodes))
