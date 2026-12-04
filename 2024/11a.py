#!/usr/bin/env python3
import os, math, re
from pprint import pprint
from functools import cache
from itertools import combinations
from aocd.models import Puzzle
year = int(os.path.dirname(__file__).split("\\")[-1])
day  = int(os.path.basename(__file__).split(".")[0][:2])
pz = Puzzle(day=day, year=year)
data="125 17"

data = pz.input_data

blinks = 75
stones = [int(x) for x in data.split()]
print(stones)
@cache
def process_stone(stone):
   #print(stone)
   if stone == 0:
      stone = 1
      return [stone]
   elif len(str(stone))%2 == 0:
      l = int(len(str(stone))/2)
      stone = [int(str(stone)[:l]), int(str(stone)[l:])]
      return stone
   else:
      stone = stone * 2024
      return [stone]

for blink in range(blinks):
   temp_stones = []
   for s in stones:
      #print(temp_stones)
      temp_stones.extend(process_stone(s))
   stones = temp_stones
   print (blink, len(stones))
print(len(stones))