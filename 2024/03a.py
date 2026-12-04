import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

REGEX=r"mul\((\d+,\d+)\)"

for data_file in data_in:
#if True:
#    data_file = data_in[0]
    
    total = 0
    data = readdata(data_file)
    for line in data:
        matches = re.findall(REGEX,line)
        for match in matches:
            a,b=match.split(",")
            total += int(a) * int(b)
    
    print(total)
    