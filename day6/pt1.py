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
    print(ist)
    connected_lights = check_connection(ist,connected_lights)

eccentricites={}
for start_id in connected_lights:
    queue = deque([start_id])
    distances = {start_id:0}
    while queue:

        current = queue.popleft()
        neighbours = connected_lights[current]
        for neighbour in neighbours:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)

        eccentricites[start_id] = max(distances.values())

center = min(eccentricites, key=lambda x:eccentricites[x])

print(center)