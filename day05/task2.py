input_file = open("input.txt")

buttons = []

for line in input_file:
    buttons = line.strip().split()

input_file.close()

def apply_button(number, button):
    if button == "[bksp]":
        if len(str(number)) >= 2:
            return int(str(number)[:-1])
        else:
            return 0

    elif button == "[oct]":
        new_number = int(str(oct(number)[2:]))
        if len(str(new_number)) > 4:
            return number
        else:
            return new_number

    elif "->" in button:
        x, y = button[1:-1].split("->")
        number_list = list(str(number))
        for i in range(len(number_list)):
            if number_list[i] == x:
                number_list[i] = y
        return int("".join(number_list))

    elif "/" in button:
        return number // int(button[2:-1])

    elif "*" in button:
        new_number = number * int(button[2:-1])
        if len(str(new_number)) > 4:
            return number
        else:
            return new_number

    else:
        new_number = int(str(number) + str(button[1:-1]))
        if len(str(new_number)) > 4:
            return number
        else:
            return new_number


all_numbers = set()

def bfs(start):
    all_numbers.add(start)
    q = [start]
    while len(q) > 0:
        v = q.pop(0)
        for button in buttons:
            new_v = apply_button(v, button)
            if new_v not in all_numbers:
                all_numbers.add(new_v)
                q.append(new_v)

bfs(0)

s = 0
for number in all_numbers:
    s += number
print(s)
