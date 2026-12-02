#!python3

import os, math

# Name is usually 01a.py - day (0 padded) plus a / b for part 1 or 2 .py
basename = os.path.basename(__file__).split(".")[0][:-1]
# Assume input is saved as 01.txt and test input is 01x.txt - day (0 padded) .txt or x.txt for test input
data_in = [f'{basename}x.txt', f'{basename}.txt']
#data_in = [f'{basename}x.txt']

route = 'roygbvroygbv'
longroute = 'rvbgyo'

def readdata (file_in):
    in_file = open(file_in,'r')
    print(file_in + ":")
    data = []
    for line in in_file.readlines(): 
        data.append(line.strip())
    return data

for data in data_in:
    total = 0
    cursor = 'r'
    data_in = readdata(data)
    steps = {}
    for loc in longroute:
        steps[loc] = data_in[0].count(loc)
    print(steps)
    reroute = ''
    for loc in longroute:
        reroute += loc*steps[loc]
    print(reroute)
    for step in reroute:
        start = route.find(cursor)
        nexts = route[start+1:].find(step)+start+1
        total += nexts - start
        #print(step, start, nexts, total, route)
        cursor = step
    print(total)
        
