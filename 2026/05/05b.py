#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-2])
day  = int(os.path.dirname(__file__).split("\\")[-1])
pz = Puzzle(day=day, year=year)

data_in = {}
for eg, d in enumerate(pz.examples):
   data_in['eg'+str(eg)] = d.input_data.split("\n")
data_in['main']=pz.input_data.split("\n")

@cache
def press (button, value):
   button = str(button).strip("[").strip("]")
   if '*' in button:
      return str(int(button.strip("*")) * int(value))
   elif '/' in button:
      return str(int(int(value) / int(button.strip("/"))))
   elif '->' in button:
      fromc,toc = button.split("->")
      return value.replace(fromc,toc)
   elif 'bksp' in button:
      return value[:-1] or '0'
   elif 'oct' in button:
      return str(oct(int(value)))[2:]
   else:
      return value + button

for k,v in data_in.items():
   print(k,':')
   data = v[0].split(" ")

   possible = set()
   d = 1
   next_iter = set({"0"})
   while d > 0:
      prev = frozenset(possible)
      for j in next_iter:
         for i in range(len(data)):
            res = press(data[i],str(j))
            if len(res) <= 4:
               possible.add(int(res))
      next_iter = possible.difference(prev)
      d = len(next_iter)
   print(len(possible),sum(possible))