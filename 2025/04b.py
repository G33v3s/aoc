import os

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
maxdiff = 1

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip())
    return data

def check_neighbours(i,j,data):
    count = 0
    row_len = len(data)
    col_len = len(data[0])
    for r in range(i-1,i+2):
        for c in range(k-1,k+2):
            if 0<=r<row_len and [r,c]!=[i,j] and 0<=c<col_len and data[r][c] == '@':
                count+=1
            #print(f'{i} {j} - {r} {c} count: {count}')
    return count

#print(readdata(data_in[0]))
for data_file in data_in:
    result = 0
    data = readdata(data_file)
    #print(data[1][0])
    row_len = len(data)
    #data_count = []
    working = True
    while working == True:
        working = False
        for i in range(row_len):
            col_len = len(data[i])
            #data_count.append([])
            for k in range(col_len):
                value = check_neighbours(i,k,data)
                if data[i][k] == '@' and value < 4:
                    result += 1
                    data[i] = data[i][:k]+'.'+data[i][k+1:]
                    #print(data[i])
                    working = True
                #data_count[i].append(value)
    for i in data:
        print(i)
    print(result)