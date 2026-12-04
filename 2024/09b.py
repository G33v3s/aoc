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
unmoved = []
#print(len(data))
id = 0
for i,c in enumerate(data):
   if i % 2 == 0:
      hdd.append([int(c),id])
      id += 1
   else:
      hdd.append([int(c),'#'])
length = len(hdd)
for q in range(length):
   done = False
   file = hdd.pop(-1)
   if file[1] == '#':
      unmoved.append(file)
      done = True
   else:
      for i,c in enumerate(hdd):
         if c[1] == '#':
            if c[0] >= file[0]:
               c[0] -= file[0]
 #              print(c,i,file)
               hdd.insert(i,file)
               unmoved.append([file[0],'#'])
               done = True
               break
   if done == False:
      unmoved.append(file)
#print(hdd)
#print (unmoved)
for i in range(len(unmoved)-1,-1,-1):
   hdd.append(unmoved[i])

done_hdd = []
for i in hdd:
   done_hdd.extend([i[1] for x in range(i[0])])

result = 0
for i,d in enumerate(done_hdd):
   if d != '#':
      result += i*d
   
print(result)
