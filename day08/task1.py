input_file = open("input.txt")

params = {}

for line in input_file:
    param, value = line.strip().split(": ")
    params[param] = value

input_file.close()

params["Password start"] = int(params["Password start"])
params["Password length"] = int(params["Password length"])

length_needed = params["Password start"] + params["Password length"]

snake = list(params["Seed"])
end_of_snake = len(snake)

step = 1
while end_of_snake < length_needed:
    if step > 1:
        snake.pop(0)
    for x in reversed(snake[:step]):
        snake.append(x)
        end_of_snake += 1
    step += 1

print("".join(snake[params["Password start"] - (step - 1):params["Password start"] - (step - 1) + params["Password length"]]))
