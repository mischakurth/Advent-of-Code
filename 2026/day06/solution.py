import math
from collections import defaultdict

def get_light_connections(file_name):
    with open(file_name) as f:
        lights = f.read().strip().split()
    res = {}
    for l in lights:
        first, connected_lights = l.split('-')
        if first not in res:
            res[first] = set()
        for connected_light in connected_lights.split(','):
            if connected_light not in res:
                res[connected_light] = set()
            res[first].add(connected_light)
            res[connected_light].add(first)
    return res

def part_1():
    corners = set()
    sides = set()
    inner = set()
    for l in lights:
        match len(lights[l]):
            case 2:
                corners.add(l)
            case 3:
                sides.add(l)
            case 4:
                inner.add(l)
            case _:
                print('FEHLER in match len(l)')
    # grid_size = int(math.sqrt(len(lights)))
    # grid = [[-math.inf for _ in range(grid_size)] for _ in range(grid_size)]
    visited = corners.copy()
    todo = sides.copy()
    while len(todo) > 1:
        for light in todo.copy():
            visited.add(light)
            todo.remove(light)
            for connected in lights[light]:
                if connected in visited or connected in todo: continue
                else: todo.add(connected)
    return todo.pop()


lights = get_light_connections("input.txt")
print('Lösung Teil 1: ', part_1())
# print('Lösung Teil 2: ', part_2())