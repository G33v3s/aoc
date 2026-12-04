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
 #   data_file = data_in[0]

    beams={}
    count=0 
    data = readdata(data_file)
    for j, line in enumerate(data):
        for i, char in enumerate(line):
            if char =='S':
                beams[i]=1
            if char == '^':
                if i in beams:
                    if i-1 in beams:
                        beams[i-1]+=beams[i]
                    else:
                        beams[i-1]=beams[i]
                    if i+1 in beams:
                        beams[i+1]+=beams[i]
                    else:
                        beams[i+1]=beams[i]
                    beams.pop(i)
    for i in beams:
        count+=beams[i]
    print(count)

'''                
    count=0 
    for beam in beams[-1]:
        route=[set([beam])]
        for i in range(len(beams)-1,0,-1):
            r = set([])
            for b in route[-1]:
                if b+1 in beams[i]:
                    r.add(b+1)
                if b-1 in beams[i]:
                    r.add(b-1)
            if r != set([]):
                route.append(r)
        
        for r in route:
            count += len(r) - 1
            print(count, len(r), r)              
    
#2336 too low
'''