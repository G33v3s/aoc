#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-2])
day  = int(os.path.dirname(__file__).split("\\")[-1])
pz = Puzzle(day=day, year=year)

data_in = pz.input_data.split("\n")
#data_in = pz.examples[0].input_data.split("\n")

data = data_in[0].split(" ")

#['[*9]', '[bksp]', '[1->9]', '[9]', '[0->6]', '[*8]', '[2]', '[/3]', '[oct]']

possible = set()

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

for i in range(len(data)):
   for j in range(len(data)):
      for k in range(len(data)):
         value = '0'
         value = press(data[i],value)
         possible.add(int(value))
         value = press(data[j],value)
         possible.add(int(value))
         value = press(data[k],value)
         possible.add(int(value))
print(possible,sum(possible))