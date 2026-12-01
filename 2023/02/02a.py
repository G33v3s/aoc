import os

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

max_cubes = {'red': 12, 'green':13 , 'blue': 14}

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
#        data.append([int(x) for x in line.strip().split(" ")])
        temp = line.strip().split(":")
        data.append([temp[0].split(" ")[1],[x.strip().split(", ") for x in temp[1].strip().split("; ")]])
    return data

for data in data_in:
    total = 0
    data_in = readdata(data)
    for game in data_in:
        possible = True
        for rnd in game[1]:
            for colour in rnd:
                [cnt, col] = colour.split(" ")
                if int(cnt) > max_cubes[col]:
                    possible = False
                    print (game[0], col, cnt)
        if possible == True:
            total += int(game[0])
print (total)