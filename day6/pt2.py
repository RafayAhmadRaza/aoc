from collections import deque

def check_connection(inst:str,connected_lights:dict):
        
    em_dash_rm = inst.split("-")
    
    ID1,IDS = em_dash_rm[0], em_dash_rm[1:] 
    connected_ids = [id.split(',') for id in IDS]
    if ID1 in connected_lights:
        for ID in connected_ids:
            for id in ID:
                connected_lights[ID1].append(id)
                if id in connected_lights:
                    connected_lights[id].append(ID1)
                else:
                    connected_lights[id] = []
                    connected_lights[id].append(ID1)
                    


    else:
        connected_lights[ID1] = []
        for ID in connected_ids:
            for id in ID:
                connected_lights[ID1].append(id)
                if id in connected_lights:
                    connected_lights[id].append(ID1)
                else:
                    connected_lights[id] = []
                    connected_lights[id].append(ID1)



    return connected_lights


path = 'input'

with open(path,'r') as f:
    text = f.readlines()


inst = [line.strip() for line in text]
connected_lights = {}

for ist in inst:
    connected_lights = check_connection(ist,connected_lights)

start_id = "2026"

coordinates = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35)
}


for light in coordinates:
    print(light, connected_lights[light])
all_distances = {}

for coordinate in coordinates:
    queue = deque([coordinate])
    distances = {coordinate: 0}

    while queue:
        current = queue.popleft()
        neighbours = connected_lights[current]

        for neighbour in neighbours:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)

    all_distances[coordinate] = distances


print("Neighbours of light 1:")

for neighbour in connected_lights["1"]:
    print(neighbour, all_distances["2"][neighbour],
          all_distances["3"][neighbour])

adj = {k: set(v) for k, v in connected_lights.items()}


corner = next(node for node, nbrs in adj.items() if len(nbrs) == 2)
n1, n2 = list(adj[corner])


def trace_edge(start, second):
    edge = [start, second]
    while len(adj[edge[-1]]) > 2:  # stop at the next corner
        nxt = next(x for x in adj[edge[-1]] if x != edge[-2] and len(adj[x]) <= 3)
        edge.append(nxt)
    return edge

row0 = trace_edge(corner, n1)
col0 = trace_edge(corner, n2)


H, W = len(col0), len(row0)
grid = [[None] * W for _ in range(H)]
grid[0] = row0
for r in range(H):
    grid[r][0] = col0[r]

for r in range(1, H):
    for c in range(1, W):
        common = (adj[grid[r - 1][c]] & adj[grid[r][c - 1]]) - {grid[r - 1][c - 1]}
        grid[r][c] = common.pop()


pos = {grid[r][c]: (r, c) for r in range(H) for c in range(W)}

coordinates = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

transforms = [
    lambda r, c: (r, c),
    lambda r, c: (r, -c),
    lambda r, c: (-r, c),
    lambda r, c: (-r, -c),
    lambda r, c: (c, r),
    lambda r, c: (c, -r),
    lambda r, c: (-c, r),
    lambda r, c: (-c, -r),
]

for t in transforms:
    x1, y1 = t(*pos["1"])
    dx = coordinates["1"][0] - x1
    dy = coordinates["1"][1] - y1

    if all((t(*pos[k])[0] + dx, t(*pos[k])[1] + dy) == coordinates[k] for k in ("2", "3")):
        tx, ty = t(*pos["2026"])
        print("2026 coordinates:", f"{tx + dx},{ty + dy}")
        break