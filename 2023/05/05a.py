import re, sys, os

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
data_in = [f'{basename}x.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip().split(":"))
    return data

for data in data_in:
    total = 0
    data_in = readdata(data)
