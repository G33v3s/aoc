#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
pz = Puzzle(day=7, year=2024)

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
data = '7290: 6 8 6 15'

@cache
def base3(num):
    if num == 0:
        return '0'
    elif num == 1:
        return '1'
    else:
        return base3(num // 3) + str(num % 3)

@cache
def process(a,ns):
   for i in range(3**(len(ns)-1)):
      ops = base3(i).zfill(len(ns))[-len(ns)+1:]
      print(i, ops)
      tmp = list(ns)
      while '2' in ops:
         j = ops.find('2')
         tmp[j] = int(str(tmp[j])+str(tmp[j+1]))
         tmp.pop(j+1)
         if j == len(tmp)-1:
            ops = ops[:-1]
         else:
            ops = ops[:j] + ops[j+1:]
      print(tmp,ops)
      result = tmp[0]
      for j,o in enumerate(ops):
         if o == '0':
            result += tmp[j+1]
         else:
            result *= tmp[j+1]
      #print (ops, result)
      if result == a:
         return a
   return 0

value = 0
for d in data.splitlines():
   a, ns = d.split(":")
   ns = tuple([int(x) for x in ns.split()])
   eq = process(int(a),ns)
   print (a, eq)
   value += eq
print(value)