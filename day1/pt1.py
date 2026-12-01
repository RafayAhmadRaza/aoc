
from collections import Counter

path = "input.txt"
num_array = []
with open(path,'r',encoding='utf-8') as f:
    for l in f.readlines():
        num_array.append(int(l))


counter = Counter(num_array)


res = counter.most_common()

c1,c2,c3 = res[:3]

print(c1[0]*c2[0]*c3[0])

