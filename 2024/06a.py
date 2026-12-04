import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

direction = [[ 0, -1],
             [ 1,  0],
             [ 0,  1],
             [-1,  0]]

for data_file in data_in:
#if True:
#    data_file = data_in[0]

    data = readdata(data_file)
    for i, row in enumerate(data):
        if '^' in row:
            x = row.find('^')
            y = i
            break
    count = 1
    d = 0
    while -1 < x+direction[d][0] < len(data[0]) and -1 < y+direction[d][1] < len(data):
        #print(x,y,d,count)
        if data[y+direction[d][1]][x+direction[d][0]] != '#':
            if data[y][x] != 'X':
                data[y] = data[y][:x]+'X'+data[y][x+1:]
#                for row in data:
#                    print(row)
                count+=1
            x+=direction[d][0]
            y+=direction[d][1]
        else:
            d += 1
            if d >= len(direction):
                d=0
    print(count)
