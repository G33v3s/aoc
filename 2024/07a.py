#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
pz = Puzzle(day=7, year=2024)

op = ['+', '*']

input_data="""190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20"""

data = input_data
#data = pz.input_data

@cache
def process(a,ns):
   for i in range(3**(len(ns)-1)):
      ops = '{:012b}'.format(i)[-len(ns)+1:]
      result = ns[0]
      for j,o in enumerate(ops):
         if o == '0':
            result += ns[j+1]
         else:
            result *= ns[j+1]
      #print (ops, result)
      if result == a:
         return a
   return 0

value = 0
for d in data.splitlines():
   a, ns = d.split(":")
   ns = tuple([int(x) for x in ns.split()])
   value += process(int(a),ns)
#   pprint (eq)
print(value)