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
    print(f"{max_x},{max_y}")
    total = 0
    for y, line in enumerate(data_in[:-1]):
        for x, char in enumerate(line[:-1]):
            if char == '#':
                for i in range(1,min([max_x-x,max_y-y])):
                    # Tried for ages to figure out the range here to do the rotations, but ultimately it was
                    # easier to just discard overflows. Not optimal, but it works.
                    for j in range(max_x):
                        if min([y+j,x+i,y+i+j,x-j,y+i,x+i-j])>=0 and max([y+j,x+i,y+i+j,x-j,y+i,x+i-j])<max_x:
                            if (data_in[y+j][x+i] == '#' and 
                                data_in[y+i+j][x+i-j] == '#' and
                                data_in[y+i][x-j] =='#'):
                                total += 1
    print(total)
    
