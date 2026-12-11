input_file = open("input.txt")

params = {}

for line in input_file:
    param, value = line.strip().split(": ")
    params[param] = value

input_file.close()

params["Password start"] = int(params["Password start"]) + 100000000000000 - 1
params["Password length"] = int(params["Password length"])

def find_password(seed, password_start, password_length):
    last_index_needed = password_start + password_length - 1

    if last_index_needed < len(seed):
        return seed[password_start:password_start + password_length]

    step = 0
    last_index = len(seed) - 1
    while last_index < last_index_needed:
        step += 1
        last_index += step
    last_step_range = (last_index - (step - 1), last_index)

    if last_step_range[0] <= password_start:
        inside_last_step_index = step - 1 - (last_index_needed - last_step_range[0])
        previous_start = step - 1 + inside_last_step_index
        password = find_password(seed, previous_start, password_length)[::-1]
        return password

    else:
        part2_range = (last_step_range[0], last_index_needed)
        part2_length = part2_range[1] - part2_range[0] + 1

        inside_last_step_index = step - 1 - (last_index_needed - last_step_range[0])
        previous_start = step - 1 + inside_last_step_index
        part2 = find_password(seed, previous_start, part2_length)[::-1]

        part1_range = (last_step_range[0] - (password_length - part2_length), last_step_range[0] - 1)
        part1_length = part1_range[1] - part1_range[0] + 1
        part1 = find_password(seed, part1_range[0], part1_length)

        return part1 + part2

print(find_password(params["Seed"], params["Password start"], params["Password length"]))
