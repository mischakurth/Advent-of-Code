from collections import defaultdict

def get_sorted_dict(file_name):
    with open(file_name) as f:
        whole_list = f.read().split()
    d = defaultdict(int)
    for line in whole_list:
        d[line] += 1
    d = sorted(d.items(), key=lambda item: item[1], reverse=True)
    return d

def part_1(file_name):
    d = get_sorted_dict(file_name)
    return int(d[0][0]) * int(d[1][0]) * int(d[2][0])

def part_2(file_name):
    d = get_sorted_dict(file_name)
    return int(d[-1][0]) * int(d[-2][0]) * int(d[-3][0])

print('Lösung Teil 1: ', part_1("input.txt"))
print('Lösung Teil 2: ', part_2("input.txt"))