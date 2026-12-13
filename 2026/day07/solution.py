import matplotlib.pyplot as plt

def get_instr(file_name):
    with open(file_name) as f:
        instr = f.read().strip().split('\n')
    return instr

def clean_instr(instr):
    loc = {}
    for i in instr:
        parts = i.split()
        if parts[2] == 'at':
            x, y = parts[3].split(',')
            loc[parts[0]] = ['set', float(x), float(y)]
        elif parts[2] == 'between':
            loc[parts[0]] = ['between', parts[3], parts[5]]
        else:
            dist_x, dist_y = parts[2].split(',')
            loc[parts[0]] = [parts[4], float(dist_x), float(dist_y)]
    return loc

def part_1():
    return dp('SHOVEL')

def part_2():
    for key in locations:
        dp(key)
    # result: dict[str, tuple[int, int]]
    valid_positions = [pos for pos in result.values() if pos is not None]
    xs = [pos[0] for pos in valid_positions]
    ys = [pos[1] for pos in valid_positions]

    plt.figure(figsize=(8, 8))
    plt.scatter(xs, ys, s=10)

    # Optional: Ortsnamen direkt an die Punkte schreiben (falls es nicht zu viele sind)
    # for name, (x, y) in result.items():
    #     plt.annotate(name, (x, y), fontsize=7, alpha=0.7)
    #plt.gca().set_aspect("equal", adjustable="box")
    plt.gca().invert_yaxis()  # Falls y nach unten wächst (wie in Grid-/Bildkoordinaten)
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()
    return

def dp(curr):
    if curr in result:
        return result[curr]
    if curr not in locations:
        return None
    curr_instr = locations[curr]
    result[curr] = None
    match curr_instr[0]:
        case 'set':
            curr_result = (curr_instr[1], curr_instr[2])
        case 'between':
            left, right = dp(curr_instr[1]), dp(curr_instr[2])
            if left is None or right is None:
                return None
            curr_result = ((left[0] + right[0]) / 2, (left[1] + right[1]) / 2)
        case _: # 'Z from x,y' => [Z, x, y]
            from_loc = dp(curr_instr[0])
            if from_loc is None:
                return None
            curr_result = (from_loc[0] + curr_instr[1], from_loc[1] + curr_instr[2])
    result[curr] = curr_result
    return curr_result

instr = get_instr("input.txt")
locations = clean_instr(instr)
print(locations)
print(sorted(locations.keys()))
result = {}
print('Lösung Teil 1: ', part_1())
print('Lösung Teil 2: ', part_2())