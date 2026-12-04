#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-1])
day  = int(os.path.basename(__file__).split(".")[0][:2])
pz = Puzzle(day=day, year=year)
data="""RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE""".splitlines()

#data = pz.input_data.splitlines()

maxx=len(data[0])
maxy=len(data)

directions = ((0,-1),
         (-1,0) ,  (1,0),
              (0, 1))

@cache
def check_plot(xy):
   x = xy[0]
   y = xy[1]
   char = data[y][x]
   plot = True
   pmap = set([xy])
   fence = 0
   while plot == True:
      plot = False
      for d in directions:
         dx = x + d[0]
         dy = y + d[1]
         if 0 <= dx < maxx and 0 <= dy < maxy:
            if data[dy][dx] == char:
               l = len(pmap)
               pmap.add((dx,dy))
               if l < len(pmap):
                  plot = True
            else:
               fence += 1
         else:
            fence += 1
   return tuple(pmap), fence, len(pmap)


maps = set([])
for y,line in enumerate(data):
   for x,char in enumerate(line):
      plot, fence, size = check_plot((x,y))
      maps.add((plot,fence,size))
pprint(maps)
result = 0
for i in maps:
   result+=i[1] * i[2]
print(result)