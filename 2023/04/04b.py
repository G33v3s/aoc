import re, sys, os

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
#data_in = [f'{basename}x.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    data = []
    for line in in_file.readlines():
        data.append(line.strip().split(":")[1].split("|"))
    return data

for data in data_in:
    total = 0
    data_in = readdata(data)
    card_count = [1 for x in range(len(data_in))]
#    print (card_count)
    for i, card in enumerate(data_in):
        winners=[int(x) for x in card[0].strip().split(" ") if x.strip()]
        numbers=[int(x) for x in card[1].strip().split(" ") if x.strip()]
        #print (winners, numbers)
        card_score = 0
        for num in numbers:
            if num in winners:
                card_score += 1
        card_score
#        print(i, card_score)
        for j in range(1,card_score+1):
            if i+j<len(card_count):
                card_count[i+j] += card_count[i]
#    print(card_count)
    for i in card_count:
        total+=i
    print(total)
