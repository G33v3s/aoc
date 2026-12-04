import os, re, copy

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
dir_str='^>,<'

def checkroute(data):
    for i, row in enumerate(data):
        if 'S' in row:
            x = row.find('S')
            y = i
            break
    start = [x,y]
    count = 1
    d = 0
    while -1 < x+direction[d][0] < len(data[0]) and -1 < y+direction[d][1] < len(data):
        if data[y+direction[d][1]][x+direction[d][0]] != '#':
            if data[y][x] == '.' or data[y][x] == 'S':
                data[y] = data[y][:x]+dir_str[d]+data[y][x+1:]
                count+=1
            elif data[y][x] == dir_str[d]:
                return 'loop', start, data
            x += direction[d][0]
            y += direction[d][1]
        else:
            d += 1
            if d >= len(direction):
                d = 0
    if data[y][x] == '.' or data[y][x] == 'S':
        data[y] = data[y][:x]+dir_str[d]+data[y][x+1:]
    data[start[1]] = data[start[1]][:start[0]] + 'S' + data[start[1]][start[0]+1:]
    return count, start, data

for data_file in data_in:
#if True:
#    data_file = data_in[0]

    data = readdata(data_file)
    temp_route = copy.deepcopy(data)
    count, start, route = checkroute(temp_route)
#    print("  0123456789")
#    for i, row in enumerate(route):
#        print(i, row)
    count = 0
    for y, row in enumerate(route):
        for x, char in enumerate(row):
 #           print([x,y], char)
            if char in dir_str and [x,y] != start:
                #print([x,y])
                temp_route = copy.deepcopy(data)
                temp_route[y] = temp_route[y][:x] + '#' + temp_route[y][x+1:]
                #print([x,y])
                a, b, c = checkroute(temp_route)
                if a == 'loop':
                    #print([x, y])
                    count += 1
    
    print(count)
