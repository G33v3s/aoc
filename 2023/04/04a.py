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
    print (card_count)
    for card in data_in:
        winners=[int(x) for x in card[0].strip().split(" ") if x.strip()]
        numbers=[int(x) for x in card[1].strip().split(" ") if x.strip()]
        print (winners, numbers)
        card_score = 0
        for num in numbers:
            if num in winners:
                if card_score == 0:
                    card_score += 1
                else:
                    card_score *= 2
        total += card_score

print(total)
