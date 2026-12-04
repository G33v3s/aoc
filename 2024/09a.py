#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-1])
day  = int(os.path.basename(__file__).split(".")[0][:2])
pz = Puzzle(day=day, year=year)
test_data="2333133121414131402"

data = test_data
data = pz.input_data

hdd = []
print(len(data))
id = 0
for i,c in enumerate(data):
   if i % 2 == 0:
      hdd.extend([id for x in range(int(c))])
      id += 1
   else:
      hdd.extend(['#' for x in range(int(c))])
print (len(hdd))
for i,c in enumerate(hdd):
   if i < len(hdd):
      if c == '#':
         end = hdd.pop(-1)
         while end == '#':
            end = hdd.pop(-1)
         if i >= len(hdd):
            if end != '#':
               hdd.append(end)
#            print(i, len(hdd), hdd[-10:])
            break
         hdd[i] = end
   else:
      break
#print ("\n\n\n\n",hdd,'#' in hdd)
result = 0   
for i,d in enumerate(hdd):
   result += i*d
print (len(hdd),result)

#6385074221797 too low
#6385338159127
