import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

REGEX=r"mul\((\d+,\d+)\)|(don't\(\))|(do\(\))"

for data_file in data_in:
#if True:
#    data_file = data_in[0]
    
    total = 0
    data = readdata(data_file)
    matches = []
    process = True
    count=[0,0]
    for line in data:
        matches.extend(re.findall(REGEX,line))
    for match in matches:
        #print(total,match,process)
        if process == True:
            if match[0]:
                a,b=match[0].split(",")
                total += int(a) * int(b)
        if match[1] == "don't()":
            count[0]+=1
            process = False
        if match[2] == 'do()':
            count[1]+=1
            process = True
    print(total, count)
    