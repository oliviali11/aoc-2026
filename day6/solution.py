import sys
from collections import defaultdict, deque
import math

connections = sys.stdin.read().strip().splitlines()

edges = defaultdict(list)
unique_lights = set()

for line in connections:
    cur_light, connected_lights = line.split("-")
    all_connected = connected_lights.split(",")
    num_cur = int(cur_light)
    unique_lights.add(num_cur)
    for light in all_connected:
        num_light = int(light)
        edges[num_cur].append(num_light)
        edges[num_light].append(num_cur)
        unique_lights.add(num_light)

side_length = int(math.sqrt(len(unique_lights)))
lights = [[-1 for _ in range(side_length)] for _ in range(side_length)]
lights_coords = {}

def find_center_light():
    visited = set()
    corner = -1
    for light in edges:
        if len(edges[light]) == 2:
            corner = light 
            break

    lights[0][0] = corner 
    visited.add(corner)
    lights_coords[corner] = (0, 0)

    queue = deque()
    queue.append(corner)

    while queue:
        length = len(queue)
        for _ in range(length):
            top = queue.popleft()
            top_coord = lights_coords[top]
            connected_lights = edges.get(top)
            for light in connected_lights:
                if light not in visited:
                    neighbors = edges.get(light)
                    neighbors_marked = []
                    for k in neighbors:
                        if k in lights_coords:
                            neighbors_marked.append(lights_coords[k])

                    visited.add(light)
                    if len(neighbors_marked) == 1:
                        if top_coord[0] == 0 and lights[0][top_coord[1]+1] == -1:
                            new_coord = (0, top_coord[1]+1)
                            lights_coords[light] = new_coord
                            lights[0][top_coord[1]+1] = light
                        else:
                            new_coord = (top_coord[0]+1, 0)
                            lights_coords[light] = new_coord
                            lights[top_coord[0]+1][0] = light
                    elif len(neighbors_marked) == 2:
                        r1, c1 = neighbors_marked[0]
                        r2, c2 = neighbors_marked[1]

                        if r1 > r2:
                            new_coord = (r1, c2)
                            lights_coords[light] = new_coord
                            lights[r1][c2] = light
                        else:
                            new_coord = (r2, c1)
                            lights_coords[light] = new_coord
                            lights[r2][c1] = light

                    queue.append(light)

    return lights[side_length//2][side_length//2]

def get_2026_coord():
    coord1 = lights_coords[1]
    coord2 = lights_coords[2]
    coord3 = lights_coords[3]

    coord2026 = lights_coords[2026]

    # solved by math :P

# 47,30
# 29,59
# 56,35

ans1 = find_center_light()
print(ans1)

get_2026_coord()

    




