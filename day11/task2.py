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


def clean_up_range_list(ranges):
    new_ranges = []

    while len(ranges) > 0:
        next_range = ranges.pop(0)
        if len(new_ranges) == 0:
            new_ranges.append(next_range)
            continue

        if next_range[0] <= new_ranges[-1][1] + 1:
            if next_range[1] > new_ranges[-1][1]:
                new_ranges[-1] = (new_ranges[-1][0], next_range[1])
            else:
                pass
        else:
            new_ranges.append(next_range)

    return new_ranges


def invert_addition(result_ranges, segments_list):
    acc_index = segments_list.index("acc")
    operator = segments_list[1]
    new_result_ranges = []

    if acc_index == 0:
        if operator == "+":
            for result_range in result_ranges:
                new_result_ranges.append((result_range[0] - int(segments_list[2]),
                                          result_range[1] - int(segments_list[2])))
        else:
            for result_range in result_ranges:
                new_result_ranges.append((result_range[0] + int(segments_list[2]),
                                          result_range[1] + int(segments_list[2])))
    else:
        if operator == "+":
            for result_range in result_ranges:
                new_result_ranges.append((result_range[0] - int(segments_list[0]),
                                          result_range[1] - int(segments_list[0])))
        else:
            for result_range in result_ranges:
                new_result_ranges.append((int(segments_list[0]) - result_range[1],
                                          int(segments_list[0]) - result_range[0]))
            new_result_ranges.reverse()

    return new_result_ranges


def invert_instruction(result_ranges, instruction_string):
    right_side = instruction_string.split("=")[1].strip()
    segments = right_side.split()

    if "if" in segments:
        second_number = int(segments[6])
        comparison_symbol = segments[5]
        before_addition_acc_ranges = invert_addition(result_ranges, segments[:3])
        acc_ranges_1 = []
        acc_ranges_2 = []

        if comparison_symbol == ">":
            for result_range, before_addition_acc_range in zip(result_ranges, before_addition_acc_ranges):
                if result_range[1] <= second_number:
                    acc_ranges_1.append(result_range)
                elif result_range[0] <= second_number:
                    acc_ranges_1.append((result_range[0], second_number))

                if before_addition_acc_range[0] > second_number:
                    acc_ranges_2.append(before_addition_acc_range)
                elif before_addition_acc_range[1] > second_number:
                    acc_ranges_2.append((second_number + 1, before_addition_acc_range[1]))

        else:
            for result_range, before_addition_acc_range in zip(result_ranges, before_addition_acc_ranges):
                if result_range[0] >= second_number:
                    acc_ranges_1.append(result_range)
                elif result_range[1] >= second_number:
                    acc_ranges_1.append((second_number, result_range[1]))

                if before_addition_acc_range[1] < second_number:
                    acc_ranges_2.append(before_addition_acc_range)
                elif before_addition_acc_range[0] < second_number:
                    acc_ranges_2.append((before_addition_acc_range[0], second_number - 1))

        acc_ranges = acc_ranges_1
        acc_ranges.extend(acc_ranges_2)
        acc_ranges.sort()
        return clean_up_range_list(acc_ranges)

    else:
        return invert_addition(result_ranges, segments)


result_ranges = [(2026, 2026)]
instruction_strings.reverse()
for i, instruction_string in enumerate(instruction_strings):
    result_ranges = invert_instruction(result_ranges, instruction_string)

s = 0
for result_range in result_ranges:
    s += result_range[1] - result_range[0] + 1
print(s)
