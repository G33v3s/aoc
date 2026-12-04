import os

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt']#, f'{basename}.txt']
maxdiff = 3

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append([int(x) for x in line.strip().split(" ")])
    return data

for data in data_in:
    data_in = readdata(data)
    safe_count = 0
    for report in data_in:
        safe = True
        diff = report[1]-report[0]
        if -1*maxdiff < diff < -1:
            incdec = 'dec'
        elif 1 < diff < maxdiff:
            incdec = 'inc'
        else:
            safe = False
        if safe == True:
            for i in range(1,len(report)):
                if incdec == 'dec':
                    if -1*maxdiff < report[i]-report[i-1] < -1:
                        safe = True
                    else:
                        safe = False
                if incdec == 'inc':
                    if 1 < report[i]-report[i-1] < maxdiff:
                        safe = True
                    else:
                        safe = False
        if safe == True:
            safe_count+=1
        print (report, safe_count)
    print (safe_count)