def get_instructions(file_name):
    with open(file_name) as f:
        i = f.read().split()
    return i

def get_number_for_instr(instr):
  n = len(instr)
  for p in range(1, n + 1):
    slots = [set() for _ in range(p)]
    for pos, char in enumerate(instr):
      if char != "?":
        slots[pos % p].add(char)
    if all(len(s) <= 1 for s in slots):
      return p
  return n


def part_1():
    total_number_of_instructions = 0
    for i in instr:
        instr_for_this_code = get_number_for_instr(i)
        total_number_of_instructions += instr_for_this_code
    return total_number_of_instructions

def part_2():
    return get_number_for_instr(''.join(instr))

instr = get_instructions("input.txt")
print('Lösung Teil 1: ', part_1())
print('Lösung Teil 2: ', part_2())