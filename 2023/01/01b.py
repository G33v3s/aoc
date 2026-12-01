import re

num = { 'zero'  : '0',
        'one'   : '1',
        'two'   : '2',
        'three' : '3',
        'four'  : '4',
        'five'  : '5',
        'six'   : '6',
        'seven' : '7',
        'eight' : '8',
        'nine'  : '9' }

match="one|two|three|four|five|six|seven|eight|nine|zero"
total = 0

with open("input.txt","r") as file:
#with open("test.txt","r") as file:
    for line in file:
        x = re.search("\d|"+match,line).group()
        first = num[x] if x in num else x
        x = re.search("\d|"+match[::-1],line[::-1]).group()[::-1]
        last = num[x] if x in num else x
        total += int(first+last)

print(total)