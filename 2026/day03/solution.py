from collections import defaultdict

def get_trees(file_name):
    with open(file_name) as f:
        grid = f.read().split()
    trees = []
    for i, line in enumerate(grid):
        for j, char in enumerate(line):
            if char == '#':
                trees.append((i, j))
    dict_trees = defaultdict()
    for tree in trees:
        x, y = tree
        if x not in dict_trees:
            dict_trees[x] = []
        dict_trees[x].append(y)
    return dict_trees

def has_partner(top_left, bot_left):
    y1, x1 = top_left
    y2, x2 = bot_left
    y3, x3 = y1 + x1 - x2, x1 + y2 - y1
    y4, x4 = y2 + x1 - x2, x2 + y2 - y1
    if y3 in t and x3 in t[y3] and y4 in t and x4 in t[y4]:
        return True
    return False

def part_1():
    squares = 0
    for y1, x_list_1 in t.items():
        for y2, x_list_2 in t.items():
            if y2 <= y1: continue
            for x1 in x_list_1:
                for x2 in x_list_2:
                    if x1 == x2 and has_partner((y1, x1), (y2, x2)):
                        squares += 1
    return squares

def part_2():
    squares = 0
    for y1, x_list_1 in t.items():
        for y2, x_list_2 in t.items():
            for x1 in x_list_1:
                for x2 in x_list_2:
                    if (x1, y1) == (x2, y2): continue
                    if has_partner((y1, x1), (y2, x2)):
                        squares += 1
    return squares / 4

t = get_trees("input.txt")
print('Lösung Teil 1: ', part_1())
print('Lösung Teil 2: ', part_2())