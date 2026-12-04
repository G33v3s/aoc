import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip('\n'))
    return data


for data_file in data_in:
#if True:
#    data_file = data_in[0]
    data = readdata(data_file)
    total = 0
    #print(data)
    data_proc = []
    cols = []
    for i in range(len(data[-1])):
        if data[-1][i] == '+' or data[-1][i] == '*':
            cols.append(i)
    for i in range(len(cols)):
        equation = []
        for row in data:
            if i < len(cols)-1:
                equation.append(row[cols[i]:cols[i+1]-1])
            else:
                equation.append(row[cols[i]:])
        data_proc.append(equation)
    #print(data_proc[0:2])
    corrected=[]
    for equation in data_proc:
        temp0=[]
        for i in range(len(equation[0])-1,-1,-1):
            temp=''
            for row in equation:
                temp+=row[i]
            temp0.append(temp)
        corrected.append(temp0)
    for equation in corrected:
        #print (equation)
        if equation[-1][-1].strip() == '+':
            answer=0
            for i in equation:
                answer+=int(i.strip(" +*"))
            #print (answer)
        elif equation[-1][-1].strip() == '*':
            answer=1
            for i in equation:
                answer*=int(i.strip(" +*"))
            #print (answer)
        total+=answer
            

    print (total)
            