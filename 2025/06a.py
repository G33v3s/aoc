import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip().split())
    return data


for data_file in data_in:
#if True:
#    data_file = data_in[0]
    data = readdata(data_file)
    total = 0
    #print(data)
    for col in range(len(data[0])):
        if data[-1][col] == '+':
            answer = 0
            for i in range(len(data)-1):
                answer+=int(data[i][col])
        elif data[-1][col] == '*':
            answer = 1
            for i in range(len(data)-1):
                answer*=int(data[i][col])
        total+=answer
    print (total)
            