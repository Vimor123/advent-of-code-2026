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
        return int(str(oct(number)[2:]))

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
        return number * int(button[2:-1])

    else:
        return int(str(number) + str(button[1:-1]))


all_numbers = set()

for i in range(len(buttons)):
    if not buttons[i][1:-1].isdigit():
        pass
    for j in range(len(buttons)):
        if buttons[j] == "[bksp]":
            pass
        for k in range(len(buttons)):
            number = 0
            number = apply_button(number, buttons[i])
            all_numbers.add(number)
            number = apply_button(number, buttons[j])
            all_numbers.add(number)
            number = apply_button(number, buttons[k])
            all_numbers.add(number)

s = 0
for number in all_numbers:
    s += number
print(s)
