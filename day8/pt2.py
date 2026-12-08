import math
path = "input"

with open(path,'r') as f:
    txt = f.readlines()


inpts = [line.strip() for line in txt]
seed = inpts[0].split(":")[1].strip()
start =int(inpts[1].split(":")[1].strip())
length =int(inpts[2].split(":")[1].strip())


N = 1
p=seed
start += 100000000000000
answer_list=[]
for i in range(length):
    pos = start + i
    
    while pos>len(seed):
        offset = pos-len(seed)
        n = math.isqrt(2*offset)
        if n *(n+1)//2<offset:
            n+=1
        prev_len = len(seed)+(n-1)*n//2
        k=pos-prev_len
        pos=2*n-k
    
    answer_list.append(seed[pos-1])


# print(len(seed), start, length)
# while len(p) < start+length-1:

#     l = p[N-1:2*N-1]
#     p = p+l[::-1]
#     N+=1

# print(p[start-1:start-1+length])

print("".join(answer_list))