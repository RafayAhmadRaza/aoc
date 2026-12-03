
path = 'input.txt'
test_arrays = [
    # 1 square - grid aligned
    [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ],

    # 1 square - rotated
    [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#."
    ],

    # 1 square - diamond
    [
        "..#..",
        ".....",
        "#...#",
        ".....",
        "..#.."
    ],

    # 1 square - larger rotated
    [
        "....#..",
        ".......",
        "#......",
        ".......",
        "......#",
        ".......",
        "..#...."
    ],

    # 6 squares
    [
        "#..#..#",
        ".......",
        ".......",
        "#..#..#",
        ".......",
        ".......",
        "#..#..#"
    ],

    # 6 squares - rotated
    [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#.."
    ],

    # 5 squares
    [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#"
    ],

    # 196 squares
    [
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######"
    ]
]

expected_results = [1, 1, 1, 1, 6, 6, 5, 196]
with open(path,'r') as f:
    inpt = f.readlines()


trees = []

for grid in test_arrays:
    count = 0
    trees = []
    for r,row in enumerate(grid):
        for c,char in enumerate(row):
            if char == "#":
                trees.append((r,c))

    trees = set(trees)
    squares = set()
    for r,c in trees:
        for r2,c2 in trees:
            a = (r,c)
            b = (r2,c2)
            
            if a == b:
                continue

            dr = b[0] - a[0]
            dc= b[1]-a[1]

            v1 = (-dc,dr)
            v2 = (dc,-dr)

            d1 = (a[0] +v1[0],a[1]+v1[1])
            c1 = (b[0] +v1[0],b[1]+v1[1])


            d2 = (a[0] +v2[0],a[1]+v2[1])
            c2 = (b[0] +v2[0],b[1]+v2[1])

            if d1 in trees and c1 in trees:
                square = tuple(sorted([a,b,c1,d1]))
                squares.add(square)
            if d2 in trees and c2 in trees:
                square = tuple(sorted([a,b,c2,d2]))
                squares.add(square)
    count = len(squares)
    print(f"Squares in {grid} in {count}")
print(expected_results)




grid = [line.strip() for line in inpt]

count = 0
trees = []
for r,row in enumerate(grid):
    for c,char in enumerate(row):
        if char == "#":
            trees.append((r,c))

trees = set(trees)
squares = set()
for r,c in trees:
    for r2,c2 in trees:
        a = (r,c)
        b = (r2,c2)
        
        if a == b:
            continue

        dr = b[0] - a[0]
        dc= b[1]-a[1]

        v1 = (-dc,dr)
        v2 = (dc,-dr)

        d1 = (a[0] +v1[0],a[1]+v1[1])
        c1 = (b[0] +v1[0],b[1]+v1[1])


        d2 = (a[0] +v2[0],a[1]+v2[1])
        c2 = (b[0] +v2[0],b[1]+v2[1])

        if d1 in trees and c1 in trees:
            square = tuple(sorted([a,b,c1,d1]))
            squares.add(square)
        if d2 in trees and c2 in trees:
            square = tuple(sorted([a,b,c2,d2]))
            squares.add(square)
count = len(squares)
print(f"Squares in {grid} in {count}")
