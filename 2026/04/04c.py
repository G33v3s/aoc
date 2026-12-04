import re, sys, os
from pprint import pprint
from functools import cache
from aocd import get_data

data_in = get_data(year=2026, day=4).split('\n')

@cache
def check_nth_chars (n,line):
    seg = '?'*n
    for i,c in enumerate(line):
        s=i%n
        #print(seg, n, line, i,s)
        if c != '?' and seg[s] == '?':
            #print(c,seg[s])
            seg=seg[:s]+c+seg[s+1:]
        if c != '?' and c != seg[s]:
            return False
    return True

colours = 'roygbv'

max_len = 0
total = 0
line=''
for line_in in data_in:
    line += line_in
print (line)
if len(line.strip("?")) > 1:
    for n in range(2,len(line)+1):
        #print(n)
        if check_nth_chars(n,line):
            print('break', n)
            break
    total=n
    #print(line, n, "A")
print(total)