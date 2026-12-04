import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

for data_file in data_in:
#if True:
#    data_file = data_in[0]

    beams=set([])
    count=0 
    data = readdata(data_file)
    for line in data:
        print(beams)
        for i, char in enumerate(line):
            if char =='S':
                beams.add(i)
            if char == '^':
                if i in beams:
                    beams.add(i-1)
                    beams.add(i+1)
                    count += 1
                    beams.remove(i)
    print(count)