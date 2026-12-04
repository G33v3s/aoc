import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

REGEX0=r"(XMAS)"
REGEX1=r"(SAMX)"
str_len = len("XMAS")

def countlr(data):
    matches = []
    count=0
    for line in data:
        matches.extend(re.findall(REGEX0,line))
        matches.extend(re.findall(REGEX1,line))
    for match in matches:
        if match[0]:
            count+=1
    #print(matches)
    return count

def countdiag(data):
    line_len=len(data[0])
    col_len=len(data)
    count = 0
    for i in range(col_len):
        for j in range(line_len):
            if data[i][j] == 'X':
                if i <= col_len - str_len and j <= line_len - str_len:
                    if data[i+1][j+1] == 'M' and data[i+2][j+2] == 'A' and data[i+3][j+3] == 'S':
                        #print(i,j, "\.")
                        count += 1
                if i >= str_len-1 and j >= str_len-1:
                    if data[i-1][j-1] == 'M' and data[i-2][j-2] == 'A' and data[i-3][j-3] == 'S':
                        #print(i,j, "'\\")
                        count += 1
                if i >= str_len-1 and j <= line_len - str_len:
                    if data[i-1][j+1] == 'M' and data[i-2][j+2] == 'A' and data[i-3][j+3] == 'S':
                        #print(i,j, "/'")
                        count += 1
                if i <= col_len - str_len and j >= str_len-1:
                    if data[i+1][j-1] == 'M' and data[i+2][j-2] == 'A' and data[i+3][j-3] == 'S':
                        #print(i,j, "./")
                        count += 1
    return count

for data_file in data_in:
#if True:
#    data_file = data_in[0]
    
    total = 0
    data = readdata(data_file)
    total += countlr(data)
    total += countdiag(data)
    data90 = []
    for i in range(len(data[0])):
        data90.append('')
    for line in data:
        for i in range(len(line)):
            data90[i]+=line[i]
    total += countlr(data90)
    
    print(total)
