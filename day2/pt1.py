from turtle import done
path = "input.txt"


with open(path,'r') as f:
    text = f.readline().strip()

array = [c for c in text]

# array = ['r','o','y','g','b','v']
# array = ['v','b','g','y','o','r']
# array = ['v','v','v','v','v','v']


color_dict = {
    'r':0,
    'o':1,
    'y':2,
    'g':3,
    'b':4,
    'v':5
}

i = 0
distance=0
current_position =0
for instruction in array:

    target = color_dict[instruction]
    
    step = (target-current_position) %6

    if step == 0:
        step = 6

    distance+=step

    current_position = target

print(distance)
    