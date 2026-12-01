#!python3

import os, math

# Name is usually 01a.py - day (0 padded) plus a / b for part 1 or 2 .py
basename = os.path.basename(__file__).split(".")[0][:-1]
# Assume input is saved as 01.txt and test input is 01x.txt - day (0 padded) .txt or x.txt for test input
data_in = [f'{basename}x.txt', f'{basename}.txt']
#data_in = [f'{basename}x.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    print(file_in + ":")
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

for data in data_in:
    total = 0
    data_in = readdata(data)
    counts = {}
    for num in data_in:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1
    print (math.prod([int(v) for v in {k: v for k, v in sorted(counts.items(), key=lambda item: item[1])}][-3:]))
    

