input_file = open("input.txt")

instruction_strings = []

for line in input_file:
    instruction_strings.append(line.strip())

input_file.close()


def apply_addition(acc, segments_list):
    acc_index = segments_list.index("acc")
    operator = segments_list[1]

    if acc_index == 0:
        if operator == "+":
            return acc + int(segments_list[2])
        else:
            return acc - int(segments_list[2])
    else:
        if operator == "+":
            return int(segments_list[0]) + acc
        else:
            return int(segments_list[0]) - acc


def apply_instruction(acc, instruction_string):
    right_side = instruction_string.split("=")[1].strip()
    segments = right_side.split()

    if "if" in segments:
        second_number = int(segments[6])
        comparison_symbol = segments[5]
        if comparison_symbol == ">":
            if acc > second_number:
                acc = apply_addition(acc, segments[:3])
        else:
            if acc < second_number:
                acc = apply_addition(acc, segments[:3])
    else:
        acc = apply_addition(acc, segments)

    return acc


acc = 2026
for instruction_string in instruction_strings:
    acc = apply_instruction(acc, instruction_string)

print(acc)
