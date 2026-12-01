total = 0
with open("input.txt","r") as file:
    for line in file:
        first = 0
        last = 0
        for char in line:
            if char.isnumeric():
                if first == 0:
                    first = char
                last = char
        total += int(first)*10+int(last)

print(total)