import os, re

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']

def readdata (file_in):
    in_file = open(file_in,'r')
    rules = []
    updates = []
    do_rules = True
    for line in in_file.readlines():
        if do_rules == True:
            if line.strip() != '':
                rules.append(line.strip().split("|"))
            else:
                do_rules = False
        else:
            updates.append(line.strip().split(","))
    return rules, updates

def checkvalid(update,rules):
    for i,page in enumerate(update):
        if page in rules:
            for j in range(len(update)):
                if j < i:
                    if update[j] in rules[page]['a']:
                        return False, i, j
                if j > i:
                    if update[j] in rules[page]['b']:
                        return False, i, j
    return True, i, j

for data_file in data_in:
#if True:
#    data_file = data_in[0]
    
    rules_in,updates = readdata(data_file)
    rules = {}
    for rule in rules_in:
        if rule[0] not in rules:
            rules[rule[0]] = {'b':set([]),'a':set([])}
        if rule[1] not in rules:
            rules[rule[1]] = {'b':set([]),'a':set([])}
        rules[rule[0]]['a'].add(rule[1])
        rules[rule[1]]['b'].add(rule[0])
    result=0
    invalids=0
    for update in updates:
        valid,i,j = checkvalid(update,rules)
        print(valid,i,j,update)
        if valid == True:
            result+=int(update[int(len(update)/2)])
        else:
            while valid == False:
                if i < len(update):
                    update[i], update[j] = update[j], update[i]
                valid,i,j = checkvalid(update, rules)
            invalids+=int(update[int(len(update)/2)])
    print(result, invalids)
                
