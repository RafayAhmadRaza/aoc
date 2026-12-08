path = "input"

with open(path,'r') as f:
    txt = f.readlines()


inpts = [line.strip() for line in txt]
seed = inpts[0].split(":")[1].strip()
start =int(inpts[1].split(":")[1].strip())
length =int(inpts[2].split(":")[1].strip())

p = seed

N = 1
p=seed
print(len(seed), start, length)
while len(p) < start+length-1:

    l = p[N-1:2*N-1]
    p = p+l[::-1]
    N+=1

print(p[start-1:start-1+length])