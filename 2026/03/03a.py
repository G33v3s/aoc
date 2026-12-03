import re, sys, os
from pprint import pprint

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
#data_in = [f'{basename}x.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    print(file_in,":")
    data = []
    for line in in_file.readlines():
        if line.strip():
            data.append(line.strip())
    return data

for data in data_in:
    data_in = readdata(data)
    max_x=len(data_in[0])
    max_y=len(data_in)
    total = 0
    for y, line in enumerate(data_in):
        for x, char in enumerate(line):
            if char == '#':
                if x >= y:
                    for i in range(1,max_x-x):
                        if (data_in[y][x+i] == '#' and 
                            data_in[y+i][x] == '#' and
                            data_in[y+i][x+i] =='#'):
                            print((x,y),(x+i,y),(x,y+i),(x+i,y+i))
                            total += 1
                else:
                    for i in range(1,max_y-y):
                        if (data_in[y][x+i] == '#' and
                            data_in[y+i][x] == '#' and
                            data_in[y+i][x+i] =='#'):
                            print((x,y),(x+i,y),(x,y+i),(x+i,y+i))
                            total += 1
    print(total)