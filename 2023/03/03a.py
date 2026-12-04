#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-2])
day  = int(os.path.dirname(__file__).split("\\")[-1])
pz = Puzzle(day=day, year=year)

data = pz.input_data.split("\n")
#data = pz.examples[0].input_data.split("\n")

pprint(data[-1])
total=0
for y,line in enumerate(data):
   x = 0
   while x < len(line):
      l = 1
      if line[x].isnumeric():
         num = line[x]
         while x + l < len(line) and line[x+l].isnumeric():
            num += line[x+l]
            l += 1
         #print(num)
         found = False
         for y1 in [q for q in range(y-1,y+2) if q >= 0 and q < len(data)]:
            for x1 in [q for q in range(x-1,x+l+1) if q >= 0 and q < len(line)]:
               #print(y1,x1,data[y1][x1])
               if data[y1][x1] != '.' and not data[y1][x1].isnumeric():
                  found = True
         if found == True:
            total+=int(num)
      x += l
print(total)