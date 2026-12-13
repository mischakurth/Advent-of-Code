def get_buttons(file_name):
    with open(file_name) as f:
        b = f.read().strip().split(' ')
        return b

def play_instr():
    numbers = set()
    for b in buttons:
        start = 0
        next = do_instr(start, b)
        numbers.add(next)
        for b in buttons:
            start = next
            next_2 = do_instr(start, b)
            numbers.add(next_2)
            for b in buttons:
                start = next_2
                end = do_instr(start, b)
                numbers.add(end)
    return numbers

def do_instr(start, button):
    match button:
        case '[1]':
            return start * 10 + 1
        case '[7]':
            return start * 10 + 7
        case '[9]':
            return start * 10 + 9
        case '[*5]':
            return start * 5
        case '[*6]':
            return start * 6
        case '[*9]':
            return start * 9
        case '[/2]':
            return start // 2
        case '[/3]':
            return start // 3
        case '[oct]':
            return int(oct(start)[2:])
        case '[bksp]':
            return start // 10
        case '[1->9]':
            return int(str(start).replace('1', '9'))
        case '[0->8]':
            return int(str(start).replace('0', '8'))
        case _:
            print('Fehler!!')

def do_all_instr():
    todo = set()
    todo.add(0)
    done = set()
    while todo:
        next = todo.pop()
        done.add(next)
        for b in buttons:
            result = do_instr(next, b)
            if result <= 9999 and result not in done:
                todo.add(result)
    return done

def part_1():
    numbers = play_instr()
    numbers.add(0)
    return sum(numbers)

def part_2():
    numbers = do_all_instr()
    return sum(numbers)

buttons = get_buttons("input.txt")
print(buttons)
print('Lösung Teil 1: ', part_1())
print('Lösung Teil 2: ', part_2())