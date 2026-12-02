from turtle import done
path = "input.txt"


with open(path,'r') as f:
    text = f.readline().strip()

array = [c for c in text]

# test_string = 'roygbvroygbvroygbv'
# array = [c for c in test_string]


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


def get_distance(color,current_position):
    target = color_dict[color]
    step = (target-current_position) % 6

    if step ==0:
        step = 6
    
    return step

while array:
    best_instruction = max(
        array,
        key = lambda color : get_distance(color,current_position)

    )

    step = get_distance(best_instruction,current_position)

    distance+=step
    current_position = color_dict[best_instruction]
    array.remove(best_instruction)

print(distance)
    
