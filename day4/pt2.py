path = "input"

with open(path,'r') as f:
    inpt = f.readlines()


inst = [line.strip() for line in inpt]


# first_5_barcodes= inst[:5]

total_inst = []

# barcode='r?br?b'
# k=2
# pattern = [None]*k
# valid = True
# for i in range(len(barcode)):
#     if barcode[i] == '?':
#         continue

#     pattern_postion = i%k

#     if pattern[pattern_postion] is None:
#         pattern[pattern_postion] = barcode[i]
    
#     elif pattern[pattern_postion] !=barcode[i]:
#         valid=False
#         break
# print(pattern)

barcode = ''.join(line.strip() for line in inpt)
print(len(barcode))
n = len(barcode)
for k in range(1,n+1):
    pattern = [None] * k
    valid = True
    for i in range(len(barcode)):
        if barcode[i] == '?':
            continue

        pattern_postion = i%k

        if pattern[pattern_postion] is None:
            pattern[pattern_postion] = barcode[i]
        
        elif pattern[pattern_postion] !=barcode[i]:
            valid=False

            break
    if valid:
        total_inst.append(k)
        break

print(sum(total_inst))
    

