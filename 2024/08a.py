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
for a in ant.values():
   for i in a:
      for j in a:
         if i != j:
            diffx = i[0] - j[0]
            diffy = i[1] - j[1]
            an = (i[0] + diffx,i[1] + diffy)
#            print(i,j,an)
            if 0 <= an[0] < maxx and 0 <= an[1] < maxy:
               antinodes.add(an)
pprint(antinodes)
print(len(antinodes))
