import os

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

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
        max_cubes = {'red': 0, 'green':0 , 'blue': 0}
        for rnd in game[1]:
            for colour in rnd:
                [cnt, col] = colour.split(" ")
                if int(cnt) > max_cubes[col]:
                    max_cubes[col] = int(cnt)
        total += max_cubes['red']*max_cubes['blue']*max_cubes['green']
    print (total)