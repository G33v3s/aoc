import re, sys, os
from pprint import pprint
from functools import cache

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
#data_in = [f'{basename}x.txt']

@cache
def readdata (file_in):
    in_file = open(file_in,'r')
    print(file_in,":")
    data = []
    for line in in_file.readlines():
        if line.strip():
            data.append(line.strip())
    return data

@cache
def check_nth_chars (n,line):
    seg = '?'*n
    for i,c in enumerate(line):
        s=i%n
        #print(seg, n, line, i,s)
        if c != '?' and seg[s] == '?':
            print(c,seg[s])
            seg=seg[:s]+c+seg[s+1:]
        if c != '?' and c != seg[s]:
            return False
    return True

colours = 'roygbv'

for data in data_in:
    max_len = 0
    data_in = readdata(data)
    total = 0
    for line_in in data_in:
        line = line_in.strip("?")
        if len(line) > max_len:
            max_len = len(line)
        bars = {}
        if len(line.strip("?")) > 1:
            for n, char in enumerate(line):
                if char in colours:
                    if char in bars:
                        bars[char].append(n+1)
                    else:
                        bars[char]=[n+1]
            if len(bars) == 1:
                #print(line, 1, "b")
                total += 1
            else:
                for n in range(2,len(line)+1):
                    #print(n)
                    if check_nth_chars(n,line):
                        print('break', n)
                        break
                total+=n
                #print(line, n, "A")
        else:
            #print(line, 1, "c")
            total += 1
    print(total)