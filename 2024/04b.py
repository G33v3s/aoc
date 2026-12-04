import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

def countdiag(data):
    line_len=len(data[0])-1
    col_len=len(data)-1
    count = 0
    for i in range(1,col_len):
        for j in range(1,line_len):
            if data[i][j] == 'A':
                diags = [data[i-1][j-1] + data[i+1][j+1],data[i+1][j-1]+data[i-1][j+1]]
                if diags[0] in 'MSM' and diags[1] in 'MSM':
                    count+=1
    return count

for data_file in data_in:
#if True:
#    data_file = data_in[0]
    
    total = 0
    data = readdata(data_file)
    total = countdiag(data)
    
    print(total)
