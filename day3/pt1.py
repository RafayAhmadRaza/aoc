
path = 'input.txt'
test_arrays = [
    [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ],
    [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        "....."
    ],
    [
        "#..#",
        ".##.",
        ".##.",
        "#..#"
    ],
    [
        ".##..",
        ".##.#",
        ".....",
        "#.##.",
        "..##."
    ],
    [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#"
    ],
    [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####"
    ]
]

with open(path,'r') as f:
    inpt = f.readlines()


trees = []
grid = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#"
]
for grid in test_arrays:
    count = 0
    trees = []
    for r,row in enumerate(grid):
        for c,char in enumerate(row):
            if char == "#":
                trees.append((r,c))

    trees = set(trees)
    for r,c in trees:
        for r2,c2 in trees:
            if r == r2 and c2>c:
                d = c2-c

                bottom_left = (r+d,c)
                bottom_right = (r+d,c2)

                if bottom_left in trees and bottom_right in trees:
                    count+=1

    print(f"Squares in {grid} in {count}")

grid = [line.strip() for line in inpt]

count = 0
trees = []
for r,row in enumerate(grid):
    for c,char in enumerate(row):
        if char == "#":
            trees.append((r,c))

trees = set(trees)
for r,c in trees:
    for r2,c2 in trees:
        if r == r2 and c2>c:
            d = c2-c

            bottom_left = (r+d,c)
            bottom_right = (r+d,c2)

            if bottom_left in trees and bottom_right in trees:
                count+=1

print(f"Squares in {count}")
