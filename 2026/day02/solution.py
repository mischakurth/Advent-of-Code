from collections import Counter

def get_instructions(file_name):
    with open(file_name) as f:
        instr = list(f.read().strip())
    return instr

def get_dist(curr, next):
    d = points_dict[next] - points_dict[curr]
    return d if d > 0 else d + 6

def part_1(instr):
    distance = 0
    curr = 'r'
    for i in instr:
        distance += get_dist(curr, i)
        curr = i
    return distance

def part_2(instr):
    c = Counter(instr)
    d = 0
    curr = 'r'
    d += 6 * c['r']
    if c['v']:
        d += get_dist(curr, 'v')
        d += 6 * (c['v'] - 1)
        curr = 'v'
    if c['b']:
        d += get_dist(curr, 'b')
        d += 6 * (c['b'] - 1)
        curr = 'b'
    if c['g']:
        d += get_dist(curr, 'g')
        d += 6 * (c['g'] - 1)
        curr = 'g'
    if c['y']:
        d += get_dist(curr, 'y')
        d += 6 * (c['y'] - 1)
        curr = 'y'
    if c['o']:
        d += get_dist(curr, 'o')
        d += 6 * (c['o'] - 1)
    return d

points_dict = {'r': 0, 'o': 1, 'y': 2, 'g':3, 'b':4, 'v':5}
instructions = get_instructions("input.txt")
print('Lösung Teil 1: ', part_1(instructions))
print('Lösung Teil 2: ', part_2(instructions))