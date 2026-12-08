path = "input"


with open(path,'r') as f:
    text = f.readlines()


inpt = [line.strip() for line in text]

# print(inpt)

rules = {}

for line in inpt:
    if not line:
        continue
    else:
        tokens= line.split(' ')
        # print(tokens)
        loc_name = tokens[0]
    
        rule = tokens[2]
        if rule == 'at':
            value = tokens[3].split(',')
            x,y = int(value[0]),int(value[1])

            rules[tokens[0]] = (rule,x,y)
        
        elif rule == 'between':
            rules[tokens[0]] = (rule,tokens[3],tokens[5])
        
        elif tokens[3] == 'from':
            value = tokens[2].split(',')
            dx,dy = int(value[0]),int(value[1])

            rules[tokens[0]] = (tokens[3],dx,dy,tokens[4])           

print(rules)


known = {}

stack = ["SHOVEL"]

while stack:
    node = stack[-1]

    if node in known:
        stack.pop()
        continue
    else:
        rule = rules[node]

        if rule[0] == 'at':
            known[node] = (rule[1],rule[2])
            stack.pop()
        elif rule[0] == 'from':
            if rule[3] in known:
                tx,ty = known[rule[3]]
                known[node] = (tx+rule[1],ty+rule[2])
                stack.pop()
            elif rule[3] not in known:
                stack.append(rule[3])
        elif rule[0] =='between':
            if rule[1] in known and rule[2] in known:
                x1,y1 = known[rule[1]]
                x2,y2=known[rule[2]]
                x=(x1+x2)//2
                y=(y1+y2)//2
                known[node] = (x,y)

                stack.pop()
            else: 
                if rule[1] not in known:
                    stack.append(rule[1])
                if rule[2] not in known:
                    stack.append(rule[2])
                    
print(known["SHOVEL"])